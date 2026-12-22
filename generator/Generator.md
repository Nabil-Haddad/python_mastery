# Generators in Python

This guide builds on [Iterator.md](../Iterators/Iterator.md). A generator is the easiest way to write an iterator.

## What is a generator?

A **generator function** is a function that contains `yield`. Calling it does not run its body. It returns a **generator object**, which is an iterator.

```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1

g = countdown(3)
print(type(g).__name__)   # generator
print(next(g))            # 3
print(next(g))            # 2
```

Each `next()` runs the body until the next `yield`, hands out that value and **pauses**. The local variables and the position in the code are kept. The next `next()` resumes on the line after the `yield`.

When the function ends, Python raises `StopIteration` for you.

A **generator expression** is the short form, written with parentheses:

```python
squares = (x * x for x in range(4))
```

## Generator or hand-written iterator?

| Hand-written iterator                      | Generator                         |
| ------------------------------------------ | --------------------------------- |
| A class with `__init__`, `__iter__`, `__next__` | A function with `yield`      |
| You store the position yourself (`self.index`) | Python stores it              |
| You raise `StopIteration` yourself         | Raised automatically at the end   |
| More code                                  | Much less code                    |

Both follow the same protocol. A generator object has `__iter__` and `__next__`, and `iter(g) is g`.

## Why do we use it?

- **Less code.** No class and no state variables.
- **Lazy evaluation.** Values are computed only when asked for, so nothing is stored in a big list.
- **Infinite sequences.** `fib()` below never ends, and that is fine because only the values you ask for are computed.
- **Pipelines.** Generators can be chained, and each item flows through one at a time.

## How to use it

### Consume it with `next()` or a `for` loop

```python
g = countdown(2)
print(next(g))        # 2
print(next(g))        # 1
next(g)               # raises StopIteration

for x in countdown(2):
    print(x)          # 2 1
```

### Remember that a generator is used up once

```python
g = (x * x for x in range(4))
print(list(g))        # [0, 1, 4, 9]
print(list(g))        # []
```

To loop again, create a new generator.

### `yield` inside `__iter__`

A class can become iterable by making `__iter__` a generator. Every `iter()` call then returns a **new** generator, so loops do not interfere:

```python
class MyList:
    def __init__(self, *items):
        self.items = list(items)

    def __iter__(self):
        for item in self.items:
            yield item
```

### More features

| Feature         | Example                              | Effect                                              |
| --------------- | ------------------------------------ | --------------------------------------------------- |
| `yield from`    | `yield from other`                   | Passes on every item of another iterable            |
| `return`        | `return "bye"`                       | Ends the generator; the value is `StopIteration.value` |
| `send()`        | `x = yield total` and `g.send(5)`    | Sends a value into the paused generator             |

## The files in this folder

```text
main.py ──uses──> countdownGenerator.py
   └─────uses──> myList.py

fibonacci.py        (standalone)
generator.ipynb     (step-by-step notebook)
```

Run the demo with:

```bash
python3 main.py
```

### `countdownGenerator.py`: a generator and the same thing by hand

It contains two versions of the same countdown.

- `countdown(n)` is the generator: it prints `start`, yields `n` down to 1, then prints `end`.
- `CountdownGenerator(n)` is a simplified imitation as a class. It shows what Python keeps for you:
  - `self.n` is the saved local variable.
  - `self.state` is the saved position in the code.
  - `__next__` resumes on the line after the `yield`, and raises `StopIteration` when done.

The hand-written version returns the same values, but it does not print `start` and `end`, and it has no `send()` or `return` support. It is a model, not a full copy.

### `fibonacci.py`: an infinite generator

`fib()` yields `0, 1, 1, 2, 3, 5, ...` forever, updating `a, b = b, a + b` after each `yield`. The `for` loop at the bottom stops it with `break` once a value is above 50, and prints `0 1 1 2 3 5 8 13 21 34`.

Because the loop is not under `if __name__ == "__main__":`, it also runs when the file is imported.

### `myList.py`: an iterable whose `__iter__` is a generator

This is the same `MyList` as in the Iterators folder, but `__iter__` uses `yield`, so no separate iterator class is needed.

### `main.py`: the demonstration

It runs eight cases:

| Case | What it shows                                                      |
| ---- | ------------------------------------------------------------------ |
| 1    | Calling `countdown(2)` runs nothing; `next()` runs it step by step |
| 2    | The hand-written class gives the same values                       |
| 3    | A generator is an iterator, so it works only once                  |
| 4    | `yield` in `__iter__` gives a new generator for each loop          |
| 5    | An infinite generator, read one value at a time                    |
| 6    | `yield from` chains iterables                                      |
| 7    | `return` ends a generator and its value is in `StopIteration`      |
| 8    | `send()` passes a value into a generator                           |

### `generator.ipynb`: the notebook

It shows generators interactively: a two-value generator (`"CNN"`, `"BBC"`), its generator object, `next()` calls and a `for` loop, then a countdown that uses `yield "start"` and `yield "end"` to show where each pause happens.
