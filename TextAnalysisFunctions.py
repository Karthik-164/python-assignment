def count_words(text): return len(text.split())
def count_vowels(text): return sum(1 for c in text.lower() if c in "aeiou")
def reverse_text(text): return text[::-1]