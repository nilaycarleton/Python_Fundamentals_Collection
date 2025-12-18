def createMatrix():
    """
    Function Description:
        Creates a matrix by taking user input for the number of rows, columns, and the values for each row. Ensures inputs are valid and match the specified dimensions.
    Parameter(s): 
        None (Inputs are collected via user input during function execution).
    Return:   
        A 2D list representing the matrix.
    """
    
    rows = int(input("Please enter the number of rows for the matrix: "))
    columns = int(input("Please enter the number of columns for the matrix: "))
    
    matrix = []

    for rowNum in range(1, rows + 1):
        flag = True
        while flag:
            try:
                enterNum = input(f"Please enter the numbers for row {rowNum} (Example: 2 3 3): ")
                enterNum = (enterNum.strip()).split()
                
                convertedRow = []
                for num in enterNum:
                    convertedRow.append(int(num))
                
                if (len(convertedRow) == columns):  
                    matrix.append(convertedRow)
                    flag = False
                else:
                    print("The number of inputs doesn't match the number of columns. Please re-type the numbers for the row.\n")
            except ValueError:
                print("One or more inputs are not valid integers. Please re-type the numbers for the row.\n")
                
    return matrix

def multipleMatrix(matrixA, matrixB):
    """
    Function Description:
        Multiplies two matrices (matrixA and matrixB) using the dot product method, ensuring their dimensions are compatible for multiplication.
    Parameter(s): 
        matrixA (list): A 2D list representing the first matrix.
        matrixB (list): A 2D list representing the second matrix.
    Return:   
        A 2D list representing the resulting matrix from the dot product, or None if the matrices cannot be multiplied.
    """
    
    rowsA, colsA = len(matrixA), len(matrixA[0])  
    rowsB, colsB = len(matrixB), len(matrixB[0])  

    if colsA != rowsB:
        return None  
    
    result = []
    for _ in range(rowsA):
        result.append([0] * colsB)  
    

    for i in range(rowsA):
        for j in range(colsB):
            for k in range(colsA): 
                result[i][j] += matrixA[i][k] * matrixB[k][j]
                
    return result

def main():
    """
    Function Description:
        Executes the program, allowing the user to input two matrices and calculate their dot product if compatible. Continuously prompts the user to re-enter matrices if they are invalid for multiplication.
    Parameter(s): 
        None (The function directly interacts with the user via input and output).
    Return:   
        None (Prints the resulting matrix or error messages based on user input).
    """
    
    flag = True
    while flag:
        print("\nMatrix 1:\n")
        matrix1 = createMatrix()
        print("\nMatrix 2:\n")
        matrix2 = createMatrix()
        result = multipleMatrix(matrix1, matrix2)
        
        if (result != None):
            print("\nThe dot product of the matrices is: ")
            for row in result:
                print(row)
                flag = False
        else:
            print("\nThe matrices are invaild for the dot product. Please re-enter the matrices")
            
main()
