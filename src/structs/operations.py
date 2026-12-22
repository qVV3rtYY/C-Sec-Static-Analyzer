# Import the necessary modules
from .flag import Flag, WARNING, VULNERABILITY
from .atomic import Atomic, INT, FLOAT, CHAR, UNDEFINED, NULL
from .variable_v5 import Variable

# Define the operations constants
ADD = 'ADD'
SUB = 'SUB'
MUL = 'MUL'
DIV = 'DIV'
MOD = 'MOD'

OR = 'OR'
AND = 'AND'

EQUAL = 'EQUAL'
GREATER = 'GREATER'
GREATER_EQUAL = 'GREATER_EQUAL'
LESS = 'LESS'
LESS_EQUAL = 'LESS_EQUAL'
NOT_EQUAL = 'NOT_EQUAL'

# Define the possible operations between atomic elements

# Arithmetic operations

def add(v1: Atomic, v2: Atomic) -> tuple[Variable, list[Flag]]:
    '''
    Arithmetic add of two atomic objects.

    :param v1: The first object to add.
    :param v2: The second object to add.
    :return: A tuple containing the result of the addition and a list of flags with possible issues.
    '''

    return arithmetic_operation_atomic(v1, v2, ADD)
    

def sub(v1: Atomic, v2: Atomic) -> tuple[Variable, list[Flag]]:
    '''
    Arithmetic subtract of two atomic objects.

    :param v1: The first object to subtract.
    :param v2: The second object to subtract.
    :return: A tuple containing the result of the subtraction and a list of flags with possible issues.
    '''
    
    return arithmetic_operation_atomic(v1, v2, SUB)

def mul(v1: Atomic, v2: Atomic) -> tuple[Variable, list[Flag]]:
    '''
    Arithmetic multiplication of two atomic objects.

    :param v1: The first object to multiply.
    :param v2: The second object to multiply.
    :return: A tuple containing the result of the multiplication and a list of flags with possible issues.
    '''
    
    return arithmetic_operation_atomic(v1, v2, MUL)

def div(v1: Atomic, v2: Atomic) -> tuple[Variable, list[Flag]]:
    '''
    Arithmetic division of two atomic objects.

    :param v1: The dividend object.
    :param v2: The divisor object.
    :return: A tuple containing the result of the division and a list of flags with possible issues.
    '''
    
    return arithmetic_operation_atomic(v1, v2, DIV)

def mod(v1: Atomic, v2: Atomic) -> tuple[Variable, list[Flag]]:
    '''
    Arithmetic modulo of two atomic objects.

    :param v1: The dividend object.
    :param v2: The divisor object.
    :return: A tuple containing the result of the modulo and a list of flags with possible issues.
    '''
    
    return arithmetic_operation_atomic(v1, v2, MOD)

def inc(v1: Atomic) -> tuple[Variable, list[Flag]]:
    '''
    Arithmetic incriment of an atomic object.

    :param v1: The object to increment.
    :return: A tuple containing the result of the increment and a list of flags with possible issues.
    '''
    
    # Create the increment variable
    incr = Variable("inc", INT, [])
    incr.set_value(1)

    # Calculate the increment
    return arithmetic_operation_atomic(v1, incr, ADD)

def dec(v1: Atomic) -> tuple[Variable, list[Flag]]:
    '''
    Arithmetic decrement of an atomic object.

    :param v1: The object to decrement.
    :return: A tuple containing the result of the decrement and a list of flags with possible issues.
    '''
    
    # Create the decrement variable
    dcr = Variable("dec", INT, [])
    dcr.set_value(1)

    # Calculate the increment
    return arithmetic_operation_atomic(v1, dcr, SUB)

def pos(v1: Atomic) -> tuple[Variable, list[Flag]]:
    '''
    Arithmetic positive of an atomic object.

    :param v1: The object to positive.
    :return: A tuple containing the result of the positive and a list of flags with possible issues.
    '''
    
    # Create the zero variable
    zero = Variable("zero", INT, [])
    zero.set_value(0)

    # Calculate the increment
    return arithmetic_operation_atomic(zero, v1, ADD)

