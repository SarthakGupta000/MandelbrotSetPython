import math

def calculate_complex_coordinates(scale : float, pixels : list, coordinates : tuple):
    centre = ((len(pixels) - 1) / 2, (len(pixels) - 1) / 2)
    a = (coordinates[0] - centre[0]) * scale
    b = (centre[1] - coordinates[1]) * scale
    pos = complex(a, b)
    return pos

def get_scalar(coordinates : complex):
    dist = math.sqrt((coordinates.real ** 2) + (coordinates.imag ** 2))
    return dist

def get_next_iteration(current : complex, num : complex):
    new = current ** 2 + num
    return new

# 1 for in the figure
# 0 for out of the figure
def get_value(coordinates : complex, iterations : int):
    z = complex(0, 0)
    for i in range(iterations):
        dist = get_scalar(z)
        if dist > 2: # mathematically proven
            return 0
        z = get_next_iteration(z, coordinates)
    return 1

# chooses the scale itself
def fill_grid(grid : list, iterations : int):
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            num = calculate_complex_coordinates((3 / len(grid)), grid, (j, i)) # grid is square
            val = get_value(num, iterations)
            if val == 0:
                grid[i][j] = "."
            else:
                grid[i][j] = "#"

if __name__ == "__main__":
    print("Please use this file as a module only")