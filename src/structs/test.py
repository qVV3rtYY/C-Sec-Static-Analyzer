from variable_v5 import Variable, INT_MAX, INT_MIN
from atomic import Atomic, UNDEFINED, NULL, INT, CHAR, FLOAT
from flag import Flag, VULNERABILITY, WARNING

# Function to print the flags
def print_flags(flags):
    
    for flag in flags:
        print(f"Flag Code: {flag.get_name()}, Type: {flag.get_type()}, Message: {flag.get_detail()}")

# Test code for the Variable class

# Create a list for storing flags
flags_int = []
flags_float = []
flags_char = []

# Create a Variable instance
var_1_int = Variable("var_1", "INT", flags_int)
var_2_float = Variable("var_2", "FLOAT", flags_float)
var_3_char = Variable("var_3", "CHAR", flags_char)

# Print the string representation of the variable
print('=== Variable Instances ===')
print(var_1_int)
print('Flags:')
print_flags(flags_int)
print('===========================')
print(var_2_float)
print('Flags:')
print_flags(flags_float)
print('===========================')
print(var_3_char)
print('Flags:')
print_flags(flags_char)
print('===========================')

# Test the Variable get methods
print('=== Variable Get Methods ===')
print(f'Name: {var_1_int.get_name()}')
print(f'Type: {var_1_int.get_type()}')
print(f'Array Level: {var_1_int.get_array_level()}, Dynamic Level: {var_1_int.get_dynamic_level()}')
print(f'Value: {var_1_int.get_value()}')
print(f'Max: {var_1_int.get_max()}')
print(f'Min: {var_1_int.get_min()}')

var_1_int.set_value(10)

print('=============================')
print(f'Value: {var_1_int.get_value()}')
print(f'Max: {var_1_int.get_max()}')
print(f'Min: {var_1_int.get_min()}')
print('=============================')

# Test the Variable incompatible methods
print('=== Variable Incompatible Methods ===')

_ , read_flags = var_1_int.read(var_2_float)
print('Read Method - Flags:')
print_flags(read_flags)

write_flags = var_1_int.write([var_2_float], var_3_char)
print('Write Method - Flags:')
print_flags(write_flags)

allocate_flags = var_1_int.allocate(var_2_float)
print('Allocate Method - Flags:')
print_flags(allocate_flags)

free_flags = var_1_int.free()
print('Free Method - Flags:')
print_flags(free_flags)

reallocate_flags = var_1_int.reallocate(var_2_float)
print('Reallocate Method - Flags:')
print_flags(reallocate_flags)

# Test the Variable implemented methods

print('=== Variable Set Methods ===')

set_flags_int = var_1_int.set_value(10)
set_flags_float = var_2_float.set_value(10.3)
set_flags_char = var_3_char.set_value("a")

print('=== Valid Set Value ===')
print('INT:')
print(var_1_int)
print_flags(set_flags_int)
print('FLOAT:')
print(var_2_float)
print_flags(set_flags_float)
print('CHAR:')
print(var_3_char)
print_flags(set_flags_char)

set_flags_int = var_1_int.set_value('olaaa')
set_flags_float = var_2_float.set_value(97)
set_flags_char = var_3_char.set_value(68)

print('=== One invalid Set Value ===')
print('INT:')
print(var_1_int)
print_flags(set_flags_int)
print('FLOAT:')
print(var_2_float)
print_flags(set_flags_float)
print('CHAR:')
print(var_3_char)
print_flags(set_flags_char)

set_flags_int = var_1_int.set_value(INT_MAX + 1)
set_flags_float = var_2_float.set_value(3.402823466e+38 + 1)
set_flags_char = var_3_char.set_value(UNDEFINED)

print('=== Overflow Set Value ===')
print('INT:')
print(var_1_int)
print_flags(set_flags_int)
print('FLOAT:')
print(var_2_float)
print_flags(set_flags_float)
print('CHAR:')
print(var_3_char)
print_flags(set_flags_char)

set_flags_int = var_1_int.set_max(INT_MIN - 1)
set_flags_float = var_2_float.set_min(0.0)
set_flags_char = var_3_char.set_max(100)

print('=== Valid Set Max/Min ===')
print('INT:')
print(var_1_int)
print_flags(set_flags_int)
print('FLOAT:')
print(var_2_float)
print_flags(set_flags_float)
print('CHAR:')
print(var_3_char)
print_flags(set_flags_char)