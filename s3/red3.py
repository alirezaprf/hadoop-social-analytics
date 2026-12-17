import sys


def add_t(a, b):
    for i, v in enumerate(b):
        a[i] += int(v)
    return a


def print_res(word, counts):
    total = sum(counts)
    if total:
        print(word, *(i / total for i in counts), total, sep='\t')


current_word = None
word = None

for line in sys.stdin:
    line = line.strip()

    word, *counts = line.split('\t')
    counts = list(map(int, counts))

    if current_word == word:
        current_count = add_t(current_count, counts)
    else:
        if current_word:
            print_res(current_word, current_count)
        current_count = counts
        current_word = word

if current_word is not None:
    print_res(current_word, current_count)
