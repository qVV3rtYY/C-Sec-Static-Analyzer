# Import the necessary modules
from .atomic import Atomic, UNDEFINED, NULL, INT, FLOAT, CHAR
from .flag import Flag, WARNING, VULNERABILITY
import math

# Define the limits for the integer types
INT_MIN = -2147483648
INT_MAX = 2147483647

class Variable(Atomic):
    '''
    A class to represent a variable in a state and its attributes.
    It is used to manage the state of variables, including their names,
    values, and types.
    '''

    def __init__(self, name: str, type: str, flags: list[Flag]):
        '''
        Initialize a Variable instance.
        
        :param name: Name of the variable.
        :param type: Type of the variable.
        :param flags: List of flags to place any flag related to the initialization of the variable.
        '''

        # Validate the type of the variable
        if type not in {INT, FLOAT, CHAR}:
            raise NotImplementedError("Only variable types of 'int', 'float' or 'char' are supported.")
        
        # Create the undefined warning flag
        flags.append(Flag('Undefined', WARNING, 'Variable value was set to undefined.'))
        
        # Initialize the variable attributes
        self.__name = name
        self.__type = type
        self.__value = UNDEFINED
        self.__max = UNDEFINED
        self.__min = UNDEFINED

    def __str__(self) -> str:
        '''
        Get the string representation of the variable.

        :return: The string representation of the variable.
        '''

        return f"Variable(name={self.__name}, type={self.__type}, value={self.__value}, max={self.__max}, min={self.__min})"

    def get_name(self) -> str:
        '''
        Get the name of the variable.

        :return: The name of the variable.
        '''

        return self.__name
    
    def get_type(self) -> str:
        '''
        Get the type of the variable.

        :return: The type of the variable.
        '''

        return self.__type
    
    def get_array_level(self) -> int:
        '''
        Get the array level of the variable.

        :return: The array level of the variable.
        '''

        return 0
    
    def get_dynamic_level(self) -> int:
        '''
        Get the dynamic level of the variable.

        :return: The dynamic level of the variable.
        '''

        return 0
    
    def get_value(self) -> object:
        '''
        Get the value of the variable.

        :return: The current value of the variable.
        '''

        return self.__value
    
    def get_max(self) -> object:
        '''
        Get the maximum value of the variable.

        :return: The current maximum value of the variable.
        '''

        return self.__max

    def get_min(self) -> object:
        '''
        Get the minimum value of the variable.

        :return: The current minimum value of the variable.
        '''

        return self.__min
    
    def __set_check(self, value: object) -> tuple[object, list[Flag]]:
        '''
        Check if the value is of the correct type and within bounds.

        :param value: The value to check.
        :return: A list of flags indicating any issues.
        '''

        # Create the flags list
        flags = []

        # Check if the value is either a character or a number
        if value == UNDEFINED or not is_var_value(value):

            # Set the value as UNDEFINED
            value = UNDEFINED

            # Create the invalid type flag
            flags.append(Flag("704", VULNERABILITY, f"Assigned variable value is not of a valid type."))
        
        # Convert the value to the correct type
        if is_var_value(value):
            value = convert_value(value, self.__type)
        
        # Check if the value is inside the bounds
        if self.__type == INT and (value == UNDEFINED or value < INT_MIN or value > INT_MAX):

            # Set the value as UNDEFINED
            value = UNDEFINED

            # Create the overflow flag
            flags.append(Flag("190", VULNERABILITY, f"Assigned variable value overflows or wraps around."))
        
        # Return new value and empty flags, in case it is valid
        return value, flags
    
    def set_value(self, value: object) -> list[Flag]:
        '''
        Set the value of the variable.

        :param value: The new value to assign.
        :return: A list of flags indicating any issues.
        '''

        # Create the flags list
        flags = []

        # Check if the value was set to UNDEFINED
        if value == UNDEFINED:

            # Create the undefined warning flag
            flags.append(Flag("Undefined", WARNING, f"Variable value was set to undefined."))

        # Check for flags and set the value
        value, vul_flags = self.__set_check(value)

        # Append the vulnerability flags
        flags.extend(vul_flags)

        # Check if the value was set to a defined value from being undefined
        if value != UNDEFINED and self.__value == UNDEFINED:

            # Create the undefined warning flag
            flags.append(Flag("Defined", WARNING, f"Variable value is no longer set to undefined."))

        # Set the value of the variable
        self.__value = value
        self.__max = value
        self.__min = value

        # Return the possible flags
        return flags

    def set_max(self, max: object) -> list[Flag]:
        '''
        Set the maximum value of the variable.

        :param max_value: The new maximum value to assign.
        :return: A list of flags indicating any issues.
        '''

        # Create the flags list
        flags = []

        # Maximum value should be set only if the variable is UNDEFINED
        if self.__value == UNDEFINED:

            # Check if the value was set to UNDEFINED
            if max == UNDEFINED:

                # Create the undefined warning flag
                flags.append(Flag("Undefined", WARNING, f"Variable maximum value was set to undefined."))

            # Check for flags and set the value
            max_value, vul_flags = self.__set_check(max)

            # Append the vulnerability flags
            flags.extend(vul_flags)

            # Check if the value was set to a defined value from being undefined
            if max_value != UNDEFINED and self.__max == UNDEFINED:

                # Create the undefined warning flag
                flags.append(Flag("Defined", WARNING, f"Variable maximum value is no longer set to undefined."))

            # Set the maximum value of the variable
            self.__max = max_value

        # Return any possible flags
        return flags

    def set_min(self, min: object) -> list[Flag]:
        '''
        Set the minimum value of the variable.

        :param min_value: The new minimum value to assign.
        '''

        # Create the flags list
        flags = []

        # Minimum value should be set only if the variable is UNDEFINED
        if self.__value == UNDEFINED:

            # Check if the value was set to UNDEFINED
            if min == UNDEFINED:

                # Create the undefined warning flag
                flags.append(Flag("Undefined", WARNING, f"Variable minimum value was set to undefined."))

            # Check for flags and set the value
            min_value, vul_flags = self.__set_check(min)

            # Append the vulnerability flags
            flags.extend(vul_flags)

            # Check if the value was set to a defined value from being undefined
            if min_value != UNDEFINED and self.__min == UNDEFINED:

                # Create the undefined warning flag
                flags.append(Flag("Defined", WARNING, f"Variable minimum value is no longer set to undefined."))

            # Set the minimum value of the variable
            self.__min = min_value

        # Return any possible flags
        return flags
    
    def read(self, index: 'Atomic') -> tuple['Atomic', list[Flag]]:
        '''
        Method to read a value from a memory address of an object.
        If the object is a variable, it returns an error.

        :return: A tuple containing the read object and a list of flags indicating any issues.
        '''

        return Variable('tmp_out', self.__type, []), [Flag("704", VULNERABILITY, "Trying to convert a single variable object into an array object.")]
    
    def copy(self, name: str) -> 'Variable':
        '''
        Copy the variable's properties to another variable.

        :param name: The name of the new variable.
        :return: The new variable.
        '''

        # Create the new variable with the correct attributes
        new = Variable(name, self.__type, [])
        new.__value = self.__value
        new.__max = self.__max
        new.__min = self.__min

        # Return the new variable
        return new
    
# Definition of variable utility functions
def is_var_value(value: object) -> bool:
    '''
    Check if the value is a possible variable value.

    :param value: The value to check.
    :return: True if the value is a number, False otherwise.
    '''

    # Check if the value is a char
    if isinstance(value, str) and len(value) == 1:
        return True
    
    # Check if the value is a number
    if isinstance(value, (int, float)):
        return True
    
    # Check if the value is a string number
    try:
        num = float(value)
        return math.isfinite(num)
    except ValueError:
        return False
    
def convert_value(value: object, var_type: str) -> object:
    '''
    Convert the value to the correct type.

    :param value: The value to convert.
    :param var_type: The expected type of the variable.
    :return: The converted value.
    '''

    # In case the variable is an integer or a character
    if var_type == INT or var_type == CHAR:

        # Check if the value is a string character
        if isinstance(value, str) and len(value) == 1:
            return ord(value)
        
        # In case the value is not a character, convert it to an integer
        return int(value)

    # In case the variable is a float

    # Check if the value is a string character
    if isinstance(value, str) and len(value) == 1:
        return float(ord(value))
    
    # In case the value is not a character, convert it to an integer
    return float(value)