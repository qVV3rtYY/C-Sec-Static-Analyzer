# Import the necessary modules
from .flag import Flag, WARNING, VULNERABILITY

# Define the UNDEFINED constant
UNDEFINED = "UNDEFINED"
NULL = "NULL"

# Define the types constants
INT = "INT"
FLOAT = "FLOAT"
CHAR = "CHAR"

class Atomic:
    '''
    A class that defines the atomic operations that
    can be performed in state objects.
    '''

    def get_name(self) -> str:
        '''
        Method to get the name of an object.
        This method needs to be implemented in all state objects.

        :return: The name of the object.
        '''

        raise NotImplementedError('This method needs to be implemented in all state objects.')
    
    def get_type(self) -> str:
        '''
        Method to get the type of an object.
        This method needs to be implemented in all state objects.

        :return: The type of the object.
        '''

        raise NotImplementedError('This method needs to be implemented in all state objects.')
    
    def get_array_level(self) -> int:
        '''
        Method to get the array level of an object.
        This method needs to be implemented in all state objects.

        :return: The array level of the object.
        '''

        raise NotImplementedError('This method needs to be implemented in all state objects.')
    
    def get_dynamic_level(self) -> int:
        '''
        Method to get the dynamic level of an object.
        This method needs to be implemented in all state objects.

        :return: The dynamic level of the object.
        '''

        raise NotImplementedError('This method needs to be implemented in all state objects.')
    
    def get_value(self) -> object:
        '''
        Method to get the value of an object.
        This method needs to be implemented in variables and pointers.

        :return: The value of the object.
        '''

        return UNDEFINED
    
    def get_max(self) -> object:
        '''
        Method to get the maximum value of an object.
        This method needs to be implemented in variables.

        :return: The maximum value of the object.
        '''

        return UNDEFINED

    def get_min(self) -> object:
        '''
        Method to get the minimum value of an object.
        This method needs to be implemented in variables.

        :return: The minimum value of the object.
        '''

        return UNDEFINED
    
    def set_value(self, value: object) -> list[Flag]:
        '''
        Method to set the value of an object.
        This method needs to be implemented in variables and pointers.

        :return: A list of flags indicating any issues.
        '''

        return [Flag("688", VULNERABILITY, "Trying to assign a value to a not assignable variable object.")]

    def set_max(self, max: object) -> list[Flag]:
        '''
        Method to set the maximum value of an object.
        This method needs to be implemented in variables.

        :return: A list of flags indicating any issues.
        '''

        return [Flag("688", VULNERABILITY, "Trying to assign a maximum value to a not maximum appliable variable object.")]

    def set_min(self, min: object) -> list[Flag]:
        '''
        Method to set the minimum value of an object.
        This method needs to be implemented in variables.

        :return: A list of flags indicating any issues.
        '''
        
        return [Flag("688", VULNERABILITY, "Trying to assign a minimum value to a not minimum appliable variable object.")]

    def read(self, index: 'Atomic') -> tuple['Atomic', list[Flag]]:
        '''
        Method to read a value from a memory address of an object.
        This method needs to be implemented in all state objects.

        :return: A tuple containing the read object and a list of flags indicating any issues.
        '''

        raise NotImplementedError('This method needs to be implemented in all state objects.')

    def write(self, index: list['Atomic'], value: 'Atomic') -> list[Flag]:
        '''
        Method to write a value to a memory address of an object.
        This method needs to be implemented in pointers and arrays.

        :return: A list of flags indicating any issues.
        '''

        return [Flag("704", VULNERABILITY, "Trying to convert a single variable object into an array object.")]

    def allocate(self, size: 'Atomic') -> list[Flag]:
        '''
        Method to allocate dynamic memory.
        This method needs to be implemented in pointers.

        :return: A list of flags indicating any issues.
        '''

        return [Flag("704", VULNERABILITY, "Trying to convert a pointer object into an uncompatible object.")]

    def reallocate(self, size: 'Atomic') -> list[Flag]:
        '''
        Method to re-allocate dynamic memory.
        This method needs to be implemented in pointers.

        :return: A list of flags indicating any issues.
        '''

        return [Flag("704", VULNERABILITY, "Trying to convert a pointer object into an uncompatible object.")]

    def free(self) -> list[Flag]:
        '''
        Method to free dynamic memory.
        This method needs to be implemented in pointers.

        :return: A list of flags indicating any issues.
        '''

        return [Flag("590", VULNERABILITY, "Trying to free non-dynamic memory.")]