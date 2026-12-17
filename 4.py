text = input("Введите текст: ")
words = set(text.lower().split())

print("Уникальные слова:", len(words))
print("Длинные слова:", {w for w in words if len(w) > 5})
print("Найдены ключевые слова:", "python" in words or "programming" in words)