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


sizes += [(m.group(1), m.group(2))
          for m in re.finditer(r'\b(\d+)\s*[x×]\s*(\d+)\b', html)]

print('\nРазмеры изображений (WxH):')
for w, h in sizes:
    print(f'{w}x{h}')


# Задание 3
with open('task3.txt', encoding='utf-8') as f:
    text3 = f.read()

date_re = re.compile(r'\b\d{4}-\d{2}-\d{2}\b')
email_re = re.compile(r'\b[\w.+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+\b')
site_re = re.compile(
    r'\b(?:https?://|www\.)[A-Za-z0-9.-]+\.[A-Za-z]{2,}'
    r'(?:/[A-Za-z0-9._~:/?#@!$&\'()*+,;=%-]*)?\b',
    re.IGNORECASE
)
id_re = re.compile(r'\b\d+\b')
surname_re = re.compile(r'\b[A-Z][a-z]+(?:-[A-Z][a-z]+)?\b')

dates = date_re.findall(text3)
emails = email_re.findall(text3)
sites = site_re.findall(text3)

all_ids = [m.group(0) for m in id_re.finditer(text3)]
years = {d.split('-')[0] for d in dates}
ids = [i for i in all_ids if i not in years]

surnames = surname_re.findall(text3)[:len(ids)]

rows = list(zip(ids, surnames, emails, dates, sites))

with open('result_task3.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, delimiter=';')
    w.writerow(['ID', 'Surname', 'Email', 'Date', 'Site'])
    w.writerows(rows)

print('\nТаблица для task3 сохранена в result_task3.csv')


# Доп. задание 
with open('task_add.txt', encoding='utf-8') as f:
    text_add = f.read()

date_add_re = re.compile(
    r' (?:(\d{1,2}[./-]\d{1,2}[./-]\d{2,4})|(\d{4}[./-]\d{1,2}[./-]\d{1,2}))'
)
email_add_re = re.compile(
    r' (?P<email>[A-Za-z0-9._%+-]+@'   
    r'[a-z0-9-]+'                     
    r'(?:\.[a-z0-9-]+)*'               
    r'\.[a-z]{2,})\b'                  
)
site_add_re = re.compile(
    r' (?P<site>(?:https?://|www\.)'
    r'[A-Za-z0-9.-]+\.[A-Za-z]{2,}'
    r'(?:/[A-Za-z0-9._~:/?#@!$&\'()*+,;=%-]*)?\b)',
    re.IGNORECASE
)

dates_add = [m.group(0).strip() for m in date_add_re.finditer(text_add)]
emails_add = [m.group('email') for m in email_add_re.finditer(text_add)]
sites_add = [m.group('site') for m in site_add_re.finditer(text_add)]

print('\nДоп. задание:')
print('Даты:', dates_add)
print('Email:', emails_add)
print('Сайты:', sites_add)