def neg(v1: Atomic) -> tuple[Variable, list[Flag]]:
    '''
    Arithmetic negation of an atomic object.

    :param v1: The object to negate.
    :return: A tuple containing the result of the negation and a list of flags with possible issues.
    '''
    
    # Create the zero variable
    zero = Variable("zero", INT, [])
    zero.set_value(0)

    # Calculate the increment
    return arithmetic_operation_atomic(zero, v1, SUB)

# Boolean operations

def c_bool(v1: Atomic) -> tuple[Variable, list[Flag]]:
    '''
    Logical operation for an atomic object.

    :param v1: The object.
    :return: A tuple containing the result of the logical conversion and a list of flags with possible issues.
    '''
    
    # Create the false variable
    zero = Variable("zero", INT, [])
    zero.set_value(0)

    # Calculate the or
    return logical_operation_atomic(zero, v1, OR)

def c_not(v1: Atomic) -> tuple[Variable, list[Flag]]:
    '''
    Logical NOT of an atomic object.

    :param v1: The object.
    :return: A tuple containing the result of the NOT and a list of flags with possible issues.
    '''
    
    # Boolify the atomic
    booled, flags = c_bool(v1)

    # Change its value to the oposite
    if booled.get_value() != UNDEFINED:

        if booled.get_value() == 0:
            booled.set_value(1)
        else:
            booled.set_value(0)

    # Return the final result
    return booled, flags

def c_or(v1: Atomic, v2: Atomic) -> tuple[Variable, list[Flag]]:
    '''
    Logical OR of two atomic objects.

    :param v1: The first object.
    :param v2: The second object.
    :return: A tuple containing the result of the OR and a list of flags with possible issues.
    '''
    
    return logical_operation_atomic(v1, v2, OR)

def c_and(v1: Atomic, v2: Atomic) -> tuple[Variable, list[Flag]]:
    '''
    Logical AND of two atomic objects.

    :param v1: The first object.
    :param v2: The second object.
    :return: A tuple containing the result of the AND and a list of flags with possible issues.
    '''
    
    return logical_operation_atomic(v1, v2, AND)

def c_equal(v1: Atomic, v2: Atomic) -> tuple[Variable, list[Flag]]:
    '''
    Logical equal of two atomic objects.

    :param v1: The first object.
    :param v2: The second object.
    :return: A tuple containing the result of the equal and a list of flags with possible issues.
    '''
    
    return comparative_operation_atomic(v1, v2, EQUAL)

def c_not_equal(v1: Atomic, v2: Atomic) -> tuple[Variable, list[Flag]]:
    '''
    Logical not equal of two atomic objects.

    :param v1: The first object.
    :param v2: The second object.
    :return: A tuple containing the result of the not equal and a list of flags with possible issues.
    '''
    
    return comparative_operation_atomic(v1, v2, NOT_EQUAL)

def c_greater(v1: Atomic, v2: Atomic) -> tuple[Variable, list[Flag]]:
    '''
    Logical greater of two atomic objects.

    :param v1: The first object.
    :param v2: The second object.
    :return: A tuple containing the result of the greater and a list of flags with possible issues.
    '''
    
    return comparative_operation_atomic(v1, v2, GREATER)

def c_greater_equal(v1: Atomic, v2: Atomic) -> tuple[Variable, list[Flag]]:
    '''
    Logical greater or equal of two atomic objects.

    :param v1: The first object.
    :param v2: The second object.
    :return: A tuple containing the result of the greater or equal and a list of flags with possible issues.
    '''
    
    return comparative_operation_atomic(v1, v2, GREATER_EQUAL)

def c_lower(v1: Atomic, v2: Atomic) -> tuple[Variable, list[Flag]]:
    '''
    Logical lower of two atomic objects.

    :param v1: The first object.
    :param v2: The second object.
    :return: A tuple containing the result of the lower and a list of flags with possible issues.
    '''
    
    return comparative_operation_atomic(v1, v2, LESS)

def c_lower_equal(v1: Atomic, v2: Atomic) -> tuple[Variable, list[Flag]]:
    '''
    Logical lower or equal of two atomic objects.

    :param v1: The first object.
    :param v2: The second object.
    :return: A tuple containing the result of the lower or equal and a list of flags with possible issues.
    '''
    
    return comparative_operation_atomic(v1, v2, LESS_EQUAL)

# Console operations

