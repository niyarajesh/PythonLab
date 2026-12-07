import pal

s = input("Enter a string: ")

longest = ""

for i in range(len(s)):
    for j in range(i + 1, len(s) + 1):
        sub = s[i:j]

        if pal.is_palindrome(sub):
            if len(sub) > len(longest):
                longest = sub

print("Longest Palindromic Substring:", longest)
