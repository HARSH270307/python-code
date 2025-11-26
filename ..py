class StarPattern:
    def __init__(self):
        print("welcome to pattern world")
      
    def left_triangle(self, rows):
        """
        this function are called left triangle
        """
        for i in range(1, rows + 1):
            print('*' * i)

    def diamond(self, rows):
        """
        this function are called diamond 
        """
        for i in range(1, rows + 1):
            print(' ' * (rows - i) + '*' * (2 * i - 1))
        
        for i in range(rows - 1, 0, -1):
            print(' ' * (rows - i) + '*' * (2 * i - 1))

    def pyramid(self, rows):
        """
        this function are called pyramid
        """
        for i in range(1, rows + 1):
            print(' ' * (rows - i) + '*' * (2 * i - 1))

    def inverted_pyramid(self, rows):
        """
        this function are called inverted_pyramid
        """
        for i in range(rows, 0, -1):
            print(' ' * (rows - i) + '*' * (2 * i - 1))


def main():
    pattern = StarPattern()
    print("Choose a star pattern:")
    print("1. Left-Aligned Triangle")
    print("2. diamond")
    print("3. Pyramid")
    print("4. Inverted Pyramid")

    choice = int(input("Enter your choice (1-4): ")) 
    rows =  int(input("Enter number of rows: "))


    print("\nPattern Output:\n")
    if choice == 1:
        pattern.left_triangle(rows)
    elif choice == 2:
        pattern.diamond(rows)
    elif choice == 3:
        pattern.pyramid(rows)
    elif choice == 4:
        pattern.inverted_pyramid(rows)
    else:
        print("Invalid choice!")

main()