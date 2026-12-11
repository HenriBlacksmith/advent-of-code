import pathlib


def solution(forest_map: list[str]) -> int:
    square_count = 0
    n = len(forest_map)
    m = len(forest_map[0])
    for i in range(n - 1):
        for j in range(m - 1):
            if forest_map[i][j] == "#":
                for k in range(j + 1, m):
                    if (
                        forest_map[i][k] == "#"
                        and i + k - j < n
                        and forest_map[i + k - j][j] == "#"
                        and forest_map[i + k - j][k] == "#"
                    ):
                        square_count += 1

    return square_count


test_maps: list[tuple[list[str], int]] = [
    (
        [
            "#####",
            "#####",
            "#####",
            "#####",
            "#####",
        ],
        30,
    ),
    (
        [
            "#.#.#",
            ".....",
            "#.#.#",
            ".....",
            "#.#.#",
        ],
        5,
    ),
    (
        [
            "#...#",
            ".....",
            ".....",
            ".....",
            "#...#",
        ],
        1,
    ),
    (
        [
            ".#..#",
            ".....",
            ".....",
            ".#..#",
            ".....",
        ],
        1,
    ),
    (
        [
            ".....",
            ".....",
            ".##..",
            ".##..",
            ".....",
        ],
        1,
    ),
]
for test_map in test_maps:
    assert solution(test_map[0]) == test_map[1]

with open(f"{pathlib.Path(__file__).parent.resolve()}/input.txt") as input_file:
    input = input_file.readlines()
print(solution(input))  # 316

"""
(i,j) -> (k,l)

(0,1) -> (1,4) ->(3,0) -> (4,3)
delta_x=1=i-k
delta_y=3=l-j

i+delta_y,j-delta_x
k+delta_y,l-delta_x

(0,2)->(2,0)->(2,4)->(4,2)
delta_x=2
delta_y=2
"""


def solution(forest_map: list[str]) -> int:
    square_count = 0
    n = len(forest_map)
    m = len(forest_map[0])
    for i in range(n - 1):
        for j in range(m - 1):
            if forest_map[i][j] == "#":
                for k in range(n):
                    for l in range(m-1):
                        #print(l, "<", m, "len", len(forest_map[k]))
                        if i * m + j < k * m + l and forest_map[k][l] == "#":
                            delta_x = i - k
                            delta_y = j - l
                            if (
                                # Check for squares that are inside the bounds
                                i + delta_y < n
                                and j - delta_x < m
                                and k + delta_y < n
                                and l - delta_x < m
                                # Check for squares below the first point
                                and i <= i + delta_y
                                # Look for the possible second edge given the two first points
                                and forest_map[i + delta_y][j - delta_x] == "#"
                                and forest_map[k + delta_y][l - delta_x] == "#"
                            ):
                                square_count += 1
    return square_count


rotated_test_maps: list[tuple[list[str], int]] = [
    (
        [
            ".#...",
            "....#",
            ".....",
            "#....",
            "...#.",
        ],
        1,
    ),
    (
        [
            "..#..",
            ".....",
            "#...#",
            ".....",
            "..#..",
        ],
        1,
    ),
    (
        [
            "#######",
            "#######",
            "#######",
            "#######",
            "#######",
            "#######",
            "#######",
        ],
        196,
    ),
    (
        [
            "#..#..#",
            ".......",
            ".......",
            "#..#..#",
            ".......",
            ".......",
            "#..#..#",
        ],
        6,
    ),
]
for test_map in rotated_test_maps:
    assert solution(test_map[0]) == test_map[1]

with open(f"{pathlib.Path(__file__).parent.resolve()}/input.txt") as input_file:
    input = input_file.readlines()
print(solution(input))  # 1273
