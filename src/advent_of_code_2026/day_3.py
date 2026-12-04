import pathlib

raw_map = pathlib.Path("data/day-3.txt").read_text().splitlines()

# print(f"We have a {len(raw_map[0])} wide and {len(raw_map)} tall map!")
MAP_SIZE = 141


def is_square(
    starting_coordinate: tuple[int, int], distance: int, map: list[str] = raw_map
) -> bool:
    top_left = map[starting_coordinate[0]][starting_coordinate[1]] == "#"
    top_right = map[starting_coordinate[0]][starting_coordinate[1] + distance] == "#"
    bottom_left = map[starting_coordinate[0] + distance][starting_coordinate[1]] == "#"
    bottom_right = (
        map[starting_coordinate[0] + distance][starting_coordinate[1] + distance] == "#"
    )
    return top_left and top_right and bottom_left and bottom_right


# part 1
squares = 0
for i in range(MAP_SIZE - 1):
    for j in range(MAP_SIZE - 1):
        largest_possible_square = min(MAP_SIZE - i - 1, MAP_SIZE - j - 1)
        for k in range(1, largest_possible_square + 1):
            if is_square((i, j), k):
                squares += 1
print(squares)


# part 2
def is_rotated_square(
    starting_coordinate: tuple[int, int],
    distance: int,
    rotation: int,
    map: list[str] = raw_map,
) -> bool:
    top_left_coords = (starting_coordinate[0], starting_coordinate[1] + rotation)

    top_right_coords = (
        starting_coordinate[0] + rotation,
        starting_coordinate[1] + distance,
    )

    bottom_left_coords = (
        starting_coordinate[0] + distance - rotation,
        starting_coordinate[1],
    )
    bottom_right_coords = (
        starting_coordinate[0] + distance,
        starting_coordinate[1] + distance - rotation,
    )

    top_left = map[top_left_coords[0]][top_left_coords[1]] == "#"
    top_right = map[top_right_coords[0]][top_right_coords[1]] == "#"
    bottom_left = map[bottom_left_coords[0]][bottom_left_coords[1]] == "#"
    bottom_right = map[bottom_right_coords[0]][bottom_right_coords[1]] == "#"
    return top_left and top_right and bottom_left and bottom_right


rotated_squares = 0
for i in range(MAP_SIZE - 1):
    for j in range(MAP_SIZE - 1):
        largest_possible_square = min(MAP_SIZE - i - 1, MAP_SIZE - j - 1)
        for k in range(1, largest_possible_square + 1):
            for n in range(k):
                if is_rotated_square(
                    starting_coordinate=(i, j), distance=k, rotation=n
                ):
                    rotated_squares += 1
print(f"Rotated squares: {rotated_squares}")
