import re
text=input('Введите текст: ')
sentences=re.split(r'(?<=[.?!]) ', text)
for i in range(0,len(sentences)):
    print(sentences[i].strip())
print(f'Предложений в тексте: {i+1}')
