# Iterators in Python

## What is an iterator?

An **iterator** is an object that returns the items of a collection one at a time and remembers where it is.

Two words are easy to confuse:

| Term     | Meaning                     | Required methods            | Examples                                    |
| -------- | --------------------------- | --------------------------- | ------------------------------------------- |
| Iterable | Something you can loop over | `__iter__`                  | `list`, `str`, `dict`, `MyList`             |
| Iterator | The object doing the loop   | `__next__` and `__iter__`   | `list_iterator`, `MyListIterator`           |

- `__iter__` on an iterable returns an iterator.
- `__iter__` on an iterator returns the iterator itself.
- `__next__` returns the next item, or raises `StopIteration` when there are none left.

Together these rules are called the **iteration protocol**. Python can also loop over an object that has no `__iter__` but has a `__getitem__` accepting indexes 0, 1, 2, and so on.

## Why do we use it?

- **One way to loop over everything.** `for` works the same on lists, strings, files and your own classes.
- **Low memory use.** An iterator can produce items on demand instead of storing them all.
- **Endless or unknown-length data.** Streams and sensor readings can be processed item by item.
- **Separation of roles.** The collection holds the data and the iterator holds the position, so several loops can run over one collection independently.

## How to use it

There are two ways. Both work on an iterable object.

### 1. Calling the dunder methods

```python
numbers = [10, 20, 30]

it = numbers.__iter__()
print(it.__next__())   # 10
print(it.__next__())   # 20
print(it.__next__())   # 30
it.__next__()          # raises StopIteration
```

### 2. Calling the built-in functions `iter()` and `next()`

```python
numbers = [10, 20, 30]

it = iter(numbers)
print(next(it))        # 10
print(next(it))        # 20
print(next(it))        # 30
print(next(it, None))  # None: the default is returned instead of an error
```

**Prefer `iter()` and `next()`.** They are easier to read and they do more:

- `iter()` checks that the result really is an iterator.
- `iter()` also works on objects that only have `__getitem__`.
- `iter(function, sentinel)` calls `function` repeatedly until it returns `sentinel`.
- `next(it, default)` returns `default` when the iterator is exhausted.

Dunder methods are mainly what you **define** in your classes; the built-ins are what you **call**.

### What a `for` loop does

```python
for x in numbers:
    print(x)
```

is roughly equivalent to:

```python
it = iter(numbers)
while True:
    try:
        x = next(it)
    except StopIteration:
        break
    print(x)
```

## The code in this folder

The four files rebuild the protocol by hand.

```text
main.py ──uses──> myList.py ──uses──> myListIterator.py
   └─────uses──> my_iter.py
```

Run the demo with:

```bash
python3 main.py
```

### `myListIterator.py`: the iterator

It was built in three steps:

1. **Store the state.** `__init__` keeps the list and sets `self.index = 0`.
2. **Return itself.** `__iter__` returns `self`, so the iterator can be used in a `for` loop.
3. **Produce items.** `__next__` raises `StopIteration` if the index is past the end. Otherwise it reads the item, moves the index forward and returns the item.

The position must be updated with `self.index += 1`. Writing `index += 1` raises `UnboundLocalError`, because Python treats `index` as a local variable.

Once exhausted, this iterator stays exhausted. To start again, create a new one.

### `myList.py`: the iterable

`MyList(10, 20, 30)` stores its arguments in a list. Its `__iter__` returns a **new** `MyListIterator` on every call. It has no `__next__`, because it holds the data and not the position.

This is why two loops over the same `MyList` do not interfere with each other.

### `my_iter.py`: our own `iter()` and `next()`

This is a simplified model of the built-ins.

`my_iter(obj)` decides what to do in this order:

1. If the sentinel form was requested (`_no_sentinel=False`), return a `_CallableIterator`.
2. If the type of `obj` has `__iter__`, call it and check that the result has `__next__`. If it does not, raise `TypeError`.
3. If the type has `__getitem__`, return a `_GetItemIterator`.
4. Otherwise raise `TypeError`: the object is not iterable.

It looks methods up on `type(obj)` and not on `obj`, as Python does for dunder methods.

Two helper classes support it:

- `_GetItemIterator` reads `obj[0]`, `obj[1]`, and so on, and turns `IndexError` into `StopIteration`.
- `_CallableIterator` calls a function until it returns the sentinel value.

`my_next(it)` calls `type(it).__next__(it)`.

Differences from the real built-ins:

| Real built-in                  | Our version                                   |
| ------------------------------ | --------------------------------------------- |
| `iter(func, sentinel)`         | `my_iter(func, sentinel, _no_sentinel=False)` |
| Checks that `func` is callable | No check                                      |
| `next(it, default)`            | `my_next(it)` has no default                  |

### `main.py`: the demonstration

`my_for(obj, action)` is a `for` loop written with `my_iter` and `my_next`. The script then runs eight cases:

| Case | What it shows                                        |
| ---- | ---------------------------------------------------- |
| 1    | Stepping through `MyList` until `StopIteration`      |
| 2    | The hand-built loop next to a real `for` loop        |
| 3    | Each call to `my_iter` gives an independent iterator |
| 4    | An iterator returns itself and keeps its position    |
| 5    | `__iter__` returning a non-iterator raises `TypeError` |
| 6    | The `__getitem__` fallback                           |
| 7    | The sentinel form                                    |
| 8    | A non-iterable object raises `TypeError`             |
