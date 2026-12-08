import math
import pathlib
from collections import defaultdict


def solution(input_file: str) -> int:
    frequencies = defaultdict(int)
    with open(f"{pathlib.Path(__file__).parent.resolve()}/{input_file}") as input_file:
        input = [int(l.strip()) for l in input_file]

    for identifier in input:
        frequencies[identifier] += 1

    topk = []

    for _ in range(3):
        top = max(frequencies, key=frequencies.get)
        del frequencies[top]
        topk.append(top)
    return math.prod(topk)


with open(f"{pathlib.Path(__file__).parent.resolve()}/test_output.txt") as output_file:
    output = int(output_file.readline().strip())

assert solution("test_input.txt") == output
print(solution("input.txt"))  # 281965740
