from operator import itemgetter
import sys


def add_t(a, b):
    for i, v in enumerate(b):
        a[i] += int(v)
    return a


def print_res(word, counts):
    print(word, end=" ")

    s = sum(counts)
    for i in counts:
        print((i/s), end=" ")
    print(s)


current_word = None
word = None

for line in sys.stdin:
    line = line.strip()

    word, *counts = line.split(',')
    counts = list(map(int, counts))

    if current_word == word:
        current_count = add_t(current_count, counts)
    else:
        if current_word:
            print_res(current_word, current_count)
        current_count = counts
        current_word = word

if current_word == word:
    print_res(current_word, current_count)
