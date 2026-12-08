import math
import pathlib
from collections import defaultdict
from typing import Literal


def solution(input_file_name: str, type: Literal["min", "max"]) -> int:
    frequencies = defaultdict(int)
    with open(
        f"{pathlib.Path(__file__).parent.resolve()}/{input_file_name}"
    ) as input_file:
        input = [int(l.strip()) for l in input_file]

    for identifier in input:
        frequencies[identifier] += 1

    topk = []

    for _ in range(3):
        top = (
            max(frequencies, key=frequencies.get)
            if type == "max"
            else min(frequencies, key=frequencies.get)
        )
        del frequencies[top]
        topk.append(top)
    return math.prod(topk)


with open(
    f"{pathlib.Path(__file__).parent.resolve()}/test_output_part1.txt"
) as output_file:
    output = int(output_file.readline().strip())

assert solution("test_input.txt", "max") == output
print(solution("input.txt", "max"))  # 281965740

with open(
    f"{pathlib.Path(__file__).parent.resolve()}/test_output_part2.txt"
) as output_file:
    output = int(output_file.readline().strip())

assert solution("test_input.txt", "min") == output
print(solution("input.txt", "min"))  # 143638748
