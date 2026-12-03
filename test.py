from collections import Counter

text="aabbccdd"
result = Counter(text)

print(result)


from collections import Counter
text="aabbccdd"
count = Counter(text)
print("hl")
result = [ch for ch,freq in count.items() if freq ==1]
print(result)
print("hesasgi")

