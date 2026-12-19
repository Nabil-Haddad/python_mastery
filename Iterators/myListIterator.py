# The iterator class: holds the data and an index

class MyListIterator:
    def __init__(self, lst):
        self.lst = lst
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.lst):
            raise StopIteration
        next = self.lst[self.index]
        self.index += 1
        return next