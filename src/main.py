#!.env/bin/python3
import os
import sys

from pycparser import parse_file
from parser.visitor import Visitor
from parser.preproc import preprocess_file
from report.report import generate_pdf

redcolor = "\033[31m"
bluecolor = "\033[34m"
nocolor = "\033[0m"
tmp = "/tmp/cparser/"

def main(argv):
    # Argument check
    if len(argv) < 2:
        print("Usage: .env/bin/python3 main.py [-v] [-x] filenames")
        return
    
    verbose = False
    if "-v" in argv: verbose = True; argv.remove("-v")
    report = True
    if "-x" in argv: report = False; argv.remove("-x")
    if "-h" in argv or "--help" in argv:
        print("Usage: .env/bin/python3 main.py [-v] [-x] filenames")
        print("Options:")
        print("  -v             Enable verbose output")
        print("  -x,            Exclude report generation")
        print("  -h, --help,    Show this help message")
        return

    files = argv[1:]
    flags = []

    if verbose and os.system("which jp2a > /dev/null 2>&1") != 0 or os.system("which lolcat > /dev/null 2>&1") != 0:
        print(bluecolor, "C-Sec", nocolor)
        print("Note: Please install jp2a and lolcat to see the banner in color.")
        print()

    os.system("jp2a --chars=' CSEcse' src/report/images/banner.png | lolcat -t -F 0.02 -S 175") if verbose else None
    print("C-Sec -- C Code Analysis Tool -- Gabriel Pereira, Guilherme Oliveira, Gustavo Lima") if verbose else None
    print() if verbose else None

    print("Starting CParser...") if verbose else None
    
    for filename in files:
        print(f"Processing file: {filename}...") if verbose else None

        # Open temp file
        basename = os.path.basename(filename)
        os.system(f"mkdir -p /tmp/cparser")
        os.system(f"cp {filename} {tmp + basename}")

        # Preprocess the file
        filename = preprocess_file(tmp + basename)

        # Create ast
        ast = parse_file(filename, use_cpp=True)

        # Create a visitor instance
        visitor = Visitor()
        visitor.file = os.path.basename(filename)
        
        # Traverse the AST
        visitor.traverse(ast)

        # Collect flags from the visitor
        for flag in visitor.flags:
            flags.append(flag)
        for subvisitor in visitor.subvisitors:
            for flag in subvisitor.flags:
                flags.append(flag)
        
    # Remove the warnings
    flags = [flag for flag in flags if flag.get_type() != "WARNING"]
    
    # Uniq the flags
    unique_flags = set(flags)
    flags = list(unique_flags)
    flags.sort(key=lambda x: (x.get_file(), x.get_line(), x.get_name()))

    print(f"Found {len(flags)} vulnerabilities.") if verbose else None
    if verbose:
        print("Vulnerabilities found:")
        for flag in flags:
            print(redcolor, ">>", nocolor, flag)
            f = flag.get_file()
            l = flag.get_line()
            with open("/tmp/cparser/" + f, 'r') as file:
                lines = file.readlines()
                print(f"    {lines[l-1].strip()}")

    # Generate report
    print("Generating report...") if verbose and report else None
    try:
        generate_pdf(flags) if report else None
        print("Report generated successfully!")
    except Exception as e:
        print("Error generating report:", e)

    # Clean up temporary files
    os.system(f"rm -rf /tmp/cparser")
    
if __name__ == "__main__":
    main(sys.argv)