def read_user(dest: list[Atomic]) -> tuple[list[Atomic], list[Flag]]:
    '''
    Read of stdin for a list of atomic objects.

    :param dest: The list of atomic objects to store the readen values.
    :return: A tuple containing the result of the read and a list of flags with possible issues.
    '''

    # Create the list of final flags
    flags = []

    # Set all the variables to undefined
    for obj in dest:

        set_flags = obj.set_value(UNDEFINED)

        # Expand the list of flags
        flags.extend(set_flags)

    # Return the final list of variables and flags
    return dest, flags

# Utility functions

def check_variable(var: Atomic) -> bool:
    '''
    Check if an atomic object is a variable.

    :param var: The atomic object to check.
    :return: The result of the checking of the atomic object.
    '''

    return var.get_array_level() == 0 and var.get_dynamic_level() == 0

def arithmetic_operation(v1: object, v2: object, op: str) -> object:
    '''
    Execute an arithmetic operation between two values (that can be undefined).

    :param v1: The first value.
    :param v2: The second value.
    :param op: The operation.
    :return: The resulting value.
    '''

    # Placeholder for the final value
    res = UNDEFINED

    # Check if any of the values is undefined
    if (v1 != UNDEFINED) and (v2 != UNDEFINED):
        
        # Check what operation was request
        
        # Addition
        if op == ADD:
            res = v1 + v2

        # Substraction
        if op == SUB:
            res = v1 - v2

        # Multiplication
        if op == MUL:
            res = v1 * v2

        # Division
        if op == DIV:
            res = v1 / v2

        # Modulo
        if op == MOD:
            res = v1 % v2

    # Return the result of the operation
    return res

def arithmetic_operation_atomic(v1: Atomic, v2: Atomic, op: str) -> tuple[Variable, list[Flag]]:
    '''
    Execute an arithmetic operation between two atomic objects.

    :param v1: The first object.
    :param v2: The second object.
    :param op: The operation.
    :return: A tuple containing the result of the operation and a list of flags with possible issues.
    '''

    # Create the result variable
    res = Variable("res", FLOAT, [])

    # Check if both the atomic objects are variables
    if (not check_variable(v1)) or (not check_variable(v2)):

        # Create an invalid type converstion flag
        return res, [Flag("704", VULNERABILITY, "Trying to convert a non-arithmetical object to an arithmetical operation.")]
    
    # Get the values from the variables
    v1_val = v1.get_value()
    v2_val = v2.get_value()
    v1_max = v1.get_max()
    v2_max = v2.get_max()
    v1_min = v1.get_min()
    v2_min = v2.get_min()

    # Calculate the result
    res_val = arithmetic_operation(v1_val, v2_val, op)
    res_max = arithmetic_operation(v1_max, v2_max, op)
    res_min = arithmetic_operation(v1_min, v2_min, op)

    # Populate the result variable
    res.set_value(res_val)
    res.set_max(res_max)
    res.set_max(res_min)

    # Return the result
    return res, []

def intify(v: bool) -> int:
    '''
    Convert a bool into integer value.

    :param v: The bool to convert.
    :return: The resulting integer value.
    '''

    # Placeholder for the final converted value
    final = 0

    # Check if bool is true
    if v:
        final = 1

    # Return the conversion
    return final

def boolify_interval(min: object, max: object) -> object:
    '''
    Convert an interval into a boolean object.

    :param min: The minimum of the interval.
    :param max: The maximum of the interval.
    :return: The result of the conversion.
    '''

    # Assume the value is undefined
    final = UNDEFINED

    # Check if min and max are the same
    if min == max:
        final = min

    # Check if both min and max are below 0 or above 0
    if min < 0 and max < 0 or min > 0 and max > 0:
        final = 1

    # Return the final conclusion
    return final

def boolify_pointer(v: object) -> object:
    '''
    Convert a pointer into a bool type.

    :param v: The value of the pointer.
    :return: The converted value.
    '''

    # Convert the values in case of pointers
    if v != UNDEFINED:

        # Check if pointer is null
        if v == NULL:
            v = 0

        else:
            v += 1

    # Return the final converted value
    return v

def boolify(v: Atomic) -> object:
    '''
    Convert an atomic object into a bool type

    :param v: The object to convert.
    :return: The converted value.
    '''

    # Assume the value will be undefined
    final = UNDEFINED

    # Check if atomic is a variable
    if (v.get_dynamic_level() == 0):

        final = boolify_interval(v.get_min(), v.get_max())

    # Check if it is a pointer
    else:

        final = boolify_pointer(v.get_value())

    # Return the final conversion
    return final

