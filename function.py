class starpattern :

    def right_triangle(self, rows):
        for i in range(1, rows + 1):
            print(' ' * (rows - i) + '*' * i)

    def pyramid(self, rows):
        for i in range(1, rows + 1):
            print(' ' * (rows - i) + '*' * (2 * i - 1))

