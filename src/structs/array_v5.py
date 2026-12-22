from .atomic import Atomic, UNDEFINED, NULL, INT, CHAR, FLOAT
from .pointer_v5 import Pointer
from .variable_v5 import Variable
from .flag import Flag, VULNERABILITY, WARNING
from .utils import treat_size, treat_index

class Array(Atomic):
    '''
    A class representing any possible array.
    It is used to manage the array, its state, and
    possible contents.
    '''

    def __init__(self, name: str, type: str, dynamic_level: int, size: list[Atomic], flags: list[Flag]):
        '''
        Initialize an Array instance.

        :param name: Name of the array.
        :param type: Type of the array.
        :param dynamic_level: Dynamic level of the types the array stores.
        :param size: Size of the array.
        :param flags: List of flags to place any flag related to the initialization of the array.
        '''

        # Validate the type of the variable
        if type not in {INT, FLOAT, CHAR}:
            raise NotImplementedError("Only variable types of 'int', 'float' or 'char' are supported.")
        
        # Validate the dynamic level of the array
        if dynamic_level < 0:
            raise ValueError("The dynamic level of an array must be at least 0.")
        
        # Validate the size of the array
        if len(size) == 0:
            raise ValueError("The size must have at least one dimension.")
        
        # Associate the attributes
        self.__name = name
        self.__type = type
        self.__dynamic_level = dynamic_level
        self.__array_level = len(size)

        # Check and treat this level's size
        new_size, size_flags = treat_size(size[0])

        # Extend the flags with the size_flags
        flags.extend(size_flags)

        # Check if size is defined
        if new_size != UNDEFINED:

            # Create the elements dictionary
            self.__elements = dict()

            # Check if it is not the last level
            if len(size) > 1:

                # Create all the sub-arrays
                for i in range(new_size):

                    # Create a sub-array of the next level
                    self.__elements[i] = Array('sub', self.__type, self.__dynamic_level, size[1:], flags)

        # Set the size value
        self.__size = new_size

    def __str__(self):
        '''
        Get the string representation of the array.

        :return: The string representation of the array.
        '''
        
        # Define the color codes for terminal output
        redcolor = "\033[91m"
        endcolor = "\033[0m"

        # Create the string representation of the array
        show = ""
        if self.__name != "sub":
            show = f"Array(name={self.__name}, type={self.__type}, array_level={self.__array_level}, dynamic_level={self.__dynamic_level}, size={self.__size}), Elements"

        show += f" {redcolor}[" + endcolor
        for item in self.__elements:
            if isinstance(self.__elements[item], Variable) or isinstance(self.__elements[item], Pointer):
                show += str(self.__elements[item].get_value()) + "; "
            else:
                show += str(self.__elements[item])

        show += f"{redcolor}]{endcolor}"

        return show

    def get_name(self) -> str:
        '''
        Get the name of the array.

        :return: The name of the array.
        '''

        return self.__name
    
    def get_type(self) -> str:
        '''
        Get the type of the array.

        :return: The type of the array.
        '''

        return self.__type
    
    def get_array_level(self) -> int:
        '''
        Get the level of the array.

        :return: The level of the array.
        '''

        return self.__array_level
    
    def get_dynamic_level(self) -> int:
        '''
        Get the dynamic level of the array.

        :return: The dynamic level of the array.
        '''

        return self.__dynamic_level

    def read(self, index: 'Atomic') -> tuple['Atomic', list[Flag]]:
        '''
        Read an element from the array.

        :param index: The index of the value to read.
        :return: A list of flags indicating any issues.
        '''

        # Check if the index is a valid value
        new_index, flags = treat_index(index, self.__size)

        # Create final output in case it doesn't exist
        if self.__array_level != 1:
            
            # Create the undefined size array
            final = Array('tmp_out', self.__type, self.__dynamic_level, [Variable('tmp_size', INT, [])], [])

        else:

            # Create an undefined warning flag
            if new_index != UNDEFINED and new_index not in self.__elements:
                flags.append(Flag("Undefined", WARNING, f"Reading from an index which hasn't had its value defined in the memory slot."))

            if self.__dynamic_level != 0:

                # Create the pointer
                final = Pointer('tmp_out', self.__type, self.__dynamic_level)

                # Set it to undefined in case the index is not valid
                if new_index == UNDEFINED:
                    final.set_value(UNDEFINED)

            else:

                # Create the variable
                final = Variable('tmp_out', self.__type, [])

        # Check if index is a readable index
        if new_index != UNDEFINED and new_index in self.__elements:

            # Check if the read value is an array
            if self.__array_level != 1:

                # Read the array in the memory
                final = self.__elements[new_index]

            else:

                # Read the variable in the memory
                final = self.__elements[new_index].copy("tmp_out")

        # Return the possible flags
        return final, flags

    def write(self, index: list['Atomic'], value: 'Atomic') -> list[Flag]:
        '''
        Write a value to the array.

        :param index: The index of the array to write in.
        :param value: The value to write.
        :return: A list of flags indicating any issues.
        '''

        # Create the flags list
        flags = []

        # Check if the list of index is of correct level
        if len(index) == 1 and self.__array_level != 1:

            # Create the wrong function call flag
            flags.append(Flag("688", VULNERABILITY, f"Writing operation of an array element is impossible."))

        # Check if the index has exhausted
        if len(index) != 0:

            # Check if index list is multi-level
            if self.__array_level != 1 or len(index) != 1:

                # Read this level index position
                write_object, read_flags = self.read(index[0])

                # Append the read flags
                flags.extend(read_flags)

                # Write on this level index position
                flags.extend(write_object.write(index[1:], value))

            # In case the index is single level
            else:

                # Check if the value is of the correct type
                if value.get_array_level() != 0 or value.get_dynamic_level() != self.__dynamic_level or value.get_type() != self.__type:

                    # Set value to undefined
                    value = UNDEFINED

                    # Create the invalid type flag
                    flags.append(Flag("704", VULNERABILITY, f"Value to associate to the memory reference is not of correct type."))

                # Check if the index is a valid value
                new_index, index_flags = treat_index(index[0], self.__size)

                # Incorportate the index flags
                flags.extend(index_flags)

                # Check if index is a writable index
                if new_index != UNDEFINED and value != UNDEFINED:

                    # Write the variable in the memory
                    self.__elements[new_index] = value.copy("tmp_in")

        # Return the possible flags
        return flags