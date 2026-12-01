with open("Day_one_input.txt","r",encoding="utf-8",) as file:
    input_data = [line.strip() for line in file.readlines()]

frequency_count = {}
for ID_num in input_data:
    if ID_num in frequency_count:
        frequency_count[ID_num] = frequency_count[ID_num] + 1
    else:
        frequency_count[ID_num] = 1

sorted_freq_count_dec = dict(sorted(frequency_count.items(), key=lambda item: item[1], reverse=True))
sorted_freq_count_asce = dict(sorted(frequency_count.items(), key=lambda item: item[1]))
sorted_freq_count_asce.pop(next(iter(sorted_freq_count_asce)))

top_three_IDs = list(sorted_freq_count_dec.keys())[:3]
solution_A = int(top_three_IDs[0]) * int(top_three_IDs[1]) * int(top_three_IDs[2])
print(solution_A)

bottom_three_IDs = list(sorted_freq_count_asce.keys())[:3]
solution_B = int(bottom_three_IDs[0]) * int(bottom_three_IDs[1]) * int(bottom_three_IDs[2])
print(solution_B)