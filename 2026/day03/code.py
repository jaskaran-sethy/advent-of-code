from pathlib import Path


def detect_squares(map: list[str]) -> int:
    square_count = 0
    for i in range(len(map) - 1):
        for j in range(len(map[i]) - 1):
            for square_size in range(1, min(len(map) - i, len(map[i]) - j)):
                if (
                    map[i][j] == "#"
                    and map[i][j] == map[i][j + square_size]
                    and map[i][j] == map[i + square_size][j]
                    and map[i][j] == map[i + square_size][j + square_size]
                ):
                    square_count += 1
    return square_count


def detect_rotated_squares(forestMap: list[str]) -> int:
    squares = set()
    for i in range(len(forestMap) - 1):
        for j in range(len(forestMap[i]) - 1):
            position1 = (i, j)
            if forestMap[position1[0]][position1[1]] != "#":
                continue
            for i2 in range(i, len(forestMap)):
                for j2 in range(len(forestMap[i])):
                    position2 = (i2, j2)
                    if (position1 == position2) or forestMap[position2[0]][
                        position2[1]
                    ] != "#":
                        continue
                    horizontal_distance = position2[1] - position1[1]
                    vertical_distance = position2[0] - position1[0]
                    try:
                        position3 = (
                            position1[0] + horizontal_distance,
                            position1[1] - vertical_distance,
                        )
                        position4 = (
                            position2[0] + horizontal_distance,
                            position2[1] - vertical_distance,
                        )
                        if (position3[0] < 0) or (position3[1] < 0) or (position4[0] < 0) or (position4[1] < 0):
                            continue
                        if (position3[0] >= len(forestMap)) or (position3[1] >= len(forestMap[0])) or (position4[0] >= len(forestMap)) or (position4[1] >= len(forestMap[0])):
                            continue
                        if (forestMap[position3[0]][position3[1]] == "#") and (
                            forestMap[position4[0]][position4[1]] == "#"
                        ):
                            squares.add(
                                frozenset(  
                                sorted(
                                    [
                                        position1,
                                        position2,
                                        position3,
                                        position4,
                                    ]
                                )
                            )
                            )

                    except IndexError:
                        continue
    return len(squares)


with open(Path(__file__).parent / "example.txt") as f:
    map = [line.strip() for line in f]
    print(detect_squares(map))
    print(detect_rotated_squares(map))


with open(
    Path(__file__).parent / ".." / ".." / "inputs" / "2026" / "day03.txt"
) as f:
    map = [line.strip() for line in f]
print(detect_squares(map))
print(detect_rotated_squares(map))
