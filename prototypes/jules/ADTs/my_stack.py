"""
MyStack
naam:stack
inputparrameters: max_size,maximum grootte van de stack
outputparrameters: de huidige grootte van de stack (size)
                   één of meerder elementen van de stack(alle andere output)
Precondities:
- max_size > 0 bij het maken van de stack
- push() enkel gebruiken als de stack niet vol is
- pop() en peek() enkel gebruiken als de stack niet leeg is

Postcondities:
- push(item): item staat bovenaan, grootte +1
- pop(): bovenste item wordt verwijderd, grootte -1
- save(): lijst van onder → boven wordt teruggegeven
"""
class MyStack:

    def __init__(self, max_size):
        self.arr = [None] * max_size
        self.max_size = max_size
        self.size = 0

    def isEmpty(self):
        return self.size == 0

    def isFull(self):
        return self.size == self.max_size
#allemaal logisch tot hier
    def push(self, item):
        if self.isFull():
            return False
        self.arr[self.size] = item #zet item op hoogste plek
        self.size += 1 #verhoog nr 1ste lege plek
        return True

    def pop(self):
        if self.isEmpty():
            return (None, False)
        self.size -= 1
        item = self.arr[self.size]  #zelfde mr omgekeerd
        self.arr[self.size] = None   #pannekoek van de stapel halen, plek leegmaken
        return (item, True)

    def getTop(self):
        if self.isEmpty():
            return (None, False)
        return (self.arr[self.size - 1], True)  #geef boveste pannekoek

    def save(self):
        return self.arr[:self.size]

    def load(self, lst):
        self.arr = lst[:]
        self.size = len(lst)
        self.max_size = len(lst)