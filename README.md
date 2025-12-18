# Python Fundamentals Collection

A collection of Python programming exercises completed during first-year, first semester at Carleton University. These projects demonstrate fundamental programming concepts including data structures, algorithms, and text processing.

## Overview

This repository contains four Python programs that explore core programming concepts:
- Matrix multiplication using nested loops
- Dictionary operations and data manipulation
- List and tuple slicing techniques
- String processing and dictionary creation

## Projects

### 1. Matrix Multiplication (`mulMatrix.py`)

A program that performs matrix multiplication (dot product) on two user-inputted matrices.

**Features:**
- Interactive matrix creation with input validation
- Dimensional compatibility checking
- Standard matrix multiplication algorithm
- Error handling for invalid inputs

**Usage:**
```bash
python mulMatrix.py
```

The program will prompt you to:
1. Enter dimensions for Matrix 1 (rows and columns)
2. Input values for each row
3. Enter dimensions for Matrix 2
4. Input values for each row
5. View the resulting dot product matrix

**Example:**
```
Matrix 1:
Please enter the number of rows for the matrix: 2
Please enter the number of columns for the matrix: 3
Please enter the numbers for row 1: 1 2 3
Please enter the numbers for row 2: 4 5 6

Matrix 2:
Please enter the number of rows for the matrix: 3
Please enter the number of columns for the matrix: 2
Please enter the numbers for row 1: 7 8
Please enter the numbers for row 2: 9 10
Please enter the numbers for row 3: 11 12
```

### 2. Dictionary Operations (`Part1Q1.py`)

Demonstrates various Python dictionary operations using a student data structure.

**Concepts Covered:**
- Accessing keys and values with `.keys()` and `.get()`
- Modifying dictionary entries
- Adding new key-value pairs
- Removing items with `.pop()`
- Deleting entries with `del`
- Clearing entire dictionaries with `.clear()`

**Data Structure:**
```python
student = {
    "name": "Alice Smith",
    "age": 17,
    "grade": "12th",
    "subjects": {"Math": 88, "English": 92, "Science": 85, "History": 90}
}
```

**Note:** Uncomment different sections (A-E) to test various operations.

### 3. Slicing Operations (`Part1Q2.py`)

Explores Python's slicing syntax with tuples and lists, including nested structures.

**Concepts Covered:**
- Basic tuple slicing: `tuple[start:end]`
- Step slicing: `tuple[start:end:step]`
- Slicing nested lists (2D arrays)
- Extracting sub-arrays from multi-dimensional data

**Examples Include:**
- Number sequences
- Letter extraction with steps
- Student data sublists
- Grid navigation
- Table data extraction

**Note:** Uncomment different sections (A-E) to test various slicing operations.

### 4. Phonetic Dictionary (`phonetic.py`)

Creates a phonetic dictionary that organizes words from a paragraph by their starting letters.

**Features:**
- Text preprocessing (remove punctuation, convert to lowercase)
- Word extraction and cleaning
- Alphabetical categorization
- Dictionary generation with a-z keys

**Usage:**
```bash
python phonetic.py
```

**Note:** Uncomment the `paragraph` variable in the `main()` function or modify it with your own text.

**Output Format:**
```
The Phonetic Dictionary:

a: ['and', 'almost', 'all', 'ached', 'another', 'and', 'and']
b: ['body', 'beyond', 'belief', 'but']
c: []
...
```

## Technical Details

### Functions Overview

#### `mulMatrix.py`
- `createMatrix()` - Creates a matrix from user input with validation
- `multipleMatrix(matrixA, matrixB)` - Performs matrix multiplication
- `main()` - Orchestrates the program flow

#### `phonetic.py`
- `prepText(paragraph)` - Cleans and tokenizes text
- `createDict(wordList)` - Organizes words by starting letter
- `main()` - Executes the complete workflow

## Learning Objectives

These programs were designed to practice:
- ✅ Input validation and error handling
- ✅ Nested loop structures
- ✅ 2D array manipulation
- ✅ Dictionary operations
- ✅ List comprehension concepts
- ✅ String processing
- ✅ Algorithm implementation (matrix multiplication)
- ✅ Function design and documentation

## Requirements

- Python 3.x
- No external libraries required (uses only standard library)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/python-fundamentals.git
cd python-fundamentals
```

2. Run any script:
```bash
python mulMatrix.py
python Part1Q1.py
python Part1Q2.py
python phonetic.py
```

## Course Context

**Institution:** Carleton University  
**Academic Period:** Year 1, Semester 1  
**Topics:** Introductory Python Programming

## Future Enhancements

### `mulMatrix.py`
- [ ] Support for floating-point numbers
- [ ] Matrix addition and subtraction
- [ ] Matrix transposition
- [ ] Determinant calculation

### `phonetic.py`
- [ ] Count word frequencies
- [ ] Sort words within each letter group
- [ ] Export dictionary to file (JSON/CSV)
- [ ] Handle contractions and apostrophes
- [ ] Support for numbers and special characters

## Contributing

This is a personal learning repository, but suggestions and improvements are welcome! Feel free to open an issue or submit a pull request.

## License

This project is open source and available under the MIT License.

## Acknowledgments

- Carleton University Computer Science Department
- Course instructors and TAs
- Python documentation and community resources
