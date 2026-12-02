WAYPOINTS = "roygbv"


def parse(filepath):
    with open(filepath, "r") as file:
        data = file.readline().strip()
    return data


def part1(data):
    result = 0
    current = 0

    for waypoint in data:
        current += 1
        current %= len(WAYPOINTS)
        result += 1

        while waypoint != WAYPOINTS[current]:
            current += 1
            current %= len(WAYPOINTS)
            result += 1

    return result


def part2(data):
    result = 0
    return result


data_input = parse("input.txt")

print(f"part 1 sample (16): {part1('obbvb')}")
print(f"part 1 sample (11): {part1('roygbv')}")
print(f"part 1 sample (30): {part1('vbgyor')}")
print(f"part 1 sample (35): {part1('vvvvvv')}")
print(f"part 1 input:       {part1(data_input)}")
#print(f"part 2 sample (): {part2(data_sample)}")
#print(f"part 2 input:      {part2(data_input)}")

