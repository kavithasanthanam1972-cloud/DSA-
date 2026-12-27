## BASICS of python (STRING HANDLING)


s="hi there i am learning python"

#string length 

print("Length of the string:", len(s))

#indexing

print("First character:", s[27])
print("Last character:", s[-12])

#slicing

print("Substring from index 3 to 10:", s[3:11])
print("Substring from index 5 to end:", s[5:])
print("Substring from start to index 10:", s[:11])
print("Substring from index 3 to 10 with step 2:", s[3:11:2])
print("Substring from index 10 to 3 (reverse):", s[10:2:-1])


# traversal

print("Traversing the string:")
for ch in s:
    print(ch)

# string methods


print("Uppercase:", s.upper())
print("Lowercase:", s.lower())  


#reverse of string 

print("Reversed string:", s[::-1])



# functions 

print("count of 'i':", s.count('i'))
print("index of 'i':", s.find('i'))     
print("index of 'i' after index 5:", s.find('i', 5))
print("replacing 'i' with 'I':", s.replace('i', 'I'))
print("splitting the string:", s.split())
print("starts with 'hi':", s.startswith('hi'))
print("ends with 'python':", s.endswith('python'))
print("is alpha", s.isalpha())
print("is digit", s.isdigit())


#concatenation

s = "J" + s[1:]

print(s)

s = "hello there "

print(s[0:3])  # PYT
print(s[2:5])  # THO
print(s[:4])   # PYTH
print(s[3:])   # HON


# given problem 

s = "hello world"

print(s[0])                 # first character
print(s[-1])                # last character
print(s[0:5])               # slicing
print(s.upper())            # convert to uppercase
print(s.lower())            # convert to lowercase
print(s.replace("world", "python"))
print(len(s))

# Loop through characters
for ch in s:
    print(ch, end=" ")
print()

## palindrome check

def is_palindrome(s):
    s = s.lower()               # ignore case
    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

print(is_palindrome("madam"))     # True
print(is_palindrome("hello"))     # False
print(is_palindrome("Racecar"))   # True


# palindrome example 2 


def is_palindrome(s):
    s = s.lower()

    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False

        left += 1
        right -= 1

    return True


print(is_palindrome("A man a plan a canal Panama"))  
print(is_palindrome("Hello"))


# example 3

def is_palindrome(s):
    left = 0
    right = len(s) - 1

    while left < right:

        while left < right and not s[left].isalnum():
            left += 1

        while left < right and not s[right].isalnum():
            right -= 1

        if s[left].lower() != s[right].lower():
            return False

        left += 1
        right -= 1

    return True


print(is_palindrome("A man, a plan, a canal: Panama"))
print(is_palindrome("race a car"))