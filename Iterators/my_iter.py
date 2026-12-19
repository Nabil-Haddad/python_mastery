# The public iter() function (simplified)

from myListIterator import MyListIterator

def my_iter(obj, sentinel = None, _no_sentinel = True):
    # in case of a function with multiple abiliy to call
    if not _no_sentinel:
        return _CallableIterator(obj, sentinel)
    cls = type(obj)
    if hasattr(cls , "__iter__"):
        it = cls.__iter__(obj)
        if not hasattr(type(it), "__next__"):
            raise TypeError("iter() returned non-iterator")
        return it
    # in case indexable
    if hasattr(cls, "__getitem__"):
        return _GetItemIterator(obj)
    
    raise TypeError(f"'{cls.__name__}' object is not iterable")



class _GetItemIterator:
    def __init__(self, obj):
        self.obj, self.i = obj, 0
    def __iter__(self):
        return self
    def __next__(self):
        try:
            item = self.obj[self.i]
        except IndexError:
            raise StopIteration
        self.i += 1
        return item


class _CallableIterator:
    def __init__(self, func, sentinel):
        self.func, self.sentinel = func, sentinel
    def __iter__(self):
        return self
    def __next__(self):
        value = self.func()
        if value == self.sentinel:
            raise StopIteration
        return value


# The public next() function
def my_next(it):
    return type(it).__next__(it)