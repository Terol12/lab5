def create_abbreviation(text):
    words = text.split()
    abbreviation = ''

    for word in words:
        if len(word) >= 3:
            abbreviation += word[0]
    return abbreviation.upper()

text=input('Введите текст: ')
result = create_abbreviation(text)
print(f'{text} -> {result}')