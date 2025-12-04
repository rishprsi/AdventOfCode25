import sys


def find_invalids(file_path):
    try:
        already_found = {}
        ranges = []
        with open(file_path, "r") as f:
            file_str = f.read()
            ranges = file_str.split(",")

        total = 0
        for curr_range in ranges:
            length = len(curr_range.split("-")[1].strip())
            curr = 2
            while length // curr > 0:
                total += decodeRange(curr_range, curr, already_found)
                curr += 1

            print("The sum is:", total)

    except Exception as e:
        raise Exception(e)


def decodeRange(curr_range, divide_factor, already_found):
    curr_range.strip()
    first, second = curr_range.split("-")
    first = first.strip()
    second = second.strip()
    print("The ranges are: ", first, second, divide_factor)
    while len(first) % divide_factor != 0:
        first = str(10 ** len(first))
        if len(first) > len(second):
            return 0
    while len(second) % divide_factor != 0:
        second = str(10 ** (len(second) - 1) - 1)
        if len(second) < len(first):
            return 0

    half_len = len(first) // divide_factor
    first_half = int(first[:half_len])
    first = int(first)
    second = int(second)
    curr_sum = 0

    full = int(str(first_half) * divide_factor)
    while full <= second:
        if full >= first and full not in already_found:
            already_found[full] = True
            # print("", full)
            curr_sum += full
        first_half += 1
        full = int(str(first_half) * divide_factor)
    print("sum", curr_sum)
    return curr_sum


if __name__ == "__main__":
    file_path = "practice.txt"
    if len(sys.argv) > 1:
        file_path = sys.argv[1]

    find_invalids(file_path)
