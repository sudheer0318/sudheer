'''rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))
matrix = []
print("Enter the elements row-wise:")
for i in range(rows):
    row = []
    for j in range(cols):
        val = int(input(f"Element [{i+1}][{j+1}]: "))
        row.append(val)
    matrix.append(row)

print("The matrix is:")
for row in matrix:
    for val in row:
        print(val, end=" ")
    print()                        '''

 # Addition of two matrices

rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

print("Enter elements of first matrix:")
matrix1 = []
for i in range(rows):
    row = []
    for j in range(cols):
        row.append(int(input(f"Element [{i+1}][{j+1}]: ")))
    matrix1.append(row)

print("Enter elements of second matrix:")
matrix2 = []
for i in range(rows):
    row = []
    for j in range(cols):
        row.append(int(input(f"Element [{i+1}][{j+1}]: ")))
    matrix2.append(row)

# Adding the two matrices
result = []
for i in range(rows):
    row = []
    for j in range(cols):
        row.append(matrix1[i][j] + matrix2[i][j])
    result.append(row)

print("Sum of the two matrices:")
for row in result:
    print(*row)