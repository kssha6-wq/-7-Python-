symbols = int(input('Введите количество символов: '))
if symbols < 100:
    print('Короткая заметка')
elif symbols <= 500:
    print('Абзац')
else:
    print('Большой фрагмент')