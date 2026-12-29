celsius = [-300, 0, 15, 25, 100]
valid_celsius = filter(lambda c: c >= -273.15, celsius)
fahrenheit = list(map(lambda c: round(c * 1.8 + 32, 1), valid_celsius))

print(fahrenheit)

#2
numbers = [1, 2, 3, 4, 5, 6]
squared = map(lambda x: x**2, numbers)
even_squares = list(filter(lambda x: x % 2 == 0, squared))

print(even_squares)
#3
sentence = "Python чудово підходить для роботи зі списками"
words = sentence.split()
word_lengths = list(map(len, words))

print(word_lengths)
#4
names = ["Neznajka", "Anna", "David", "Mike", "Anna", "Kateryna"]
seen = set()


unique_names = filter(lambda name: not (name in seen or seen.add(name)), names)
full_names = list(map(lambda name: f"{name} Smith", unique_names))
print(full_names)
5