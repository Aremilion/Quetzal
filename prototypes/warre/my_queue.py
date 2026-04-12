class Link:
    def __init__(self, data, next=None):
        """
        Constructs a Link object
        :param data: contains the data
        :param next: pointer to the next link
        """
        self.data = data
        self.next = next

class MyQueue:
    def __init__(self):
        """
        Initializes an empty queue
        """
        self.front = None
        self.back = None

    def isEmpty(self):
        """
        Checks if the queue is empty
        :return: True if queue is empty, False otherwise
        """
        return self.front is None

    def enqueue(self, data):
        """
        Adds data to the rear of the queue
        :param data: Data to add to the queue
        :pre: data is not None
        :post: If queue was empty, front and back point to new node
        :post: If queue wasn't empty, back is updated to new node
        :return: True if successful, False otherwise
        """
        if data is None:
            print("Error: Cannot enqueue None")
            return False

        old_back = self.back
        new_link = Link(data)

        if self.isEmpty():
            self.front = self.back = new_link
        else:
            self.back.next = new_link
            self.back = new_link

        if self.isEmpty():
            print("Error: Queue empty after enqueue")
            return False
        if self.back != new_link:
            print("Error: Back not updated correctly")
            return False
        if old_back is not None and old_back.next != new_link:
            print("Error: Link not properly set")
            return False
        return True

    def dequeue(self):
        """
        Removes and returns data from the front of the queue
        :pre: not isEmpty()
        :post: If queue becomes empty, back is set to None
        :post: front moves to next node (or None if empty)
        :return: [data, True] if successful, [None, False] if empty
        """
        if self.isEmpty():
            return [None, False]

        old_front = self.front
        returndata = old_front.data
        self.front = old_front.next

        # If queue becomes empty
        if self.front is None:
            self.back = None

        # Post-condition verification
        if not self.isEmpty() and self.front == old_front:
            print("Error: Front not updated")
            return [None, False]
        if old_front.next is not None and self.front != old_front.next:
            print("Error: Invalid front update")
            return [None, False]
        return [returndata, True]

    def getFront(self):
        """
        Returns data from the front without removal
        :return: [data, True] if not empty, [None, False] if empty
        """
        if self.isEmpty():
            return [None, False]
        return [self.front.data, True]

    def __save(self):
        """
        Returns queue contents as a list (front last)
        :return: list of all elements in queue
        """
        size = 0
        current = self.front
        while current is not None:
            size += 1
            current = current.next

        l = [None] * size

        current = self.front
        index = size-1
        while current is not None:
            l[index] = current.data
            current = current.next
            index -= 1
        return l

    def __load(self, data):
        """
        Replaces queue contents with given data
        :param data: Iterable to load (front will be data[-1])
        """
        self.__clear()
        size = 0
        for d in data:
            size += 1

        index = size - 1
        while index >= 0:
            self.enqueue(data[index])
            index -= 1

    def __clear(self):
        """
        Empties the queue
        :post: isEmpty() returns True
        """
        while not self.isEmpty():
            self.dequeue()
        if self.isEmpty():
            return True
        return False