from pathlib import Path

mostCommon = {}

with open(Path(__file__).parent / "input.txt", "r", encoding="utf-8") as file:
    for line in file:
        num = line.replace('\n','')
        mostCommon[num] =  mostCommon.get(num, 0) + 1

top3_nums = sorted(mostCommon, key=mostCommon.get, reverse=True)[-3:]

print(int(top3_nums[0]) *int(top3_nums[1]) * int(top3_nums[2]))
