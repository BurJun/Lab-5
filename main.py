import re
import csv

# Задание 1
with open('task1-en.txt', encoding='utf-8') as f:
    text1 = f.read()

# все слова, заканч. на букву "e"
words_end_e = re.findall(r'\b\w*e\b', text1)
print('Слова на "e":')
print(words_end_e)

# все числа в круглых скобках
nums_in_brackets = re.findall(r'\((\d+(?:[.,]\d+)*)\)', text1)
print('\nЧисла в скобках:')
print(nums_in_brackets)


# Задание 2
# Все размеры изображений в task2.html
with open('task2.html', encoding='utf-8') as f:
    html = f.read()

sizes = []

# вариант 1: width/height атрибуты
pattern_attrs = re.compile(
    r'<img[^>]*?(?:'
    r'width\s*=\s*["\']?(\d+)[^>]*?height\s*=\s*["\']?(\d+)'
    r'|height\s*=\s*["\']?(\d+)[^>]*?width\s*=\s*["\']?(\d+)'
    r')',
    re.IGNORECASE
)

for m in pattern_attrs.finditer(html):
    if m.group(1) and m.group(2):
        w, h = m.group(1), m.group(2)
    else:
        w, h = m.group(4), m.group(3)
    sizes.append((w, h))

# вариант 2: форматы типа "640x480" в тексте/атрибутах
sizes += [(m.group(1), m.group(2))
          for m in re.finditer(r'\b(\d+)\s*[x×]\s*(\d+)\b', html)]

print('\nРазмеры изображений (WxH):')
for w, h in sizes:
    print(f'{w}x{h}')


# Задание 3
# task3.txt -> нормальный csv: ID, фамилия, email, дата, сайт
email_re = re.compile(r'\b[\w\.-]+@[\w\.-]+\.\w+\b')
site_re = re.compile(r'\bhttps?://[^\s,;]+|\bwww\.[^\s,;]+', re.IGNORECASE)
date_re = re.compile(r'\b\d{1,2}[./-]\d{1,2}[./-]\d{2,4}\b')
id_re = re.compile(r'\b\d+\b')

rows = []

with open('task3.txt', encoding='utf-8') as f:
    for line in f:
        if not line.strip():
            continue

        line_work = line

        email_m = email_re.search(line_work)
        email = email_m.group(0) if email_m else ''
        if email:
            line_work = line_work.replace(email, '')

        site_m = site_re.search(line_work)
        site = site_m.group(0) if site_m else ''
        if site:
            line_work = line_work.replace(site, '')

        date_m = date_re.search(line_work)
        date = date_m.group(0) if date_m else ''
        if date:
            line_work = line_work.replace(date, '')

        id_m = id_re.search(line_work)
        id_ = id_m.group(0) if id_m else ''
        if id_:
            line_work = line_work.replace(id_, '')

        surname = line_work.strip(' ,;|\n\t')

        rows.append([id_, surname, email, date, site])

with open('result_task3.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, delimiter=';')
    w.writerow(['ID', 'Surname', 'Email', 'Date', 'Site'])
    w.writerows(rows)

print('\nТаблица для task3 сохранена в result_task3.csv')


# Доп. задание 
with open('task_add.txt', encoding='utf-8') as f:
    text_add = f.read()

# дата после пробела, разные разделители и порядки
date_add_re = re.compile(
    r' (?:(\d{1,2}[./-]\d{1,2}[./-]\d{2,4})|(\d{4}[./-]\d{1,2}[./-]\d{1,2}))'
)
email_add_re = re.compile(r' [\w\.-]+@[\w\.-]+\.\w+\b')
site_add_re = re.compile(r' (https?://[^\s]+|www\.[^\s]+)', re.IGNORECASE)

dates_add = [m.group(0).strip() for m in date_add_re.finditer(text_add)]
emails_add = [m.group(0).strip() for m in email_add_re.finditer(text_add)]
sites_add = [m.group(0).strip() for m in site_add_re.finditer(text_add)]

print('\nДоп. задание:')
print('Даты:', dates_add)
print('Email:', emails_add)
print('Сайты:', sites_add)