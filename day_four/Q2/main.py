import sys


def getExctractableRolls(rolls):
    deleted = []
    count = 0
    row_len = len(rolls)
    col_len = len(rolls[0])
    new_grid = rolls
    while True:
        curr_del = 0
        for row, roll_line in enumerate(rolls):
            new_line = ""
            for col, roll in enumerate(roll_line):
                if roll == "@" and checkAdjacent(rolls, row, col, row_len, col_len):
                    deleted.append((row, col))
                    # print("Found one at: ", row, col)
                    curr_del += 1
                    count += 1
                    new_line += "."
                elif roll == "@":
                    new_line += "@"
                else:
                    new_line += "."
            rolls[row] = new_line
        if curr_del == 0:
            break
        grid = new_grid

    return count


def checkAdjacent(rolls, i, j, row_len, col_len):
    count = 0
    for row in range(max(0, i - 1), min(i + 2, row_len)):
        for col in range(max(0, j - 1), min(j + 2, col_len)):
            if rolls[row][col] == "@":
                count += 1
            if count > 4:
                return False
    return True


if __name__ == "__main__":
    file_path = "practice.txt"
    if len(sys.argv) > 1:
        file_path = sys.argv[1]

    rolls = []
    with open(file_path, "r") as f:
        rolls = f.readlines()
        f.close()

    print(getExctractableRolls(rolls))
