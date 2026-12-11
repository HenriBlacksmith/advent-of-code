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


test_maps = [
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
