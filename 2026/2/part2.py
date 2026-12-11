# pattern = "roygbv"

from collections import defaultdict

best_instructions = {
    "r": "rvbgyo",
    "o": "orvbgy",
    "y": "yorvbg",
    "g": "gyorvb",
    "b": "bgyorv",
    "v": "vbgyor",
}

test_programs: dict[str, int] = {
    "vrvbvg": 33,
    "groovyyoyo": 55,
    "roygbvroygbvroygbv": 103,
}


def waypoint(position: int) -> str:
    """
    pattern = "roygbv"
    # r 0+6*k
    # o 1+6*k
    # y 2+6*k
    # g 3+6*k
    # b 4+6*k
    # v 5+6*k
    """
    match position % 6:
        case 0:
            return "r"
        case 1:
            return "o"
        case 2:
            return "y"
        case 3:
            return "g"
        case 4:
            return "b"
        case 5:
            return "v"


def best_available_instruction(
    frequencies: dict[str, int], current_waypoint: str
) -> str:
    ranked_instructions = best_instructions[current_waypoint]
    rank = 0
    while frequencies[ranked_instructions[rank]] == 0:
        rank += 1
    return ranked_instructions[rank]


def solution(program: str) -> int:
    frequencies = defaultdict(int)
    optimal_program = ""

    remaining_instructions = len(program)
    for instruction in program:
        frequencies[instruction] += 1

    position = 0
    while remaining_instructions > 0:
        instruction = best_available_instruction(frequencies, waypoint(position))
        optimal_program += instruction
        remaining_instructions -= 1
        frequencies[instruction] -= 1
        position += 1  # We always need to move from at least 1,
        # it prevents instruction=waypoint(position) from returning return 0
        while waypoint(position) != instruction:
            position += 1
    return position


for program, value in test_programs.items():
    print(program, value, solution(program))
    assert solution(program) == value

program = "yrrvrrrrggrrvogvryryvrgryvyoroyrvrygrrooyggvgrgygooyrrgryoryovryryrrrrrggoryoryryrrvvrrogrryrrvrrrrogvgogrgrggyyyoryrrrvroyoyogvrrrrovgogyyrryorovovyrvovroryroyryryvrrvrrryvoyrgyyyrorgyvrogrvrgrvyvyvryrgyvrrygyryvgvvryyvyyvgrgogoryryrvgrogryrogorgrrrrrgoyvryvrororgvrooryrgyyvvooyyvorvrroovoggyyyvrvvyvyrrgrrgrvrvvyyyryygygrrgvrorryvrryyyrrooovgvggroryorgrrogryrvryoggvorgvyyryyygoorvooryorgryrryvrogyorrryvgvrvvyyryyygvyvoorrgvrgyyryryyrvorovryryvrrvryrryrggryvryorvrvoyogggovyvyrrryrggyyryygvvyoyorgyvrvvyrggygrrvygrggryyoyygvoyyorryrrggovoryorvgyggyyvororgoyrgyrgovoryvrorrryoygryggorvrroygyorrvrvyrgyyryygggyyryovrgryryrgorygrrygyvvogyvrgvyrgrvyyogrggrovrovrrryrvrgyrrrgrgrvryorgyyrvyyyorvogrryvvryyovogvogggogyoyryryvrgryygrrovvyrogoggrovovryvvyrygvgoogggyovyvrryogrrovroyrgyggggyryyryygvyroyrrrggryvgvyyggyvrrovyvvgyrgrvgrogvryyvvryyoryggvyroggygrgvygorvgryrrgrgrorrvoovyyoyvrrvyyoryrogroggoyyorryroyor"
print(solution(program))  # 5443
