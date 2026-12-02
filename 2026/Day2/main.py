from pathlib import Path

path = Path("data.txt").read_text().strip()

TRACK = "roygbv"

##### PART 1
current_pos = 0
total_distance = 0

for target_colour in path:
    target_pos = TRACK.index(target_colour)

    if target_pos == current_pos:
        total_distance += 6

    else:
        if target_pos > current_pos:
            total_distance += target_pos - current_pos
            current_pos = target_pos
        elif target_pos < current_pos:
            total_distance += (target_pos - current_pos) + 6
            current_pos = target_pos

#print(total_distance)



##### Part 2
total_distance = 0
current_pos = 0

letter_counts = {}
for letter in path:
    if letter in letter_counts:
        letter_counts[letter] += 1
    else:
        letter_counts[letter] = 1

for colour in ["r", "v", "b", "g", "y", "o"]:
    count = letter_counts.get(colour, 0)
    if count > 0:
        target_pos = TRACK.index(colour)

        # First jump from current_pos to target_pos
        if target_pos == current_pos:
            total_distance += 6
        elif target_pos > current_pos:
            total_distance += target_pos - current_pos
        else:
            total_distance += (target_pos - current_pos) + 6

        # Remaining copies of this colour all move 6 spaces
        total_distance += (count - 1) * 6
        current_pos = target_pos

print(total_distance)