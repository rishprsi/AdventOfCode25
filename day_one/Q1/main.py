file_path = "input.txt"

file_contents = []
with open(file_path, "r") as file:
    file_contents = file.readlines()

curr = 50
count = 0
for index, line in enumerate(file_contents):
    try:
        direction = line[0]
        value = int(line[1:])

        if direction == "L":
            curr -= value
        else:
            curr += value

        curr %= 100
        if curr == 0:
            count += 1
    except:
        print("Found problem in the following line: ", line, "at line number: ", index)

print("The password is: ", count)
