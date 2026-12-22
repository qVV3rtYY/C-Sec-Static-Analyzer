# Vulnerability Tracker For C (VTF-C)

## Introduction

Vulnerability Tracker For C (**VTF-C**) is a small open-source tool implemented in Python that acts as a *static analyzer* by tracking and logging common known weaknesses in `C` code. It will aim at detecting only a small set of known weaknesses, not being intended, as so, to be a comprehensive or foolproof solution, having its focus in serving as a useful platform for exploration, learning, and experimentation in the realm of static code analysis.

## Objective

Having a more educational goal orientation, the objective of the tool is to provide efficiency and accuracy in detecting the small scope of weaknesses that it will consider, favoring an exaustive flagging in order to prioritize false positives over false negatives (known as *sound* in the realm of static analyzers).

Specifically, it targets ten critical issues, all particularly relevant to C programming, presented in the [Common Weakness Enumaration](https://cwe.mitre.org/) website, four of which are present in the [2024 CWE Top 25 Most Dangerous Software Weaknesses](https://cwe.mitre.org/top25/archive/2024/2024_cwe_top25.html):

- [CWE-119:](https://cwe.mitre.org/data/definitions/119.html) Improper Restriction of Operations within the Bounds of a Memory Buffer
- [CWE-190:](https://cwe.mitre.org/data/definitions/190.html) Integer Overflow or Wraparound
- [CWE-476:](https://cwe.mitre.org/data/definitions/476.html) NULL Pointer Dereference
- [CWE-416:](https://cwe.mitre.org/data/definitions/416.html) Use After Free
- [CWE-401:](https://cwe.mitre.org/data/definitions/401.html) Missing Release of Memory after Effective Lifetime
- [CWE-415:](https://cwe.mitre.org/data/definitions/415.html) Double Free
- [CWE-704:](https://cwe.mitre.org/data/definitions/704.html) Incorrect Type Conversion or Cast
- [CWE-131:](https://cwe.mitre.org/data/definitions/131.html) Incorrect Calculation of Buffer Size
- [CWE-688:](https://cwe.mitre.org/data/definitions/688.html) Function Call With Incorrect Variable or Reference as Argument
- [CWE-590:](https://cwe.mitre.org/data/definitions/590.html) Free of Memory Not on the Heap

## Requirements

In order to achieve the goals defined in the desired scope, the tool must have implemented a basic interpretation of a set of limited operations and variable types, placing its focus on the robust detection of this limited realm.

### Functional Requirements

As so, the tool will guarantee the following functional scope:

- The tool must be able to recognize the **integer**, **float** and **char** variable types.

- **Dynamic memory allocation** must be supported for the required variable types.

- All of the designated **CWE**'s must be detected by the tool in any possible occasion of them.

- All of `C`'s arithmetic operations *regarding the variable types* must be interpretable by the tool.

- All of `C`'s basic logical operations *regarding the variable types and their dynamic equivalents* must be interpretable by the tool.

- Writing and reading operations from the **stdin** must be interpretable by the tool.

- The memory allocation operations (**malloc**, **realloc** and **free**) must be recognizable by the interpreter.

- It must be considered that memory allocation never fails for operating system's reasons.

- It must be considered that pointer initialization (without **malloc**) is always **NULL**.

- It must be considered that memory reallocation *always* takes a new address.

- The interpreter must be able to recognize declarations and variable reads.

- The interpreter must be able to recognize **array** and **pointers** index assignments and reads.

- The interpreter must be able to recognize **arrays** of **pointers** or the mentioned variable types.

- If statements must be interpretable by the tool.

### Non-functional Requirements

To guarantee the quality and robustness of the results the tool provides, it will ensure the following quality requisites:

- The tool's weakness detection must be *sound*, not allowing for false negatives.

- The tool's output must be a detailed **pdf** file documenting all the weaknesses that were found and where they were found in the code.

- The tool's input must be a simple submit of the code file that needs to be analyzed.

- The codebase of the tool should be structured in a way that allows for future expansion of its functionality.

- The codebase should be structured in a way that allows for an easy maintability and tracking of errors.

## Design & Architecture

In order to achieve the desired requirements and goals, the tool was thought and designed in *three different modules* that will communicate with each other in order to achieve the final objective.

```mermaid
stateDiagram-v2
  SourceCode --> VTFC
  VTFC --> VulnerabilityReport

  state VTFC {
    [*] --> TraversalModule
    TraversalModule --> ReportModule
    ReportModule --> [*]
  }

  state TraversalModule {
    PrePocessor --> Interpreter
    Interpreter --> DetectionModule
    DetectionModule --> Interpreter
  }

  state DetectionModule {
    AtomicOperations
    RegularOperations
  }

  state ReportModule {
    Generator
  }
```

Each module has their own individual goal and functionality, achieving an easy maintanability and possible future expasion, since it is easily identifiable where each operation takes place.

The tool works by inputing some **source code**, written in c, desired for analysis. This code is first submitted to the *traversal module*, which converts it into an *Abstract Syntax Tree* that is used for the respective traversal of the code. The *detection module* then defines all the possible operations that the tool covers (**add**, **sub**, **set**, etc...) and the detection of the respective **weaknesses** that these operation might cause. Working together with the detection module, the *interpreter* of the traversal module reads through the nodes of the syntax tree and applies the respective operations, detecting the possible weaknesses. Lastly, after all the weaknesses have been detected and flagged, they are sent to the *report module*, that reads through the list of weakness flags and generates a **vulnerability report** based on it.

Every single module will be explained in a down to top approach, defining first what is expected to be the **output** and what the report module expects as **input**, and it will build up until reaching the source code input.

### Report Module

Starting from the last step of the tool, this module defines the structure in what the weakness flags will have to be submitted in order for the report to be generated.

As so, a *weakness flag* is defined in the following way:

- `Flag`:
  - `name`: The name of the weakness.
  - `type`: The type of flag (warning or vulnerability).
  - `detail`: A brief explanation of the cause of the vulnerability.
  - `line`: The line where it was detected.
  - `file`: The file where it was detected.

> Note: Even though the tool analyses single file only, it is already prepared for a future expansion with multiple files.

These flags can either point out a weakness in the code or a warning that might cause a vulnerability later on.

This module is then expecting to receive a list containing flags structured like this and, using a **html template** for the report style and a **REST API** to get more information about the found weaknesses, it will generate a **pdf report** that is human-readable and easy to understand, assisting on the fixing of the identified weaknesses.

```mermaid
stateDiagram-v2
  [*] --> REST
  REST --> HTML
  HTML --> PDF
  PDF --> [*]
```

### Detection Module

Working more as an **api module** than part of the flow of the tool, this module is the most crucial for the operation, as it will be the one which detects the weaknesses.

The way it works is very simple, it defines the elementary opertions of the `C` language and updates the **state of the program** accordingly, identifying any sort of weakness that might be caused by the execution of these operations on the **state**.

The operations are subdivided in two categories:

- **Atomic operations**: Those which directly affect the program the program state like setting a variable, assigning a value to a memory index, reading from a memory index, etc...

- **Regular operations**: Those which change or create values but, without the complement of the atomic operations, don't mess with the state. Some examples are addition, subtraction, logical or, etc...

#### Atomic Operations

Being the operations that change the state, besides defining them, it is necessary to define some sort of state to be modified by these operations.

As so, besides the operations, this module also defines the elementary variable types that the tools covers.

```mermaid
graph TD
Atomic
Variable -- is a --> Atomic
Pointer -- is a --> Atomic
Array -- is a --> Atomic
Array -- contains (*) --> Atomic
Pointer -- points to (1) --> MemorySlot
MemorySlot -- contains (*) --> Pointer
MemorySlot -- contains (*) --> Variable
```

Following the reading of the diagram, atomic is the base of this part of the module. It defines all the atomic operations that every single variable type will then have to define specifically for their use. Some operations, of course, don't apply to some variable types, which, in that case, should cause a weakness flag to be created.

The first elementary type are **variables**. They are the simplest type as they only store one value in their memory. They can either be **integers**, **floats** or **characters** and their weakness detection is according to their type.

They are defined in the following way:

- `Variable`:
  - `name`: The name of the variable.
  - `type`: The data type (e.g., `INT`, `FLOAT`, `CHAR`).
  - `value`: The current value or `undefined` if unknown.
  - `max`: The maximum possible value or `undefined` if unknown.
  - `min`: The minimum possible value or `undefined` if unknown.

The second elementary type are **pointers**. Due to their dynamic nature, they require an auxilary structure to be defined, some sort of dynamic memory that keeps track of 'address' content.

Therefore, **memory slots** were created. These are stored in a dictionary that is shared by all pointer instances and they work like **arrays**, having a limited size and storing **variables** or **pointers** of certain type. Any allocated pointer stores the index of a memory slot.

As in `C` it is also allowed to have pointers that point to pointers (int ***, for example), they will also have what the tool calls as *dynamic level*, which tells if the memory slot stores the actual variable or a pointer with a dynamic level below.

Pointers are therefore defined by:

- `Pointer`:
  - `name`: The name of the pointer.
  - `type`: The data type (e.g., `INT`, `FLOAT`, `CHAR`).
  - `dynamic_level`: The dynamic level of the pointer.
  - `value`: The index of the memory slot, `NULL` or undefined if unknown.

And memory slots by:

- `MemorySlots`:
  - `type`: The data type (e.g., `INT`, `FLOAT`, `CHAR`).
  - `size`: The size of the memory slot (number of elements of the type of the memory slot).
  - `level`: The dynamic level the pointers that point to the memory slot.
  - `values`: The dictionary of values the memory slot stores.

The last elementary type are **arrays**. They are defined in a similar way to memory slots, having limited sizes and storing values of the desired variable types.

The difference is, as arrays can be multi-dimensional, they can also store **sub-arrays** which either store more sub-arrays or **variables** and **pointers** themselves, depending on the array type.

Arrays are, therefore, defined by:

- `Array`:
  - `name`: The name of the pointer.
  - `type`: The data type (e.g., `INT`, `FLOAT`, `CHAR`).
  - `dynamic_level`: The dynamic level of the array (if it stores pointers (and what level) or variables).
  - `array_level`: The array level of the array (if it stores sub-arrays or actual values).
  - `size`: The size of the array (number of elements of the type of the array).
  - `elements`: The dictionary of values the array stores.

With the help of these structures, the weakness flagging works simply by detecting irregularities on assignments, for example, if a value overflows when storing it on an integer or if an index out of bounds for a certain array is trying to be accessed.

In case a weakness is detected and the value to assign can't quite be defined for sure, `UNDEFINED` is the value that is assigned instead. This means that it is not possible to know what is exactly the value of an object, meaning it could be anything that is possible for that object.

For variables, if a value is `UNDEFINED` and if possible, interval ranges of values that variable can be in are used, so the analyzer always has the biggest amount of information possible to make its decisions.

#### Regular Operations

With the previous structures defined, regular operations simply take them as **input** and **output** an object that represents a result.

The same rules apply here, and if a weakness detected in an operation makes it unclear what value should be the output, the object is given with an undefined value.

For arithmetic operations, it is considered that only variables are **valid inputs** (in case an operation is defined as 5 + 10, these values should first be converted into **temporary variable**) and therefore the output is always a **floating variable**, which is the one with more information.

For logical operations, the result is always a **boolean variable** (represented with **integers** in `C`), and as **input** it will accept either **pointers** or **variables**.

### Traversal Module

Now part of the execution flow of the tool, this module works together with the **detection module**. Using an abstract syntax tree it interprets `C` instructions and correctly associates the desired operation (defined in the detection module) to them.

In order to facilitate the interpretation, it also does some pre-processing of the source code, converting operations that do the same into a single common one, extending macros in the code and removing the include operations (which are not part of the scope of the tool).

Acumulating the **flags** of the different operations, after finishing its interpretation this module will ultimately call the report generator with the list of found flags.

## External Tools

In order to assist with the development of the tool, some external libraries were used to implement functionalities that were not the main focus of this implementation.

- **jinja2**: A templating engine for Python used to generate dynamic HTML or other text formats. Commonly used in web frameworks like Flask to render web pages with dynamic content.

- **weasyprint**: A visual rendering engine for HTML and CSS that can output to PDF. It's useful for converting web pages or HTML content into high-quality printable PDFs.

- **requests**: A simple and elegant HTTP library for Python, used to send HTTP/1.1 requests with methods like GET and POST. Ideal for interacting with RESTful APIs.

- **matplotlib**: A comprehensive library for creating static, animated, and interactive visualizations in Python. Often used for plotting graphs and charts in scientific computing and data analysis.

- **pycparser**: A complete parser for the C language written in pure Python. It parses C code into an abstract syntax tree, making it useful for static analysis, code translation, or custom tooling.

## Planning

The project planning can be found at [Project Plan](./plan.md). This file aims to explain how the project is being divided and organized by its team, giving a full transparency on its development.

## Authorship

```
Gabriel Pereira
Guilherme Oliveira
Gustavo Lima
```