test_programs: dict[str, int] = {
    "roygbv": 11,
    "obbvb": 16,
    "vbgyor": 30,
    "vvvvvv": 35,
}


def waypoint(position):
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


def solution(program: str) -> int:
    position = 0
    while len(program) != 0:
        instruction = program[0]
        program = program[1:]
        position += 1  # We always need to move from at least 1,
        # it prevents instruction=waypoint(position) from returning return 0
        while waypoint(position) != instruction:
            position += 1

    return position


for program, value in test_programs.items():
    print(program, value, solution(program))
    assert solution(program) == value

program = "yrrvrrrrggrrvogvryryvrgryvyoroyrvrygrrooyggvgrgygooyrrgryoryovryryrrrrrggoryoryryrrvvrrogrryrrvrrrrogvgogrgrggyyyoryrrrvroyoyogvrrrrovgogyyrryorovovyrvovroryroyryryvrrvrrryvoyrgyyyrorgyvrogrvrgrvyvyvryrgyvrrygyryvgvvryyvyyvgrgogoryryrvgrogryrogorgrrrrrgoyvryvrororgvrooryrgyyvvooyyvorvrroovoggyyyvrvvyvyrrgrrgrvrvvyyyryygygrrgvrorryvrryyyrrooovgvggroryorgrrogryrvryoggvorgvyyryyygoorvooryorgryrryvrogyorrryvgvrvvyyryyygvyvoorrgvrgyyryryyrvorovryryvrrvryrryrggryvryorvrvoyogggovyvyrrryrggyyryygvvyoyorgyvrvvyrggygrrvygrggryyoyygvoyyorryrrggovoryorvgyggyyvororgoyrgyrgovoryvrorrryoygryggorvrroygyorrvrvyrgyyryygggyyryovrgryryrgorygrrygyvvogyvrgvyrgrvyyogrggrovrovrrryrvrgyrrrgrgrvryorgyyrvyyyorvogrryvvryyovogvogggogyoyryryvrgryygrrovvyrogoggrovovryvvyrygvgoogggyovyvrryogrrovroyrgyggggyryyryygvyroyrrrggryvgvyyggyvrrovyvvgyrgrvgrogvryyvvryyoryggvyroggygrgvygorvgryrrgrgrorrvoovyyoyvrrvyyoryrogroggoyyorryroyor"
print(solution(program))  # 3228
