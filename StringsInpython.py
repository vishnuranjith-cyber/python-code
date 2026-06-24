name = input()
mid = len(name)//2

firstHalf=name[:mid]
secondHalf=name[mid: ]

revFirstHalf=firstHalf[::-1]
revSecondHalf=secondHalf[::-1]

result=revFirstHalf+revSecondHalf

print(result)