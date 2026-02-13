"""
MyQueue
naam: queue
inputparameters: max_size, maximum grootte van de queue
outputparameters: de huidige grootte van de queue (size)
                  één of meerdere elementen van de queue (alle andere output)

Precondities:
- max_size > 0 bij het maken van de queue
- enqueue() enkel gebruiken als de queue niet vol is
- dequeue() en getFront() enkel gebruiken als de queue niet leeg is

Postcondities:
- enqueue(item): item wordt achteraan toegevoegd, grootte +1
- dequeue(): front-item wordt verwijderd, grootte -1
- save(): lijst van vooraan → achteraan wordt teruggegeven
"""
class MyQueue:

    def __init__(self,max_size):
        self.arr=[]
        self.max_size=max_size
        self.size=0

    def isEmpty(self):
        return self.size==0

    def isFull(self):
        return self.size==self.max_size
#hetzelfde als de vorige adt
    def enqueue(self,item):
        if self.isFull():
            return False
        self.arr.insert(0,item) #plek 0 is achteraan de rij
        self.size+=1
        return True

    def dequeue(self):
        if self.isEmpty():
            return (None,False)
        item=self.arr.pop() #jeeej ik kan eens pop gebruiken
        self.size-=1
        return (item,True)

    def getFront(self):
        if self.isEmpty():
            return (None,False)
        return (self.arr[-1],True)  #pelk -1 is vooraan de queue

    def save(self):
        return self.arr[:]

    def load(self,lst):
        self.arr=lst[:]
        self.size=len(lst)
        self.max_size=len(lst)

