# Definition of the available flag types
VULNERABILITY = "VULNERABILITY"
WARNING = "WARNING"

# Definition of the flag class
class Flag:
    '''
    A class that represents a vulnerability flag which contains
    information about the vulnerability's name, type, line number,
    file name, and a small description about it.
    '''

    def __init__(self, name: str, type: str, detail: str, line: int = None, file: str = None):
        '''
        Initialize a Flag instance.

        :param name: The name of the flag.
        :param type: The type of the flag.
        :param detail: A small description about the flag.
        :param line: The line number where the flag was raised (optional).
        :param file: The file name where the flag was raised (optional).
        '''

        # Validate the type of the flag
        if type not in {VULNERABILITY, WARNING}:

            # This exception is supposed to make the program crash
            raise ValueError("Type must be one of 'VULNERABILITY' or 'WARNING'.")

        # Initialize the flag attributes
        self.__name = name
        self.__type = type
        self.__detail = detail
        self.__line = line
        self.__file = file

    def get_name(self):
        '''
        Get the name of the flag.

        :return: The name of the flag.
        '''

        return self.__name
    
    def get_type(self):
        '''
        Get the type of the flag.

        :return: The type of the flag.
        '''

        return self.__type
    
    def get_detail(self):
        '''
        Get the detail of the flag.

        :return: The detail of the flag.
        '''

        return self.__detail
    
    def get_line(self):
        '''
        Get the line number where the flag was raised.

        :return: The line number where the flag was raised.
        '''

        return self.__line
    
    def get_file(self):
        '''
        Get the file name where the flag was raised.

        :return: The file name where the flag was raised.
        '''

        return self.__file
    
    def set_location(self, line: int, file: str):
        '''
        Set the location of the flag.

        :param line: The line number where the flag was raised.
        :param file: The file name where the flag was raised.
        '''

        # Check if the line number is valid
        if line < 0:
            raise ValueError("Line number must be a positive integer.")

        # Set the line number and file name
        self.__line = line
        self.__file = file

    def __str__(self):
        '''
        Get a string representation of the flag.

        :return: A string representation of the flag.
        '''

        return f"{self.__type} - {self.__name} at {self.__file}:{self.__line} - {self.__detail}"
    
    def __eq__(self, value):
        '''
        Check if two flags are equal based on their name, type, and location.

        :param value: The flag to compare with.
        :return: True if the flags are equal, False otherwise.
        '''

        return (self.__name == value.get_name() and
                self.__type == value.get_type() and
                self.__line == value.get_line() and
                self.__file == value.get_file())
    
    def __hash__(self):
        '''
        Get the hash of the flag based on its name, type, and location.

        :return: The hash of the flag.
        '''

        return hash((self.__name, self.__type, self.__line, self.__file))

# Definition of utility functions
def flag_raising(local_f: list[Flag], global_f: list[Flag], line: int, file: str):
    '''
    Raise the flags in the local list to the global list adding their location.

    :param local_f: The local list of flags.
    :param global_f: The global list of flags.
    :param line: The line number where the flags were raised.
    :param file: The file name where the flags were raised.
    '''

    # Iterate through the local flags
    for flag in local_f:

        # Set the location of the flag
        flag.set_location(line, file)

        # Append the flag to the global list
        global_f.append(flag)