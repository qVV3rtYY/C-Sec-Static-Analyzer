from array_v5 import Array
from pointer_v5 import Pointer
from variable_v5 import Variable
from atomic import Atomic, UNDEFINED, NULL, INT, CHAR, FLOAT
from flag import Flag, VULNERABILITY, WARNING

# Function to print the flags
def print_flags(flags):
    
    for flag in flags:
        print(f"Flag Code: {flag.get_name()}, Type: {flag.get_type()}, Message: {flag.get_detail()}")

# Test code for the Array class

# Create the variable instances
var_1 = Variable("var_1", INT, [])
var_1.set_value(4)

var_2 = Variable("var_2", INT, [])
var_2.set_value(10)

var_3 = Variable("var_3", FLOAT, [])
var_3.set_value(10)

# Create the pointer instances
ptr_1 = Pointer('ptr_1', INT, 2)
ptr_2 = Pointer('ptr_1', INT, 1)

# Create the array instances
flags_1 = []
flags_2 = []
flags_3 = []

arr_1 = Array('arr_1', INT, 0, [var_2], flags_1)
arr_2 = Array('arr_2', INT, 0, [var_2,var_2], flags_2)
arr_3 = Array('arr_3', INT, 2, [var_2], flags_3)

# Print the string representation of the array
print('=== Array Instances ===')
print(arr_1)
print('Flags:')
print_flags(flags_1)
print('===========================')
print(arr_2)
print('Flags:')
print_flags(flags_2)
print('===========================')
print(arr_3)
print('Flags:')
print_flags(flags_3)
print('===========================')

# Test the array get methods
print('=== Array Get Methods ===')
print(f'Name: {arr_1.get_name()}')
print(f'Type: {arr_1.get_type()}')
print(f'Array Level: {arr_1.get_array_level()}, Dynamic Level: {arr_1.get_dynamic_level()}')

# Test the Array incompatible methods
print('=== Array Incompatible Methods ===')

value = arr_1.get_value()
print('Get Method - Value:')
print(value)

max = arr_1.get_max()
print('Get Max Method - Value:')
print(max)

min = arr_1.get_min()
print('Get Min Method - Value:')
print(min)

get_flags = arr_1.set_value(10)
print('Set Method - Flags:')
print_flags(get_flags)

max_flags = arr_1.set_max(10)
print('Set Max Method - Flags:')
print_flags(max_flags)

min_flags = arr_1.set_min(10)
print('Set Min Method - Flags:')
print_flags(min_flags)

allocate_flags = arr_1.allocate(var_2)
print('Allocate Method - Flags:')
print_flags(allocate_flags)

free_flags = arr_1.free()
print('Free Method - Flags:')
print_flags(free_flags)

reallocate_flags = arr_1.reallocate(var_2)
print('Reallocate Method - Flags:')
print_flags(reallocate_flags)

# Test the Array implemented methods

print('=== Array Implemented Methods ===')

writef_1 = arr_1.write([var_1], var_2)
writef_2 = arr_1.write([var_1], var_3)
writef_3 = arr_1.write([var_1], ptr_1)
writef_4 = arr_1.write([var_1], arr_2)
writef_5 = arr_2.write([var_1,var_1], var_2)
writef_6 = arr_2.write([var_1], var_2)
writef_7 = arr_2.write([var_1,var_1,var_1], var_2)
writef_8 = arr_3.write([var_1], ptr_1)
writef_9 = arr_3.write([var_1], ptr_2)
writef_10 = arr_3.write([var_1], var_1)

print('=== Write Value ===')
print('Correct:')
print_flags(writef_1)
print('Incorrect Type - Float:')
print_flags(writef_2)
print('Incorrect Type - Pointer:')
print_flags(writef_3)
print('Incorrect Type - Array:')
print_flags(writef_4)
print('Correct:')
print_flags(writef_5)
print('Incorrect Access - 1:')
print_flags(writef_6)
print('Incorrect Access - 3:')
print_flags(writef_7)
print('Correct:')
print_flags(writef_8)
print('Incorrect Type - Pointer:')
print_flags(writef_9)
print('Incorrect Type - Variable:')
print_flags(writef_10)

read_value_1, readf_1 = arr_2.read(var_1)
read_value_2, readf_2 = arr_2.read(var_2)
read_value_3, readf_3 = read_value_1.read(var_1)

print('=== Read Value ===')
print('Correct:')
print(read_value_1)
print_flags(readf_1)
print('Out of bounds:')
print(read_value_2)
print_flags(readf_2)
print('Correct')
print(read_value_3)
print_flags(readf_3)