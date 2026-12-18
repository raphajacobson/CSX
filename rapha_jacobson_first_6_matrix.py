#Name: Rapha Jacobson
#Description: preforms functions to matrices
#1.0 LRJ

class Matrix:

   
    def __init__(self, rows, cols=None):
        """
        Two ways to build a Matrix:

            Matrix([[1, 2], [3, 4]])   # from a list of rows
            Matrix(3, 4)               # a 3 x 4 matrix of zeros
        """
        if cols is None:
            self.data = rows
            self.rows = len(rows)
            self.cols = len(rows[0])
        else:
            self.rows = rows
            self.cols = cols
            self.data = [[0] * cols for _ in range(rows)]

    def copy(self):
        """
        Returns a copy of a matrix
        """
        return Matrix([row[:] for row in self.data])
    
    @staticmethod
    def identity(n):
        """Returns the n x n identity matrix."""
        result = Matrix(n, n)
        for i in range(n):
            result.data[i][i] = 1
        return result

    def __eq__(self, other):
        """Lets you compare matrices with ==. Allows tiny round-off differences."""
        if self.rows != other.rows or self.cols != other.cols:
            return False
        return all(
            abs(self.data[i][j] - other.data[i][j]) < 1e-9
            for i in range(self.rows)
            for j in range(self.cols)
        )

    # ------------------------------------------------------------------
    # 1) print
    # ------------------------------------------------------------------
    def print(self):
        """Prints the matrix to the screen, one row per line."""
        for row in self.data:
                    print(row)

    # ------------------------------------------------------------------
    # 3) times
    # ------------------------------------------------------------------
    
    def add(self, y):
        """
        add together 2 matrices
        """
        sum_matrix = Matrix(int(self.rows), int(self.cols))
        if self.rows != y.rows or self.cols != y.cols:
            raise ValueError("These matrices are unable to be added")
        else:
            for r in range(self.rows):
                for c in range(self.cols):
                    sum_matrix.data[r][c] = self.data[r][c] + y.data[r][c]
            return sum_matrix

    def times(self, y):
        """Returns the product of this matrix times y."""
        if self.cols != y.rows:
            raise ValueError("These matrices are unable to be multiplied")
        product_matrix = Matrix((self.rows), (y.cols))
        for r in range(self.rows):
            row = self.data[r]
            for c in range(y.cols):
                col = []
                for x in range(y.rows):
                    col.append(y.data[x][c])
                total = 0
                for k in range(len(row)):
                    total = total + row[k] * col[k]
                product_matrix.data[r][c] = total
        return product_matrix


    def scalarTimesRow(self, scalar, rownumber):
        """
        Returns a matrix with row `rownumber` multiplied by `scalar`
        """
        scalar_matrix = self.copy()
        i = int(rownumber) - 1
        for c in range(self.cols):
            scalar_matrix.data[i][c] = self.data[i][c] * scalar

        return scalar_matrix
        
            
    # ------------------------------------------------------------------
    # 5) switchRows
    # ------------------------------------------------------------------
    def switchRows(self, firstrow, secondrow):
        """Returns a matrix with rows `firstrow` and `secondrow` exchanged."""
        switched_matrix = self.copy()
        a = firstrow - 1
        b = secondrow - 1
        for c in range(self.cols):
             temp = switched_matrix.data[a][c]                                  #make variable so a isnt copied into b
             switched_matrix.data[a][c] = switched_matrix.data[b][c]
             switched_matrix.data[b][c] = temp
        return switched_matrix

    # ------------------------------------------------------------------
    # 6) linearCombRows
    # ------------------------------------------------------------------
    def linearCombRows(self, scalar, firstrow, secondrow):
        """Returns a matrix where scalar times row `firstrow` is added to row `secondrow`."""

        new_matrix = self.copy()
        a = firstrow - 1
        b = secondrow - 1
        scaled = (new_matrix.scalarTimesRow(scalar, firstrow))
        for i in range(scaled.cols):
             new_matrix.data[b][i] = self.data[b][i] + scaled.data[a][i]
        #make the 'added' matrix - the first row stays the same and the second row is 'added_row'

        return new_matrix

# ----------------------------------------------------------------------
# Test class
# ----------------------------------------------------------------------
if __name__ == "__main__":
    x = Matrix([[0, 2, 1], [3, 4, 0], [2, 5, 1]])
    y = Matrix([[2, 0, 4], [6, 2, 8]])

    while True:
        inp = input(f"Hi." \
        "\n What would you like to do? (enter a number)" \
        "\n 1. print a matrix " \
        "\n 2. add 2 matrices " \
        "\n 3. multiply 2 matrices " \
        "\n 4. scale a row within a matrix " \
        "\n 5. switch rows of a matrix " \
        "\n 6. add a scalar multiple of one row to another " \
        "\n 7. end this program \n")
        if inp == "1":
            i = input("would you like to print matix x or y: ")
            if i == "x" or i == "X":
                x.print()
            elif i == "y" or i == "Y":
                y.print()
            else:
                print("Invalid input")
            continue
        elif inp == "2":
            print("adding matrix x to matrix y")
            try:
                x.add(y).print()
            except ValueError:
                print("These matrices are unable to be added")
            continue
        elif inp == "3":
            print("Multiplying matrix x by matrix y")
            try:
                x.times(y).print()
            except ValueError:
                print("These matrices are unable to be multiplied")
            continue
        elif inp == "4":
            try:
                r = int(input("which row would you like to scale?: "))
                s = float(input("what would you like your scalar to be?: "))
            except ValueError:
                print("please enter numbers")
                continue
            print(f"scaling matrix x row {r} by a scale of {s}")
            x.scalarTimesRow(s, r).print()
            continue
        elif inp == "5":
            try:
                f = int(input("enter the first row you would like to switch: "))
                s = int(input("enter the second row you would like to switch: "))
            except ValueError:
                print("please enter numbers")
                continue
            if 1 <= f <= x.rows and 1 <= s <= x.rows:         #make sure the rows are available to switch
                print(f"switching rows {f} and {s} in matrix x")
                x.switchRows(f, s).print()
            else:
                print("these rownumbers are invalid")
            continue
        elif inp == "6":
            try:
                f = int(input("enter the row you would like to scale: "))
                s = int(input("enter the row you would like to add the scaled row to: "))
            except ValueError:
                print("please enter numbers")
                continue
            scalar = float(input("enter the scalar you would like to use: "))
            print(f"scaling row {f} by {scalar} and adding it to row {s}")
            if 1 <= f <= x.rows and 1 <= s <= x.rows:
                x.linearCombRows( scalar, f, s).print()
            else:
                print("these rownumbers are invalid")
            continue
        elif inp == "7":
            print("Bye!")
            exit()
        else:
            print("invalid input - please try again")
            continue
