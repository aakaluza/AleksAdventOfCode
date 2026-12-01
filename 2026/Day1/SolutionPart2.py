########################################
#  Advent of Code 2026 Day 1
#  Solution for Part 1
#  Author: Alek Kaluza
########################################
from collections import defaultdict
import math

frequencyMap = defaultdict(int)
leastFrequentElements = []

def analyzeContainer(value):
    global frequencyMap
    frequencyMap[value] += 1

def obtainLeastFrequentElements():
    global frequencyMap
    global leastFrequentElements

    for val, freq in frequencyMap.items():
        if len(leastFrequentElements) == 0:
                leastFrequentElements.append(val)
        else:
            addBack = []
            while len(leastFrequentElements) > 0 and frequencyMap[leastFrequentElements[-1]] > freq:
                addBack.append(leastFrequentElements.pop())
    
            if len(leastFrequentElements) < 3:
                leastFrequentElements.append(val)
                while len(leastFrequentElements) < 3 and len(addBack) > 0:
                    leastFrequentElements.append(addBack.pop())
    
            addBack.clear()

def main():
    with open("puzzleInput.txt", "r") as input:
        for line in input:
            analyzeContainer(int(line))

    with open("solution.txt", "w") as solution:
        global leastFrequentElements
        obtainLeastFrequentElements()
        solution.write(f'Alek\'s Part Two Solution: {math.prod(leastFrequentElements)}')

main()