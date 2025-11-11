import sys

if len(sys.argv) == 2:
    s = sys.argv[1]
else:
    s = ""

if s == s[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")
