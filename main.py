#3
alphabet = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
files = ["a1.txt", "a2.txt"]
for name in files:
    text = open(name, encoding="utf-8").read().lower()
    clean_text = ""
    for ch in text:
        if ch in alphabet:
            clean_text += ch
    pairs = {}
    for i in range(len(clean_text) - 1):
        p = clean_text[i:i + 2]
        pairs[p] = pairs.get(p, 0) + 1
    best = ""
    best_count = 0
    for p in pairs:
        if pairs[p] > best_count:
            best = p
            best_count = pairs[p]
    print(name, best, best_count / (len(clean_text) - 1))

