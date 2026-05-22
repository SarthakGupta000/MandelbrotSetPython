import util

def main(precision : int, side : int):
    pixels = [["." for i in range(side)] for j in range(side)]
    util.fill_grid(pixels, precision)
    for i in pixels:
        print(i)

if __name__ == "__main__":
    main(100, 20)