class Matrix:
    def __init__(self,a=0,b=0,c=0,d=0):
        self.matrix=[
            [a,b],
            [c,d]
        ]
    def __mul__(self, other):
        a=(self.matrix[0][0]*other.matrix[0][0])+(self.matrix[0][1]*other.matrix[1][0])
        b=(self.matrix[0][0]*other.matrix[0][1])+(self.matrix[0][1]*other.matrix[1][1])
        c=(self.matrix[1][0]*other.matrix[0][0])+(self.matrix[1][1]*other.matrix[1][0])
        d=(self.matrix[1][0]*other.matrix[0][1])+(self.matrix[1][1]*other.matrix[1][1])
        return Matrix(a,b,c,d)
    def __truediv__(self, other):
        det_other = other.det()
        if det_other == 0:
            raise ValueError("Matrix is singular and cannot be inverted for division.")
        a = other.matrix[1][1] / det_other
        b = -other.matrix[0][1] / det_other
        c = -other.matrix[1][0] / det_other
        d = other.matrix[0][0] / det_other
        inverse_matrix = Matrix(a, b, c, d)
        return self * inverse_matrix
    def __getitem__(self,index):
        if index<-4 or index>3:
            raise IndexError("Matrix index out of range (use 0-3 -1 -4 only).")
        row = index // 2
        col = index % 2
        return self.matrix[row][col]
    def __str__(self):
        return f"[{self.matrix[0][0]}, {self.matrix[0][1]}]\n[{self.matrix[1][0]}, {self.matrix[1][1]}]"
    def det(self):
        a = self.matrix[0][0]
        b = self.matrix[0][1]
        c = self.matrix[1][0]
        d = self.matrix[1][1]
        return (a * d) - (b * c)