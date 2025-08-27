# Write a program to find the character that appears the least number of times (excluding spaces).
# Example: 'mississippi' → 'm' appears once

st = input("Enter a string: ")

min_count = 0
min_char = ''

for ch in st:
    count = 0
    for c in st:
        if c == ch:
            count += 1
    if count > max_count:
        max_count = count
        max_char = ch

print(f"'{max_char}' appears {max_count} times.")