def logical_operations(v1: object, v2: object, op: str) -> object:
    '''
    Execute a logical operation between two values (that can be undefined).

    :param v1: The first value.
    :param v2: The second value.
    :param op: The operation.
    :return: The resulting value.
    '''

    # Placeholder for the final value
    res = UNDEFINED

    # Check if any of the values is undefined
    if (v1 != UNDEFINED) and (v2 != UNDEFINED):

        # Check what operation was request
        
        # Or
        if op == OR:
            res = intify((v1 != 0) or (v2 != 0))

        # And
        if op == AND:
            res = intify((v1 != 0) and (v2 != 0))

    # Return the final value
    return res

def logical_operation_atomic(v1: Atomic, v2: Atomic, op: str) -> tuple[Variable, list[Flag]]:
    '''
    Execute a logical operation between two atomic objects.

    :param v1: The first object.
    :param v2: The second object.
    :param op: The operation.
    :return: A tuple containing the result of the operation and a list of flags with possible issues.
    '''

    # Create the result variable
    res = Variable("res", INT, [])

    # Check if both the atomic objects are not array
    if v1.get_array_level() != 0 or v2.get_array_level() != 0:

        # Create an invalid type converstion flag
        return res, [Flag("704", VULNERABILITY, "Trying to convert a non-logical object to a logical operation.")]
    
    # Get the values from the variables
    v1_val = boolify(v1)
    v2_val = boolify(v2)

    # Calculate the result
    res_val = logical_operations(v1_val, v2_val, op)

    # Populate the result variable
    res.set_value(res_val)

    # Return the result
    return res, []

def comparative_operation(v1: tuple[object,object,object], v2: tuple[object,object,object], op: str) -> object:
    '''
    Execute a comparative operation between two values (that can be undefined).

    :param v1: The first value.
    :param v2: The second value.
    :param op: The operation.
    :return: The resulting value.
    '''

    # Placeholder for the final value
    res = UNDEFINED

    # Check if any of the values is undefined
    if (v1[0] != UNDEFINED) and (v2[0] != UNDEFINED):

        # Check what operation was request
        
        # Equal
        if op == EQUAL:
            res = intify(v1[0] == v2[0])

        # Not Equal
        if op == NOT_EQUAL:
            res = intify(v1[0] != v2[0])

    # Check if the min of v1 and max of v2 are undefined
    if (v1[1] != UNDEFINED) and (v2[2] != UNDEFINED):

        # Check what operation was request
        
        # Greater
        if op == GREATER:
            res = intify(v1[1] > v2[2])

        # Greater Equal
        if op == GREATER_EQUAL:
            res = intify(v1[1] >= v2[2])

    # Check if the max of v1 and min of v2 are undefined
    if (v1[2] != UNDEFINED) and (v2[1] != UNDEFINED):

        # Check what operation was request
        
        # Lower
        if op == LESS:
            res = intify(v1[1] < v2[2])

        # Lower Equal
        if op == LESS_EQUAL:
            res = intify(v1[1] <= v2[2])

    # Return the final value
    return res

def comparative_operation_atomic(v1: Atomic, v2: Atomic, op: str) -> tuple[Variable, list[Flag]]:
    '''
    Execute a comparative operation between two atomic objects.

    :param v1: The first object.
    :param v2: The second object.
    :param op: The operation.
    :return: A tuple containing the result of the operation and a list of flags with possible issues.
    '''

    # Create the result variable
    res = Variable("res", INT, [])

    # Check if both the atomic objects are variables
    if (not check_variable(v1)) or (not check_variable(v2)):

        # Create an invalid type converstion flag
        return res, [Flag("704", VULNERABILITY, "Trying to convert a non-comparative object to a comparative operation.")]
    
    # Get the values from the variables
    v1_val = v1.get_value()
    v2_val = v2.get_value()
    v1_max = v1.get_max()
    v2_max = v2.get_max()
    v1_min = v1.get_min()
    v2_min = v2.get_min()

    # Calculate the result
    res_val = arithmetic_operation([v1_val,v1_min,v1_max], [v2_val,v2_min,v2_max], op)

    # Populate the result variable
    res.set_value(res_val)

    # Return the result
    return res, []