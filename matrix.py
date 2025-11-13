class Matrix:
    def __init__(self, data):
        # Initialize matrix with a list of lists
        if not all(len(row) == len(data[0]) for row in data):
            raise ValueError("All rows must have the same number of columns")
        self.data = data
        self.rows = len(data)
        self.cols = len(data[0])

    def __str__(self):
        return '\n'.join(['\t'.join(map(str, row)) for row in self.data])

    def __add__(self, other):
        # Matrix addition
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Matrices must have the same dimensions to add")
        result = [
            [self.data[i][j] + other.data[i][j] for j in range(self.cols)]
            for i in range(self.rows)
        ]
        return Matrix(result)

    def __sub__(self, other):
        # Matrix subtraction
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Matrices must have the same dimensions to subtract")
        result = [
            [self.data[i][j] - other.data[i][j] for j in range(self.cols)]
            for i in range(self.rows)
        ]
        return Matrix(result)

    def __matmul__(self, other):
        # Matrix multiplication using the @ operator
        if self.cols != other.rows:
            raise ValueError("Number of columns of first matrix must equal number of rows of second matrix")
        result = [
            [sum(self.data[i][k] * other.data[k][j] for k in range(self.cols))
             for j in range(other.cols)]
            for i in range(self.rows)
        ]
        return Matrix(result)

# Example usage:
if __name__ == "__main__":
    A = Matrix([[1, 2], [3, 4]])
    B = Matrix([[5, 6], [7, 8]])

    print("Matrix A:")
    print(A)

    print("\nMatrix B:")
    print(B)

    print("\nA + B:")
    print(A + B)

    print("\nA - B:")
    print(A - B)

    print("\nA * B:")
    print(A @ B)  # Use @ for matrix multiplication
