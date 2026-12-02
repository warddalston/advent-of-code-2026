import pathlib

raw_path = pathlib.Path("data/day-2.txt").read_text().strip()
raw_with_start = "r" + raw_path

r, o, y, g, b, v = "r", "o", "y", "g", "b", "v"

waypoints = "roygbv"

calculated_distances = {}


def distance_to_next_waypoint(current_waypoint: str, next_waypoint: str) -> int:
    if (current_waypoint, next_waypoint) not in calculated_distances:
        start_index = (2 * waypoints).index(current_waypoint)
        target_index = (2 * waypoints).index(next_waypoint, start_index + 1)
        calculated_distances[(current_waypoint, next_waypoint)] = (
            target_index - start_index
        )
    return calculated_distances[(current_waypoint, next_waypoint)]


# Part 1
traveled_distance = 0
for i in range(len(raw_with_start) - 1):
    current_waypoint = raw_with_start[i]
    next_waypoint = raw_with_start[i + 1]
    traveled_distance += distance_to_next_waypoint(current_waypoint, next_waypoint)

print(traveled_distance)


# part 2
def sort_order(waypoint: str) -> int:
    return {r: 0, o: 5, y: 4, g: 3, b: 2, v: 1}[waypoint]


optimal_path = "".join(sorted(raw_path, key=sort_order))
optimal_path_with_start = "r" + optimal_path

traveled_distance = 0
for i in range(len(raw_with_start) - 1):
    current_waypoint = optimal_path_with_start[i]
    next_waypoint = optimal_path_with_start[i + 1]
    traveled_distance += distance_to_next_waypoint(current_waypoint, next_waypoint)

print(traveled_distance)
