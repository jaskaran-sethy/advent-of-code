from pathlib import Path

def find_ideal_prefix(pattern):
    for prefix_length in range(1, len(pattern) + 1):
        prefix = pattern[:prefix_length]
        flag_matched = True
        for i in range(prefix_length, len(pattern), prefix_length):
            corresponding_substring = pattern[i:i + prefix_length]
            for j in range(len(prefix)):
                char1 = prefix[j]
                char2 = corresponding_substring[j] if j < len(corresponding_substring) else None
                if char1 == char2 or char2 == '?':
                    continue
                if not char2:
                    continue
                if char1 == '?':
                    prefix = prefix[:j] + char2 + prefix[j + 1:]
                    continue
                else:
                    flag_matched = False
                    break
        if flag_matched:
            return prefix
    return pattern

best_prefix = find_ideal_prefix("o??v???y")
print(best_prefix)
print(len(best_prefix))

ans = 0

with open(Path(__file__).parent / ".." / ".." / "inputs" / "2026" / "day04.txt") as f:
    for line in f:
        pattern = line.strip()
        if not pattern:
            continue
        ans += len(find_ideal_prefix(pattern))

with open(Path(__file__).parent / ".." / ".." / "inputs" / "2026" / "day04.txt") as f:
    pattern = ""
    for line in f:
        pattern += line.strip()
    print(len(find_ideal_prefix(pattern)))

print(ans)