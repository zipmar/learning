class A:
    def __init__(self):
        self.X = 1337
        print("Konstruktor von A")

    def m(self):
        print("Methode m von A. Es ist self.X =", self.X)


class B(A):

    def __init__(self):
        super().__init__()

    def n(self):
        print("Methode n von B")


if __name__ == '__main__':
    b = B()
    b.m()
