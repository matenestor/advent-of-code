from collections import Counter


def parse(filepath):
    with open(filepath, "r") as file:
        data = [int(line) for line in file]
    return data


def part1(data):
    c = Counter(data)
    result = 1
    for i in c.most_common(3):
        result *= i[0]
    return result


def part2(data):
    c = Counter(data)
    result = 1
    for i in c.most_common()[::-1][:3]:
        result *= i[0]
    return result


data_sample = parse("sample1.txt")
data_input = parse("input.txt")

print(f"part 1 sample (186276): {part1(data_sample)}")
print(f"part 1 input:           {part1(data_input)}")
print(f"part 2 sample (193050): {part2(data_sample)}")
print(f"part 2 input:           {part2(data_input)}")

