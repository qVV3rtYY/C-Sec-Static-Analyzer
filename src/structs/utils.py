# Import necessary modules
from .atomic import Atomic, UNDEFINED, NULL, INT, CHAR, FLOAT
from .variable_v5 import Variable
from .flag import Flag, VULNERABILITY, WARNING

# Size related utilities

def treat_size(size: Atomic) -> tuple[object, list[Flag]]:
    '''
    Check if the size is a valid size for an array or memory allocation.
    
    :param size: The size to check.
    :return: A tuple containing the final converted size and a list of flags indicating any issues.
    '''

    # Create the flags list
    flags = []

    # Validate the type of the variable for size
    if size.get_array_level() != 0 or size.get_dynamic_level() != 0 or size.get_type() not in {INT, CHAR}:

        # Create the undefined size variable
        tmp_size = Variable(f"tmp_size", INT, [])
        tmp_size.set_value(UNDEFINED)
            
        # Create the invalid type flag
        flags.append(Flag("704", VULNERABILITY, f"Given size is not of a valid type."))

    # In case the size is of correct type
    else:

        # Create the size variable for this pointer
        tmp_size = Variable(f"tmp_size", INT, [])
        tmp_size.set_value(size.get_value())
        tmp_size.set_max(size.get_max())
        tmp_size.set_min(size.get_min())

    # Check if the size value is valid
    if (not check_size(tmp_size.get_value())) and ((not check_size(tmp_size.get_max())) or (not check_size(tmp_size.get_min()))):

        # Set the size to UNDEFINED
        tmp_size.set_value(UNDEFINED)
        
        # Create the invalid size flag
        flags.append(Flag("131", VULNERABILITY, f"Given value is not a possible size value, size must be a positive integer."))

    # Return the size and flags
    return tmp_size.get_value(), flags

def check_size(size: object) -> bool:
    '''
    Check if the given size is valid.

    :param size: The size to check.
    :return: True if the size is valid, False otherwise.
    '''

    # Check if the size is not undefined and greater than 0
    return size != UNDEFINED and size > 0

# Index related utilities

def treat_index(index: Atomic, size: object) -> tuple[object, list[Flag]]:
    '''
    Check if the index is a valid size for an array or memory allocation.

    :param index: The index to check.
    :param size: The size to check.
    :return: A tuple containing the final converted index and a list of flags indicating any issues.
    '''

    # Create the flags list
    flags = []

    # Validate the type of the variable for index
    if index.get_array_level() != 0 or index.get_dynamic_level() != 0 or index.get_type() not in {INT, CHAR}:

        # Create the undefined size variable
        tmp_index = Variable(f"tmp_index", INT, [])
        tmp_index.set_value(UNDEFINED)
            
        # Create the invalid type flag
        flags.append(Flag("704", VULNERABILITY, f"Given index is not of a valid type."))

    # In case the size is of correct type
    else:

        # Create the size variable for this pointer
        tmp_index = Variable(f"tmp_index", INT, [])
        tmp_index.set_value(index.get_value())
        tmp_index.set_max(index.get_max())
        tmp_index.set_min(index.get_min())

    # Check if the index value is valid
    if (not check_index(tmp_index.get_value(), size)) and ((not check_index(tmp_index.get_max(), size)) or (not check_index(tmp_index.get_min(), size))):

        # Set the size to UNDEFINED
        tmp_index.set_value(UNDEFINED)
        
        # Create the invalid size flag
        flags.append(Flag("119", VULNERABILITY, f"Given index value accesses a value that is out of bounds for the given size."))

    # Return the size and flags
    return tmp_index.get_value(), flags

def check_index(index: object, size: object) -> bool:
    '''
    Check if the given index is valid.

    :param index: The index to check.
    :param size: The size to check.
    :return: True if the index is valid, False otherwise.
    '''

    # Check if the size is not undefined and greater than 0
    return size != UNDEFINED and index != UNDEFINED and index >= 0 and index < size