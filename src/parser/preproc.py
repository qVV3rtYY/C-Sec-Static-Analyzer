import re
import subprocess
import os

def remove_comments(text: str) -> str:
    # Remove single-line comments
    text = re.sub(r'//.*', '', text)
    # Remove multi-line comments
    text = re.sub(r'/\*.*?\*/', '', text, flags=re.DOTALL)
    return text

def remove_preprocessor_directives(text: str) -> str:
    # Remove preprocessor directives
    text = re.sub(r'^\s*#include.*', '', text, flags=re.MULTILINE)
    return text


def unroll_for_loop(c_code):
    # Regex pattern for simple for-loops
    pattern = re.compile(
        r'for\s*\(\s*int\s+(\w+)\s*=\s*(-?\d+)\s*;\s*\1\s*([<>])\s*(-?\d+)\s*;\s*\1\s*(\+\+|--)\s*\)\s*({.*?}|[^;{]+;)',
        re.DOTALL
    )

    def expand_loop(match):
        var, start, op, end, inc, body = match.groups()
        start = int(start)
        end = int(end)

        if op == '<' and inc == '++':
            loop_range = range(start, end)
        elif op == '>' and inc == '--':
            loop_range = range(start, end, -1)
        else:
            return match.group(0)  # Unsupported pattern, return as is

        # Clean up body
        body = body.strip()
        if body.startswith('{') and body.endswith('}'):
            body = body[1:-1].strip()

        # Unroll the loop
        unrolled = ""
        for i in loop_range:
            # Replace loop variable with current value
            unrolled += f"{{\n"
            unrolled += re.sub(rf'\b{var}\b', str(i), body)
            unrolled += f"\n}}\n"

        return unrolled

    # Apply the unrolling transformation
    return pattern.sub(expand_loop, c_code)

def preprocess_txt(text: str) -> str:
    """
    Preproccess the c file doing the following:
    1. Remove preprocessor directives
    2. Run gcc -E to Expand macros and remove comments
    3. Basic loop unrolling TODO

    :param text: The C code as a string.
    :return: The preprocessed C code as a string.
    """

    text = remove_preprocessor_directives(text)
    result = subprocess.run(["gcc", "-E", "-P", "-"], input=text, capture_output=True, text=True)
    text = result.stdout
    return text

def preprocess_file(filename: str) -> str:
    """
    Preproccess the c file doing the following:
    1. Remove preprocessor directives
    2. Run gcc -E to Expand macros and remove comments
    3. Basic loop unrolling TODO

    :param filename: The path to the C file.
    :return: The path to the preprocessed file.
    """

    # Get the file name without extension
    if not filename.endswith('.c'):
        raise ValueError("The file must have a .c extension")
    #purename = filename[:-2]  # Remove the .c extension
    #os.system(f"echo "" > {purename}.i")

    # Remove includes
    with open(filename, 'r+') as f:
            data = f.read()
            data = remove_preprocessor_directives(data)
            data = unroll_for_loop(data)
            f.seek(0)
            f.write(data)
            f.truncate()

    # Remove comments and expand macros
    os.system(f"gcc -E -P {filename} -o {filename[:-2]}.i")
    os.system(f"rm {filename}")
    os.system(f"mv {filename[:-2]}.i {filename}")
    return filename