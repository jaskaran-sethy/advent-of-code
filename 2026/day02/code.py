from pathlib import Path

waypoint_pattern = "roygbv"

position_map = {waypoint: index for index, waypoint in enumerate(waypoint_pattern)}

distance_map = {}

for waypoint1 in waypoint_pattern:
    distance_map[waypoint1] = {}
    for waypoint2 in waypoint_pattern:
        if (position_map[waypoint2] > position_map[waypoint1]):
            distance = abs(position_map[waypoint1] - position_map[waypoint2])
        else:
            distance = position_map[waypoint2] + len(waypoint_pattern) - position_map[waypoint1]
        distance_map[waypoint1][waypoint2] = distance
    distance_map[waypoint1] = dict(sorted(distance_map[waypoint1].items(), key=lambda x: x[1], reverse=True))

def execute_instructions(instructions):
    current_position = "r"
    total_distance = 0

    for instruction in instructions:
        next_position = instruction
        total_distance += distance_map[current_position][next_position]
        current_position = next_position
    return total_distance

def greedy_execute_instructions(instructions):
    instruction_frequency = {}
    for instruction in instructions:
        instruction_frequency[instruction] = instruction_frequency.get(instruction, 0) + 1
    current_position = "r"
    total_distance = 0
    remaining = len(instructions)
    while remaining:
        for best_choice in distance_map[current_position]:
            if best_choice not in instruction_frequency or instruction_frequency[best_choice] == 0:

                continue
            total_distance += distance_map[current_position][best_choice]
            current_position = best_choice[0]
            instruction_frequency[best_choice] -= 1
            remaining -= 1
            break

    return total_distance

with open(Path(__file__).parent / ".." / ".." / "inputs" / "2026" / "day02.txt") as f:
    instructions = f.read().strip()

print(execute_instructions(instructions))
print(greedy_execute_instructions(instructions))