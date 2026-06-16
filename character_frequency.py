string = input("Enter a string: ")

freq = {}

for ch in string:
    freq[ch] = freq.get(ch, 0) + 1

for key, value in freq.items():
    print(key, ":", value)