class MatrixList:
    def __init__(self,*args):
        self.matrices=list(args)
    def __mul__(self, other):
        return MatrixList(*[m * other for m in self.matrices])
    def __truediv__(self, other):
        return MatrixList(*[m / other for m in self.matrices])
    def __getitem__(self, index):
        return self.matrices[index]
    def __str__(self):
        return "\n---\n".join(str(m) for m in self.matrices)