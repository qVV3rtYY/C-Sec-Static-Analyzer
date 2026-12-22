from pointer_v5 import Pointer
from variable_v5 import Variable
from atomic import Atomic, UNDEFINED, NULL, INT, CHAR, FLOAT
from flag import Flag, VULNERABILITY, WARNING

# Function to print the flags
def print_flags(flags):
    
    for flag in flags:
        print(f"Flag Code: {flag.get_name()}, Type: {flag.get_type()}, Message: {flag.get_detail()}")

# Test code for the Pointer class

# Create a Variable instance
var_1 = Variable("var_1", INT, [])
var_1.set_value(4)

var_5 = Variable("var_5", INT, [])
var_5.set_value(2)

var_2 = Variable("var_2", INT, [])
var_2.set_value(40)

var_3 = Variable("var_3", FLOAT, [])
var_3.set_value(3.14)

# Create a Pointer instance
ptr_1 = Pointer("ptr_1", INT, 1)
ptr_2 = Pointer("ptr_2", INT, 2)
ptr_3 = Pointer("ptr_3", FLOAT, 1)

# Print the string representation of the objects
print('=== Instances ===')
print(var_1)
print(ptr_1)
print(ptr_2)
print(ptr_3)
print('===========================')

# Test the Pointer get methods
print('=== Pointer Get Methods ===')
print(f'Name: {ptr_2.get_name()}')
print(f'Type: {ptr_2.get_type()}')
print(f'Array Level: {ptr_2.get_array_level()}, Dynamic Level: {ptr_2.get_dynamic_level()}')
print(f'Value: {ptr_2.get_value()}')
print(f'Max: {ptr_2.get_max()}')
print(f'Min: {ptr_2.get_min()}')

set_flags = ptr_2.set_value(10)

print(f'Value After Set: {ptr_2.get_value()}')
print_flags(set_flags)
print('=============================')

# Test the Pointer incompatible methods
print('=== Pointer Incompatible Methods ===')

max_flags = ptr_1.set_max(10)
print('Set Max Method - Flags:')
print_flags(max_flags)

min_flags = ptr_1.set_min(0)
print('Set Min Method - Flags:')
print_flags(min_flags)

# Test the Pointer implemented methods

print('=== Pointer Methods ===')

size = Variable("size", INT, [])
size.set_value(40)

size_float = Variable("size", FLOAT, [])
size_float.set_value(40)

allocate_flags_1 = ptr_1.allocate(size)
ptr_2.set_value(NULL)
allocate_flags_3 = ptr_3.allocate(size_float)

print('=== First Allocate ===')
print('PTR_1:')
print(ptr_1)
print_flags(allocate_flags_1)
print('PTR_2:')
print(ptr_2)
print('PTR_3:')
print(ptr_3)
print_flags(allocate_flags_3)

free_flags_1_1 = ptr_1.free()
free_flags_1 = ptr_1.free()

free_flags_2 = ptr_2.free()
free_flags_3 = ptr_3.free()

print('=== Free ===')
print('PTR_1:')
print(ptr_1)
print_flags(free_flags_1_1)
print_flags(free_flags_1)
print('PTR_2:')
print(ptr_2)
print_flags(free_flags_2)
print('PTR_3:')
print(ptr_3)
print_flags(free_flags_3)

size_neg = Variable("size", INT, [])
size_neg.set_value(-40)


ptr_1.allocate(size)
allocate_flags_1 = ptr_1.allocate(size)
allocate_flags_2 = ptr_2.allocate(size_neg)
allocate_flags_3 = ptr_3.allocate(size)

print('=== Second Allocate Only with vulnerabilities ===')
print('PTR_1:')
print(ptr_1)
print_flags(allocate_flags_1)
print('PTR_2:')
print(ptr_2)
print_flags(allocate_flags_2)
print('PTR_3:')
print(ptr_3)
print_flags(allocate_flags_3)

ptr_2.allocate(size)

write_flags_1 = ptr_1.write([var_1], var_1)
write_flags_2 = ptr_2.write([var_1], var_1)
write_flags_3 = ptr_3.write([var_1], var_1)
write_flags_1_1 = ptr_1.write([var_2], var_1)
write_flags_1_2 = ptr_1.write([var_3], var_1)
write_flags_2_1 = ptr_2.write([var_1], ptr_1)
write_flags_2_2 = ptr_2.write([var_1], ptr_3)

print('=== Write Value ===')
print('Correct Write:')
print_flags(write_flags_1)
print('Int to Int **:')
print_flags(write_flags_2)
print('Int to Float *:')
print_flags(write_flags_3)
print('Out of bounds write:')
print_flags(write_flags_1_1)
print('Wrong Type Write:')
print_flags(write_flags_1_2)
print('Pointer to Pointer Write:')
print_flags(write_flags_2_1)
print('Pointer Float to Pointer Int Write:')
print_flags(write_flags_2_2)

read_value_1, read_flags_1 = ptr_1.read(var_1)
read_value_2, read_flags_2 = ptr_2.read(var_1)
read_value_3, read_flags_3 = ptr_3.read(var_2)
read_value_4, read_flags_4 = ptr_1.read(var_5)
read_value_5, read_flags_5 = ptr_2.read(var_5)

print('=== Read Value ===')
print('PTR_1 Read Value:', read_value_1)
print_flags(read_flags_1)
print('PTR_2 Read Value:', read_value_2)
print_flags(read_flags_2)
print('PTR_3 Read Value:', read_value_3)
print_flags(read_flags_3)
print('PTR_1 Read Value:', read_value_4)
print_flags(read_flags_4)
print('PTR_2 Read Value:', read_value_5)
print_flags(read_flags_5)

ptr_4 = Pointer("ptr_4", INT, 1)

set_flags_1 = ptr_4.set_value(ptr_1)
set_flags_2 = ptr_3.set_value(NULL)
set_flags_3 = ptr_2.set_value(UNDEFINED)

print('=== Set Value ===')
print('PTR_4:')
print(ptr_4)
print_flags(set_flags_1)
print('PTR_3')
print(ptr_3)
print_flags(set_flags_2)
print('PTR_2')
print(ptr_2)
print_flags(set_flags_3)

ptr_4.free()

read_value_1, read_flags_1 = ptr_1.read(var_1)
read_value_2, read_flags_2 = ptr_2.read(var_1)
read_value_3, read_flags_3 = ptr_3.read(var_2)

print('=== Read and Write after Free ===')
print('PTR_1 Read Value:', read_value_1)
print_flags(read_flags_1)
print('PTR_2 Read Value:', read_value_2)
print_flags(read_flags_2)
print('PTR_3 Read Value:', read_value_3)
print_flags(read_flags_3)