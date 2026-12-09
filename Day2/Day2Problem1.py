from pathlib import Path

repeatedChar = "roygbv"
totalDistanceTraveled = 0
numOfIterations = 0
with open(Path(__file__).parent / "input.txt", "r", encoding="utf-8") as file:
    for char in file.read():
        #if char in repeatedChar:
            position = repeatedChar.find(char)
            #print(char, repeatedChar, position)

            if position >= 0 and position <= 5:
                #print('enter:', position)
                totalDistanceTraveled += position +1 
                repeatedChar = repeatedChar[position+1: len(repeatedChar)] + repeatedChar[0:position+1]


            #print('repeated:', repeatedChar)
            
print(totalDistanceTraveled-1)