file_path = "input.txt"


def crosses(prev, curr):
    total = 0
    if curr < 0:
        if prev == 0:
            total -= 1
        if curr % 100 == 0:
            total += 1
        total += -(curr // 100)
        return total
    elif curr == 0:
        return 1
    else:
        return curr // 100


file_contents = []
with open(file_path, "r") as file:
    file_contents = file.readlines()

curr = 50
count = 0
for index, line in enumerate(file_contents):
    try:
        direction = line[0]
        value = int(line[1:])
        prev = curr
        if direction == "L":
            curr -= value
        else:
            curr += value
        res = crosses(prev, curr)
        print(
            f"The difference for the line: {line.strip()} from {prev} to {curr} with calculated diff {res}"
        )
        count += res

        curr %= 100
    except:
        print("Found problem in the following line: ", line, "at line number: ", index)

print("The password is: ", count)
