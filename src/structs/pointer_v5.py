# Import necessary modules
from .atomic import Atomic, UNDEFINED, NULL, INT, FLOAT, CHAR
from .variable_v5 import Variable
from .flag import Flag, WARNING, VULNERABILITY
from .utils import treat_index, treat_size

VAR0 = Variable("@var", INT, [])
VAR0.set_value(0)

def VARN(i : int) -> Variable:
    v = Variable(f"@var{i}", INT, [])
    v.set_value(i)
    return v

class Pointer(Atomic):
    '''
    A class representing a pointer.
    It is used to manage the state of pointers, including their names,
    values, and types.
    '''

    # Define the dynamic memory
    __memory = dict()
    __current = 0

    # Define the invalid size exception
    class InvalidSizeException(Exception):
        '''
        Exception raised when the size given to a pointer is invalid.
        '''
        def __init__(self, message: str):
            super().__init__(message)

    # Define the memory slot class
    class MemorySlot:
        '''
        A class representing a memory slot.
        It is used to manage the state of memory slots, including their sizes
        and values.
        '''

        def __init__(self, type: str, level: int, size: Atomic, flags: list[Flag]):
            '''
            Initialize a MemorySlot instance.

            :param size: Size of the memory slot.
            '''

            # Check if the size is a valid size
            new_size, size_flags = treat_size(size)

            # Incorportate the size flags
            flags.extend(size_flags)

            # Check if the size is valid
            if new_size == UNDEFINED:

                # Throw the invalid size exception
                raise Pointer.InvalidSizeException(f"invalid size")
            
            # Check if the slot stores pointers
            if level != 1:

                # Size of a pointer
                new_size //= 8

            # Calculate the real size based on the type
            else:

                # Size of integer
                if type == INT:
                    new_size //= 4

                # Size of float
                if type == FLOAT:
                    new_size //= 4

            # Set the properties of the memory slot
            self.__type = type
            self.__level = level
            self.__size = new_size
            self.__values = dict()

        def get_size(self) -> int:
            '''
            Get the size of the memory slot.

            :return: The size of the memory slot.
            '''

            return self.__size
        
        def realloc(self, old: 'Pointer.MemorySlot') -> None:
            '''
            Get the information from the old memory slot.

            :param old: The old slot.
            '''

            # Set the values of the new slot
            self.__values = old.__values
        
        def free(self) -> None:
            '''
            Free the memory slot.
            '''

            # Set the size of the memory slot to 0
            self.__size = 0
            self.__values = dict()
        
        def write_value(self, index: Atomic, value: Atomic) -> list[Flag]:
            '''
            Write a value to the memory slot.

            :param index: The index of the memory slot.
            :param value: The value to write.
            :return: A list of flags indicating any issues.
            '''

            # Create the flags list
            flags = []

            # Check if the value is of the correct type
            if value.get_array_level() != 0 or value.get_dynamic_level() != self.__level - 1 or value.get_type() != self.__type:

                # Set value to undefined
                value = UNDEFINED

                # Create the invalid type flag
                flags.append(Flag("704", VULNERABILITY, f"Value to associate to the memory reference is not of correct type."))

            # Check if the index is a valid value
            new_index, index_flags = treat_index(index, self.__size)

            # Incorportate the index flags
            flags.extend(index_flags)

            # Check if index is a writable index
            if new_index != UNDEFINED and value != UNDEFINED:

                # Write the variable in the memory
                self.__values[new_index] = value.copy("tmp_in")

            # Return the possible flags
            return flags

        def read_value(self, index: Atomic) -> tuple[Atomic, list[Flag]]:
            '''
            Read a value from the memory slot.

            :param index: The index of the memory slot.
            :return: A list of flags indicating any issues.
            '''
            
            # Check if the index is a valid value
            new_index, flags = treat_index(index, self.__size)

            # Create final output in case it doesn't exist
            if self.__level != 1:

                # Create the pointer
                final = Pointer('tmp_out', self.__type, self.__level)

                # Set it to undefined in case the index is not valid
                if new_index == UNDEFINED:
                    final.set_value(UNDEFINED)

            else:

                # Create the variable
                final = Variable('tmp_out', self.__type, [])

            # Create an undefined warning flag
            if new_index != UNDEFINED and new_index not in self.__values:
                flags.append(Flag("Undefined", WARNING, f"Reading from an index which hasn't had its value defined in the memory slot."))

            # Check if index is a readable index
            if new_index != UNDEFINED and new_index in self.__values:

                # Read the variable in the memory
                final = self.__values[new_index].copy("tmp_out")

            # Return the possible flags
            return final, flags

    def __init__(self, name: str, type: str, dynamic_level: int):
        '''
        Initialize a Pointer instance.

        :param name: Name of the pointer.
        :param type: Type of the pointer.
        :param level: Level of the pointer.
        '''

        # Validate the type of the variable
        if type not in {INT, FLOAT, CHAR}:
            raise NotImplementedError("Only variable types of 'int', 'float' or 'char' are supported.")
        
        # Validate the level of the pointer
        if dynamic_level < 1:
            raise ValueError("The dynamic level of a pointer must be at least 1.")
        
        self.__name = name
        self.__type = type
        self.__dynamic_level = dynamic_level
        self.__value = NULL

    def __str__(self) -> str:
        '''
        Get the string representation of the pointer.

        :return: The string representation of the pointer.
        '''

        # Define the color codes for terminal output
        redcolor = "\033[91m"
        endcolor = "\033[0m"

        show = f"Pointer(name={self.__name}, type={self.__type}, dynamic_level={self.__dynamic_level}, value={self.__value}), Content"
        show += f" {redcolor}( " + endcolor
        show += f"{self.read(VAR0)[0].get_value()}"
        show += f"{redcolor} )" + endcolor
        return show
    
    def get_name(self) -> str:
        '''
        Get the name of the pointer.

        :return: The name of the pointer.
        '''

        return self.__name
    
    def get_type(self) -> str:
        '''
        Get the type of the pointer.

        :return: The type of the pointer.
        '''

        return self.__type
    
    def get_array_level(self) -> int:
        '''
        Get the array level of the pointer.

        :return: The array level of the pointer.
        '''

        return 0
    
    def get_dynamic_level(self) -> int:
        '''
        Get the dynamic level of the pointer.

        :return: The dynamic level of the pointer.
        '''

        return self.__dynamic_level
    
    def get_value(self) -> object:
        '''
        Get the address value of the pointer.

        :return: The address of the pointer.
        '''

        return self.__value
    
    def set_value(self, value: object) -> list[Flag]:
        '''
        Set the address value of the pointer manually.
        
        :param value: The new address to assign.
        :return: A list of flags indicating any issues.
        '''

        # Create the flags list
        flags = []

        # Check if the address is being used
        if self.__value == UNDEFINED or (self.__value != NULL and Pointer.__memory[self.__value].get_size() != 0):

            # Create the memory leak flag
            flags.append(Flag("401", VULNERABILITY, f"Pointer reference is replaced and lost before it is released."))

        # Set the final address in case of failure
        final = UNDEFINED

        # Check if value is another pointer
        if isinstance(value, Atomic) and value.get_dynamic_level() == self.get_dynamic_level() and value.get_array_level() == 0:

            # Associate the other pointer's address
            final = value.get_value()

        # Check if value is a NULL
        if value == NULL:

            # Associate the null value
            final = value

        # Check if the address is being set to undefined
        if final == UNDEFINED:

            # Create the invalid cast flag
            flags.append(Flag("704", VULNERABILITY, f"Assigned value is incompatible for this pointer reference."))

        # Set the address value
        self.__value = final

        # Return any possible flags
        return flags

    def read(self, index: Atomic) -> tuple[Atomic, list[Flag]]:
        '''
        Read a value from the memory that the pointer references.

        :param index: The index of the memory slot.
        :return: A list of flags indicating any issues.
        '''

        # Create the flags list
        flags = []

        # Check if the address is NULL or UNDEFINED
        if (self.__value == NULL or self.__value == UNDEFINED):

            # Create the null pointer dereference flag
            flags.append(Flag("476", VULNERABILITY, f"Pointer reference is NULL and cannot be accessed."))

        # Check if the address references a freed address
        if (self.__value == UNDEFINED) or (self.__value != NULL and Pointer.__memory[self.__value].get_size() == 0):

            # Create the use after free flag
            flags.append(Flag("416", VULNERABILITY, f"Pointer reference has been freed."))

        # Create final output in case it doesn't exist
        if self.__dynamic_level != 1:

            # Create the pointer
            final_value = Pointer('tmp_out', self.__type, self.__dynamic_level)

            # Set it to undefined
            final_value.set_value(UNDEFINED)

        else:

            # Create the variable
            final_value = Variable('tmp_out', self.__type, [])

        # Read the value if address is acessible
        if (isinstance(self.__value, int) and Pointer.__memory[self.__value].get_size() != 0):

            # Read the value and get the possible flags
            final_value, read_flags = Pointer.__memory[self.__value].read_value(index)

            # Extend the possible flags
            flags.extend(read_flags)

        # Return the possible flags
        return final_value, flags

    def write(self, index: list[Atomic], value: Atomic) -> list[Flag]:
        '''
        Write a value to the memory the pointer references.

        :param index: The index of the memory slot.
        :param value: The value to write.
        :return: A list of flags indicating any issues.
        '''

        # Validate the write index of the pointer
        if len(index) < 1:
            raise ValueError("The index level of a pointer write must be at least 1.")

        # Create the flags list
        flags = []

        # Check if the address is NULL or UNDEFINED
        if (self.__value == NULL or self.__value == UNDEFINED):

            # Create the null pointer dereference flag
            flags.append(Flag("476", VULNERABILITY, f"Pointer reference is NULL and cannot be accessed."))

        # Check if the address references a freed address
        if (self.__value == UNDEFINED) or (self.__value != NULL and Pointer.__memory[self.__value].get_size() == 0):

            # Create the use after free flag
            flags.append(Flag("416", VULNERABILITY, f"Pointer reference has been freed."))

        # Write the value if address is acessible
        if (isinstance(self.__value, int) and Pointer.__memory[self.__value].get_size() != 0):

            # Check if index list is multi-level
            if len(index) != 1:

                # Read this level index position
                write_object, read_flags = self.read(index[0])

                # Append the read flags
                flags.extend(read_flags)

                # Write on this level index position
                flags.extend(write_object.write(index[1:], value))

            # In case the index is single level
            else:

                # Write the value and get the possible flags
                flags.extend(Pointer.__memory[self.__value].write_value(index[0], value))

        # Return the possible flags
        return flags

    def allocate(self, size: Atomic) -> list[Flag]:
        '''
        Allocate memory for the pointer.
        
        :param size: The size of memory to allocate.
        :return: A list of flags indicating any issues.
        '''

        # Create the flags list
        flags = []

        # Check if the pointer is already allocated
        if self.__value == UNDEFINED or (self.__value != NULL and Pointer.__memory[self.__value].get_size() != 0):

            # Create the memory leak flag
            flags.append(Flag("401", VULNERABILITY, f"Pointer reference is used for another allocated memory slot before it was released."))

        # Try to allocate the memory
        try:

            # Allocate the memory for the pointer
            slot = Pointer.MemorySlot(self.__type, self.__dynamic_level, size, flags)

            # Place the memory slot in the memory dictionary
            Pointer.__memory[Pointer.__current] = slot

            # Set the address of the pointer
            self.__value = Pointer.__current

            # Increment the current memory slot
            Pointer.__current += 1

        # If allocation fails
        except Pointer.InvalidSizeException:

            # Set the address to UNDEFINED
            self.__value = UNDEFINED

        # Return the possible flags
        return flags

    def reallocate(self, size: Atomic) -> list[Flag]:
        '''
        Reallocate memory for the pointer.
        
        :param size: The size of memory to reallocate.
        :return: A list of flags indicating any issues.
        '''

        # Create the flags list
        flags = []

        # Check if the pointer is NULL or UNDEFINED
        if self.__value == UNDEFINED or self.__value == NULL:

            # Create the null pointer dereference flag
            flags.append(Flag("476", VULNERABILITY, f"Pointer reference is NULL and cannot be reallocated."))

        # Check if the pointer is freed
        if self.__value == UNDEFINED or (self.__value != NULL and Pointer.__memory[self.__value].get_size() == 0):

            # Create the use after free flag
            flags.append(Flag("416", VULNERABILITY, f"Pointer reference has been freed."))

        # Reallocate the memory slot in case it is referenced
        if isinstance(self.__value, int):

            # Store the old pointer
            old = self.__value

            # Try to allocate the memory
            try:

                # Allocate the memory for the pointer
                slot = Pointer.MemorySlot(self.__type, self.__dynamic_level, size, flags)

                # Place the memory slot in the memory dictionary
                Pointer.__memory[Pointer.__current] = slot

                # Set the address of the pointer
                self.__value = Pointer.__current

                # Increment the current memory slot
                Pointer.__current += 1

            # If allocation fails
            except Pointer.InvalidSizeException:

                # Set the address to UNDEFINED
                self.__value = UNDEFINED

            # If the allocation was sucessful, copy the information in the old pointer
            if self.__value != UNDEFINED:
                Pointer.__memory[self.__value].realloc(Pointer.__memory[old])

            # Free the old memory slot
            Pointer.__memory[old].free()

        # Return the possible flags
        return flags

    def free(self) -> list[Flag]:
        '''
        Free the memory allocated by the pointer.

        :return: A list of flags indicating any issues.
        '''

        # Create the flags list
        flags = []

        # Check if the pointer is NULL or UNDEFINED
        if self.__value == UNDEFINED or self.__value == NULL:

            # Create the null pointer dereference flag
            flags.append(Flag("476", VULNERABILITY, f"Pointer reference is NULL and cannot be freed."))

        # Check if the pointer is already freed
        if self.__value == UNDEFINED or (self.__value != NULL and Pointer.__memory[self.__value].get_size() == 0):

            # Create the double free flag
            flags.append(Flag("415", VULNERABILITY, f"Pointer reference has already been freed before."))

        # Free the memory slot in case it is referenced
        if isinstance(self.__value, int):

            # Free the memory slot
            Pointer.__memory[self.__value].free()

        # Return the possible flags
        return flags
    
    def copy(self, name: str) -> 'Pointer':
        '''
        Copy the pointer's properties to another pointer.

        :param name: The name of the new pointer.
        :return: The new pointer.
        '''

        # Create the new pointer with the correct attributes
        new = Pointer(name, self.__type, self.__dynamic_level)
        new.__value = self.__value

        # Return the new pointer
        return new