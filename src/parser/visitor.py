import re
import sys
sys.path.extend(['.', '..'])

from pycparser import c_ast

from structs.atomic import UNDEFINED, NULL, INT, CHAR, FLOAT
from structs.variable_v5 import Variable
from structs.array_v5 import Array
from structs.pointer_v5 import Pointer
import structs.flag as flag
from .utils import *

VAR0 = Variable("name", INT, [])
VAR0.set_value(0)

class Visitor(c_ast.NodeVisitor):

    def __init__(self):
        self.file = "UNK"
        self.line = 0
        self.counter = 0
        self.flags = []
        self.ids =  {}
        self.subvisitors = []
        self.parse = True

    def __reset_counter(self):
        self.counter = 0
        
    def __parse_var(self, type, name, value, line):
        local_f = []
        var = Variable(name, type.upper(), local_f)
        if value != UNDEFINED:
            local_f.extend(var.set_value(value))
        flag.flag_raising(local_f, self.flags, line, self.file)
        return var
    
    def __write_in_array(self, array : Array, index : list, value, type):
        var = quick_var(type, value)
        vindex = []
        for item in index:
            vindex.append(quick_var(INT, item))
        local_f = array.write(vindex, var)
        flag.flag_raising(local_f, self.flags, self.line, self.file)
        self.flags.extend(local_f)

    def __inc_arrayinit(self, node):
        '''
        Initialize an incomplete array, without the UNDEFINED values.
        '''
        values = []
        if node is None:
            pass
        elif isinstance(node, c_ast.InitList):
            for item in node.exprs:
                values.append(self.__inc_arrayinit(item))
        else:
            values.append(self.arithmetic(node))

        return values

    def __arrayinit(self, init, dims):
        value = array_placeholder(dims)
        array = self.__inc_arrayinit(init)
        value = place_array(array, value)
        return value
    
    def __extract_id_sign(self, node):
        if isinstance(node, c_ast.ID):
            return node.name
        elif type(node) is c_ast.ArrayRef:
            while isinstance(node, c_ast.ArrayRef):
                node = node.name
            return node.name
        elif isinstance(node, c_ast.UnaryOp):
            return self.__extract_id_sign(node.expr)
        else:
            raise ValueError("Unsupported node type for extracting ID sign: {}".format(type(node)))

    def __subvisitor(self):
        subvisitor = Visitor()
        subvisitor.file = self.file; subvisitor.line = self.line; self.subvisitors.append(subvisitor); subvisitor.flags = []

        ids_backup = {}
        for id in self.ids:
            if isinstance(self.ids[id], Variable) or isinstance(self.ids[id], Pointer): ids_backup[id] = self.ids[id].copy(self.ids[id].get_name())
            else: ids_backup[id] = self.ids[id]
        subvisitor.ids = ids_backup

        return subvisitor

    def arithmetic(self, node):
        # Perform arithmetic operations on the node.

        if node is UNDEFINED:
            return UNDEFINED
        
        elif isinstance(node, c_ast.Constant):
            if node.type == 'int':      return int(node.value)
            elif node.type == 'float':  return float(node.value)
            elif node.type == 'double': return float(node.value)
            elif node.type == 'char':   return ord(node.value[1:-1])

        elif isinstance(node, c_ast.ID):
            if node.name in self.ids:
                if isinstance(self.ids[node.name], Variable):
                    return self.ids[node.name].get_value()
            else:
                return UNDEFINED
            
        elif isinstance(node, c_ast.UnaryOp):
            if node.op == '-':          return -self.arithmetic(node.expr)
            elif node.op == '+':        return self.arithmetic(node.expr)
            elif node.op == '*':        # Dereference a pointer
                if isinstance(node.expr, c_ast.ID):
                    id = node.expr.name
                    return self.ids[id].get_value()
            elif node.op == 'sizeof':   # Get the size of a type
                type_name = node.expr.type.type.names[0]
                return sizeof(type_name)

        elif isinstance(node, c_ast.BinaryOp):
            left = self.arithmetic(node.left)
            right = self.arithmetic(node.right)
            if left is UNDEFINED or right is UNDEFINED:
                return UNDEFINED
            try:
                if node.op == '+':      return left + right
                elif node.op == '-':    return left - right
                elif node.op == '*':    return left * right
                elif node.op == '/':    return left / right if isinstance(left, float) or isinstance(right, float) else left // right
                elif node.op == '%':    return left % right
            except Exception as e:
                return UNDEFINED
        
        elif isinstance(node, c_ast.ArrayRef):
            id = self.__extract_id_sign(node)
            if id not in self.ids:
                raise ValueError(f"ID '{id}' not found in the symbol table.")
            
            arr = self.ids[id]
            index = []
            while isinstance(node, c_ast.ArrayRef):
                index.append(self.arithmetic(node.subscript))
                node = node.name
            index.reverse()
            
            var = arr; flags = []
            for i in index:
                var, local_f = var.read(quick_var(INT, i))
                flags.extend(local_f)
            flag.flag_raising(flags, self.flags, self.line, self.file)

        elif isinstance(node, c_ast.FuncCall):
            pass
        
        return UNDEFINED
    
    def allocmetic(self, node):

        if isinstance(node, c_ast.FuncCall):
            match node.name.name:
                case "malloc":      return "malloc", self.arithmetic(node.args.exprs[0])
                case "calloc":      return "calloc", self.arithmetic(node.args.exprs[0]) * self.arithmetic(node.args.exprs[1])
                case "realloc":     return "realloc", self.arithmetic(node.args.exprs[1])

        elif isinstance(node, c_ast.Constant):
            if node.type == 'int':
                if node.value.startswith('0x'):
                    return "true_address", "0x" + node.value[2:]

        elif isinstance(node, c_ast.ID):
            if node.name == "NULL":
                return "null", NULL
            
        return "undefined", UNDEFINED

    def t_typedecl(self, node : c_ast.Decl) -> tuple [str, str, int | float | str]:
        
        # Parse logic
        type = node.type.type.names[0]
        name = node.type.declname
        value = self.arithmetic(node.init)
        #line = node.coord.line

        # Model logic
        var = self.__parse_var(type, name, value, self.line)

        # Keep track of the variable
        self.ids[name] = var

        return (type, name, value)

    def t_ptrdecl(self, node : c_ast.Decl) -> tuple [str, str, int | float | str]:
        
        # Parse logic
        guide = node

        while (isinstance(guide.type, c_ast.PtrDecl)):
            guide = guide.type
            self.counter += 1

        type = guide.type.type.names[0]
        name = guide.type.declname
        mem_type, mem_value = self.allocmetic(node.init)
        #line = node.coord.line

        # Create size as variable
        var = self.__parse_var(INT, "@size", mem_value, self.line)

        # Model logic
        ptr = Pointer(name, type.upper(), self.counter)
        local_f = []

        if mem_type in ["malloc", "calloc", "realloc"]:
            local_f = ptr.allocate(var)
        else:
            local_f = ptr.set_value(mem_value)

        flag.flag_raising(local_f, self.flags, self.line, self.file)

        # Keep track of the pointer
        self.ids[name] = ptr

        for i in range(self.counter):
            type = f"*{type}"
        self.__reset_counter()
        return (type, name, (mem_type, mem_value))
    
    def t_arrdecl(self, node : c_ast.Decl):

        # Parse logic
        dims = []
        guide = node

        while (isinstance(guide.type, c_ast.ArrayDecl)):
            dims.append(self.arithmetic(guide.type.dim))
            guide = guide.type
            self.counter += 1
        self.__reset_counter()

        while (isinstance(guide.type, c_ast.PtrDecl)):
            guide = guide.type
            self.counter += 1

        type = guide.type.type.names[0]
        name = guide.type.declname
        value = self.__arrayinit(node.init, dims)
        #line = node.coord.line
        
        # Model logic
        size = []
        for i in range(len(dims)):
            var = self.__parse_var(INT, f"@dim[{i}]", dims[i], self.line)
            size.append(var)

        local_f = []
        arr = Array(name, type.upper(), self.counter, size, local_f)

        # Populate the array
        index = get_index_list(dims)
        for item in index:
            self.__write_in_array(arr, item, get_index_value(item, value), type)

        flag.flag_raising(local_f, self.flags, self.line, self.file)
        
        # Keep track of the array
        self.ids[name] = arr

        for i in range(self.counter):
            type = f"{type}[{dims[i]}]"
        self.__reset_counter()
        return (type, name, value)

    def t_decl(self, node : c_ast.Decl):
        if isinstance(node.type, c_ast.TypeDecl):
            return self.t_typedecl(node)
        elif isinstance(node.type, c_ast.PtrDecl):
            return self.t_ptrdecl(node)
        elif isinstance(node.type, c_ast.ArrayDecl):
            return self.t_arrdecl(node)
        elif isinstance(node.type, c_ast.FuncDecl):
            pass
        
    def t_sign_simple(self, id : str, right):
        obj = self.ids[id]

        if isinstance(obj, Variable):
            value = self.arithmetic(right)
            self.__parse_var(obj.get_type(), id, value, self.line)
            self.ids[id].set_value(value)
            
        elif isinstance(obj, Pointer):
            value = self.allocmetic(right)
            if value[0] in ["malloc", "calloc", "realloc"]:
                local_f = obj.allocate(quick_var(INT, value[1]))
                flag.flag_raising(local_f, self.flags, self.line, self.file)
            elif value[0] != "undefined":
                local_f = obj.set_value(value[1])
                flag.flag_raising(local_f, self.flags, self.line, self.file)

    def t_sign_dereference_simple(self, id : str, left, right):
        obj = self.ids[id]

        deref_c = count_nestop(left, '*')
        index = []
        for i in range(deref_c):    index.append(quick_var(INT, i))

        value = self.arithmetic(right)
        local_f = obj.write(index, quick_var(obj.get_type(), value))
        flag.flag_raising(local_f, self.flags, self.line, self.file)

    def t_sign_arr(self, id : str, left : c_ast.ArrayRef, right):
        arr = self.ids[id]

        index = []
        while isinstance(left, c_ast.ArrayRef):
            index.append(self.arithmetic(left.subscript))
            left = left.name
        index.reverse()

        value = self.arithmetic(right)

        self.__write_in_array(arr, index, value, arr.get_type())
        
    def t_sign(self, node : c_ast.Assignment):
        # Parse logic
        left = (node.lvalue)
        right = (node.rvalue)

        id = self.__extract_id_sign(left)
        if id not in self.ids:
            raise ValueError(f"ID '{id}' not found in the symbol table.")

        if isinstance(left, c_ast.ID):
            self.t_sign_simple(id, right)

        elif isinstance(left, c_ast.UnaryOp):
            if left.op == '*':       self.t_sign_dereference_simple(id, left, right)
            elif left.op == '&':     pass
        
        elif isinstance(left, c_ast.ArrayRef):
            self.t_sign_arr(id, left, right)

        #flag.flag_raising(flg, self.flags, self.line, self.file)

    def t_cond(self, node : c_ast.If):
        # Parse logic
        ids_backup = {}
        for id in self.ids:
            if isinstance(self.ids[id], Variable) or isinstance(self.ids[id], Pointer):
                ids_backup[id] = self.ids[id].copy(self.ids[id].get_name())
            else:
                ids_backup[id] = self.ids[id]

        new_visitor = Visitor()
        new_visitor.file = self.file; new_visitor.line = self.line
        new_visitor.ids = ids_backup; new_visitor.flags = []
        new_visitor.subvisitors = []

        # Traverse the condition true branch
        if node.iftrue is not None:
            for item in node.iftrue:
                self.traverse(item)
        
        # Traverse the condition false branch
        if node.iffalse is not None:
            for item in node.iffalse:
                new_visitor.traverse(item)

        self.subvisitors.append(new_visitor)

    def check_args(self, args):
        for arg in args:
            if isinstance(arg, c_ast.ArrayRef):
                id = self.__extract_id_sign(arg)
                arr = self.ids[id]
                _, local_f = arr.read(quick_var(INT, self.arithmetic(arg.subscript)))
                flag.flag_raising(local_f, self.flags, self.line, self.file)
            elif isinstance(arg, c_ast.UnaryOp):
                if arg.op == '*':
                    id = self.__extract_id_sign(arg.expr)
                    ptr = self.ids[id]
                    _, local_f = ptr.read(quick_var(INT, 0))
                    flag.flag_raising(local_f, self.flags, self.line, self.file)

    def t_call(self, node : c_ast.FuncCall):
        func_name = node.name.name
        local_f = []; args = []
        for arg in node.args.exprs:
            args.append(arg)

        self.check_args(args)

        if func_name == "free":
            id = args[0].name
            local_f = self.ids[id].free()
        
        flag.flag_raising(local_f, self.flags, self.line, self.file)

    def init_arg(self, param):
        """
        Initialize an argument variable from a function parameter.
        """
        if isinstance(param, c_ast.Decl):
            type, name, value = self.t_decl(param)
            if type.startswith('*'):
                dynl = type.count('*')
                type = re.sub(r'\*+', '', type)
                ptr = Pointer(name, type.upper(), dynl)
                local_f = ptr.allocate(quick_var(INT, 8))
                flag.flag_raising(local_f, self.flags, self.line, self.file)
                self.ids[name] = ptr
            else:
                var = self.__parse_var(type, name, value, self.line)
                self.ids[name] = var
        else:
            raise ValueError("Unsupported parameter type for initialization.")

    def traverse(self, node):    
        """
        print(node)
        for child in node:
            self.traverse(child)
        return
        """
        if not self.parse:
            return

        if hasattr(node, 'coord') and hasattr(node.coord, 'line'):
            self.line = node.coord.line

        for subvisitor in self.subvisitors:
            subvisitor.traverse(node)

        if isinstance(node, c_ast.FileAST):
            for item in node.ext:
                self.traverse(item)

        if isinstance(node, c_ast.FuncDef): #print(node.decl.name); print(node.decl.type.type.type.names[0]);
            if node.decl.name != "main":
                subvisitor = self.__subvisitor()
                #subvisitor.file = self.file + f"::{node.decl.name}"
                if node.decl.type.args is not None:
                    for param in node.decl.type.args.params:
                        subvisitor.init_arg(param)
                    for item in node.body.block_items:
                        subvisitor.traverse(item)

                # Disable parsing for subvisitors
                subvisitor.parse = False
                self.subvisitors.append(subvisitor)
                return

            # Main function handling
            #self.file = self.file + "::main"
            if node.decl.type.args is not None:
                for arg in node.decl.type.args.params:
                    self.init_arg(arg)
                    
            for item in node.body.block_items:
                self.traverse(item)
            
        if isinstance(node, c_ast.Decl):
            (self.t_decl(node))

        elif isinstance(node, c_ast.Assignment):
            (self.t_sign(node))

        elif isinstance(node, c_ast.FuncCall):
            self.t_call(node)
        
        elif isinstance(node, c_ast.If):
            self.t_cond(node)

        elif isinstance(node, c_ast.Compound):
            for item in node.block_items:
                self.traverse(item)
            