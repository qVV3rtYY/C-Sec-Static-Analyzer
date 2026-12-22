from structs.atomic import UNDEFINED
from structs.variable_v5 import Variable
from pycparser import c_ast

def ptr_from_str(ptr : str) -> tuple[str, int]:
    '''
    Convert a pointer string to a tuple of type and level.

    :param ptr: Pointer string (e.g., "*int", "**char").
    :return: Tuple containing the type and level of the pointer.
    '''
    if not ptr.startswith('*'):
        raise ValueError("Pointer string must start with '*'")

    level = 0
    while ptr[level] == '*':
        level += 1

    type_name = ptr[level:].strip()
    return (type_name, level)

def sizeof(typ: str) -> int:
    '''
    Get the size of a type in bytes.

    :param typ: Type name (e.g., "int", "char", "float").
    :return: Size of the type in bytes.
    '''
    sizes = {
        'int': 4,
        'char': 1,
        'float': 4,
        'double': 8,
    }
    if typ in sizes:
        return sizes[typ]
    else:
        raise ValueError(f"Unknown type: {typ}")
    
def array_placeholder(dims) -> list:
    '''
    Create a placeholder for an array with the given dimensions.

    :param dims: List of dimensions for the array.
    :return: A nested list representing the array structure.
    '''
    
    if len(dims) > 1:
        return [array_placeholder(dims[1:]) for _ in range(dims[0])]
    elif len(dims) == 1:
        return [UNDEFINED] * dims[0]
    return UNDEFINED

def place_array(array, placeholder):
    '''
    Place the values from array into the placeholder.
    '''
    for i in range(len(placeholder)):
        if isinstance(placeholder[i], list):
            if i < len(array):
                placeholder[i] = place_array(array[i], placeholder[i])
        else:
            if i < len(array):
                placeholder[i] = array[i]
            else:
                placeholder[i] = UNDEFINED
    return placeholder

def get_index_list(index : list[int]) -> list[list]:
    '''
    Generate a list of all possible index combinations for a multi-dimensional array.

    :param index: List of dimensions for the array.
    :return: A list of lists, where each inner list represents a possible index combination.
    '''
    result = []
    if len(index) == 0:
        return [[]]
    elif len(index) == 1:
        for i in range(index[0]):
            result.append([i])
    else:
        sub_result = get_index_list(index[1:])
        for i in range(index[0]):
            for sub in sub_result:
                result.append([i] + sub)
    return result

def get_index_value(index: list[int], values: list):
    '''
    Get the value at the specified index in a multi-dimensional array.

    :param index: List of indices for each dimension.
    :param array: The multi-dimensional array.
    :return: The value at the specified index.
    '''
    if len(index) == 0:
        return values
    elif len(index) == 1:
        if isinstance(values[index[0]], list):
            return values[index[0]][0]
        elif isinstance(values[index[0]], tuple):
            if len(values[index[0]][0]) == "true_address":
                return values[index[0]][1]
            else: return UNDEFINED
        else:
            return values[index[0]]
    else:
        return get_index_value(index[1:], values[index[0]])

def get_type_decl(node):    
    if type(node) in [c_ast.TypeDecl, c_ast.PtrDecl, c_ast.ArrayDecl, c_ast.FuncDecl, c_ast.Decl]:
        return get_type_decl(node.type)
    return node.names[0]

def quick_var(type, value):
    var = Variable("@qvar", type.upper(), [])
    var.set_value(value)
    return var

def count_nestop(node, op):
    '''
    Count the number of occurrences of nested same operator in a node.

    :param node: The AST node to check.
    :param op: The operator to count.
    :return: The count of nested same operators.
    '''
    if isinstance(node, c_ast.UnaryOp) and node.op == op:
        return 1 + count_nestop(node.expr, op)
    return 0