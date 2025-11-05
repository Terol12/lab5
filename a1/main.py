text=input('Ввкдите строку: ')
while (True):
    p1 = text.find(')')
    p2 = text.find('(')
    if(p1==-1 or p2==-1):
        break
    text = text.replace(text[p2:p1 + 1], '')
print(text)