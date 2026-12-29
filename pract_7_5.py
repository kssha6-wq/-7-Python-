year = int(input('Введите год: '))
if year == 0:
    print('нет нулевого года')
else:
    if year < 0:
        era = 'до н. э.'
    else:
        era = 'н. э.'
    a = abs(year)
    century = (a - 1) // 100 + 1
    if century >= 20:
        rim = 'XX'
    elif century >= 10:
        rim = 'X'
    else:
        rim = ''
    x1 = century % 10
    if x1 == 9:
        rims = 'IX'
    elif x1 == 8:
        rims = 'VIII'
    elif x1 == 7:
        rims = 'VII'
    elif x1 == 6:
        rims = 'VI'
    elif x1 == 5:
        rims = 'V'
    elif x1 == 4:
        rims = 'IV'
    else:
        rims = 'I' * x1
    text = str(a) + ' год ' + era + ', ' + rim + rims + ' век ' + era
    if year > 0:
        if (year % 4 == 0 and year % 100 > 0) or year % 400 == 0:
            text = text + ', високосный год'
    print(text)