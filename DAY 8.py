
## first_non_repeating
def first_non_repeating_char(s):
    freq = {}

    # Count frequency of each character
    for ch in s:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1

    # Find the first character with frequency 1
    for ch in s:
        if freq[ch] == 1:
            return ch

    return None


print(first_non_repeating_char("swiss"))        # w
print(first_non_repeating_char("programming"))  # p
print(first_non_repeating_char("aabbcc"))       # None



## example 


def first_non_repeating(s):
    freq = {}

    # First pass: Count character frequency
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    # Second pass: Find the first character with frequency 1
    for i, ch in enumerate(s):
        if freq[ch] == 1:
            return i

    return -1


s = "swiss"
print(first_non_repeating(s))


## example 2


def first_unique(s):
    freq = {}

    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    for i, ch in enumerate(s):
        if freq[ch] == 1:
            return i

    return -1

## example 3


from collections import OrderedDict

def first_unique(s):
    freq = OrderedDict()

    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    for ch, count in freq.items():
        if count == 1:
            return s.index(ch)

    return -1


## example 4


from collections import Counter

def first_unique(s):
    freq = Counter(s)

    for i, ch in enumerate(s):
        if freq[ch] == 1:
            return i

    return -1



## string rotation 

def rotateString(s, goal):

    if len(s) != len(goal):
        return False

    return goal in (s + s)


## brute force approach

def rotateString(s, goal):

    if len(s) != len(goal):
        return False

    for i in range(len(s)):
        if s == goal:
            return True

        s = s[1:] + s[0]

    return False

