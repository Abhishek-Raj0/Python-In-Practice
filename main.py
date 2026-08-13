text = input()
# Count word frequencies and print each in first-seen order
counts = {}
for word in text.split():
  counts[word] = counts.get(word, 0) + 1
for word, count in counts.items():
    print(word, count)