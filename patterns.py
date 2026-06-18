class Patterns:
    
    def __init__(self, n):
        self.n = n

    # Rectangle
    def rectangle(self):
        print("\nRectangle shape")
        count=0
        for i in range(self.n):
            for j in range(self.n):
                print("*", end=" ")
                count+=1
            print()
        print("Count Stars",count)

    # Inverted Triangle
    def inverted_triangle(self):
        print("\nInverted Triangle")
        count=0
        for i in range(self.n, 0, -1):
            print("* " * i)
            count+=1
        print("Count Stars",count)

    # Right Angle Triangle
    def pyramid(self):
        print("\nRight Angle Triangle")
        count=0
        for i in range(1, self.n + 1):
            print("* " * i)
            count+=1
        print("Count Stars",count)

    # Centered Pyramid
    def pyramid_shape(self):
        print("\nCentered Pyramid")
        count=0
        for i in range(self.n):
            print(" " * (self.n - i - 1) + "* " * (i + 1))
            count+=1
        print("Count Stars",count)

    # Rhombus
    def rhombus(self):
        print("\nRhombus Shape")
        count=0
        
        # Upper part
        for i in range(1, self.n + 1):
            print(" " * (self.n - i) + "* " * i)
            count+=1
        
        # Lower part
        for i in range(self.n - 1, 0, -1):
            print(" " * (self.n - i) + "* " * i)
            count+=1
        print("Count Stars",count)


# Main Program
a = int(input("Enter the number: "))
b = int((input("Enter the number:")))
c=a+b
print("Addition of two is",c,"so i will applied to it")

obj = Patterns(c)

obj.pyramid()
obj.inverted_triangle()
obj.rectangle()
obj.pyramid_shape()
obj.rhombus()