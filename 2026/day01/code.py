from pathlib import Path

path = Path(__file__).parent / ".." / ".." / "inputs" / "2026" / "day01.txt"
id_frequencies = {}

with open(path) as f:
    lines = f.readlines()
    for line in lines:
        number = int(line.strip())
        id_frequencies[number] = id_frequencies.get(number, 0) + 1

reverse_sorted_frequencies = sorted(id_frequencies.items(), key=lambda x: x[1], reverse=True)
sorted_frequencies = sorted(id_frequencies.items(), key=lambda x: x[1])

least_common_ans = 1
for number, frequency in sorted_frequencies[:3]:
    least_common_ans *= number

print(least_common_ans)
    