with open("Day_two_input.txt","r") as file:
    input_data = file.read().strip()

total_elements = int(len(input_data))
traversal_seq = []

while total_elements > 0:
    traversal_seq.extend("roygbv")
    total_elements -= 1

move_list = []
moved_dist = 0

for letter in input_data:
    counter = 0
    if letter == traversal_seq[moved_dist]:
        moved_dist += 6
        move_list.append(6)
        continue

    for color in traversal_seq[moved_dist + 1 : moved_dist + 7]:
        counter += 1
        if color == letter:
            moved_dist += counter
            move_list.append(counter)
            break

print(moved_dist)
