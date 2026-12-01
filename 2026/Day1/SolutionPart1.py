########################################
#  Advent of Code 2026 Day 1
#  Solution for Part 1
#  Author: Alek Kaluza
########################################
from collections import defaultdict
import math

frequencyMap = defaultdict(int)
mostFrequentElements = []

def analyzeContainer(value):
    global frequencyMap
    frequencyMap[value] += 1

    if len(mostFrequentElements) == 0:
        mostFrequentElements.append(value)
    else:
        addBack = []
        while len(mostFrequentElements) > 0 and frequencyMap[mostFrequentElements[-1]] < frequencyMap[value]:
            addBack.append(mostFrequentElements.pop())

        if len(mostFrequentElements) < 3:
            mostFrequentElements.append(value)
            while len(mostFrequentElements) < 3 and len(addBack) > 0:
                    mostFrequentElements.append(addBack.pop())

        addBack.clear()

def main():
    with open("puzzleInput.txt", "r") as input:
        for line in input:
            analyzeContainer(int(line))

    with open("solution.txt", "w") as solution:
        global mostFrequentElements
        solution.write(f'Alek\'s Part One Solution: {math.prod(mostFrequentElements)}')

main()