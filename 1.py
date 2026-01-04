from __future__ import print_function

#S = 'Lego is '
#x = 'over '
#y = 'there.'
#L = S + x + y
#print (L)                       # печать 
#print (len(L))                  # !!!подсчет длины строки
#print (list (S))                # !!!показывает буквы отдельно (преобразует в список)
#print (L.find ('th'))           # !!!показывает длину до начала конкретного выражения в скобках
#print (L.replace ('Le', 'IT'))  # !!!поиск и замена
#print (L.split (' '))           # !!!показывает разделенные слова по признаку в скобках
#print (L.upper ())              # !!!выводит все в верхнем регистре
#print (L.lower ())              # выводит все в нижнем регистре
#(dir(S))                        # выводит список всех возможных методов (для показа добавить принт)
# help(L.replace)                 показывает справку по методу
#t = [1, 2, 3]
#t.append (4)                    # !!!добавление объекта в список (в конец списка)
#t.pop (3)                       # !!!удаление объекта из списка
#t.insert (0, '5')               # !!!вставляем объект в список (надо указать номер по списку)
#t.remove (2)                    # !!!удаление объекта из списка 
#print (t)
#f = [[1, 5, 2, 3, 9, 6], [14, 15, 16], [17, 18, 19]]
#f.reverse ()                    # !!!делает список задом наперёд
#print (f)
#ls = [row[0] for row in f]      # достает столбец из матрицы (списка списков)
#print (ls)
#tf = list(range(10))            # !!!генерирует последовательность из целых чисел, начиная с 0 в виде списка
#print (tf)
#ks = list(range(-10, 10, 2))    # !!!генерирует последовательность из целых чисел, начиная c -10 и до 10 (не включительно), с шагом 2)
#print(ks)
#D = {'food': ['bananas'], 'sup': 'pure', 'seldom': 1}
#D ['seldom'] +=1                # !!!добавляет 1 к значению, связанного с ключом 'seldom'
#D['food'].append('Tom')         # !!!к значению ключа food добавляет Tom
#print (D)
#ks = list(D.keys())             # !!!показывает ключи из словаря
#ks.sort()                       # !!!упорядочивает (сортирует) словарь по ключу (по увеличению)
#print (D)
#kf = 'London is the capital of Great Britain'
#print (kf * 2)
#squares = [x ** 2 for x in [1, 5, 2, 3, 9, 6]]      # весь список возводит в степень
#print (squares)
#f = 1, 2, 3, 4, [5, 6], 7                           # кортеж без таких скобок ()
#ks = f [4][1]                                       # вызов вложения из кортежа
#print (ks)
#mp = open ('hello.txt', 'w')                        # !!!создание файла в каталоге в режиме записи ('w')
#mp.write ('Touch me')                               # !!!записать в файл строку символов, хотя в примере было mp.write ('Touch me\n')
#mp.write ('. London is the capital of Great Britain')
#file2 = open ('unidata.txt', 'w', encoding='utf-8') # !!!записать файл, закодировать текст в кодировку UTF-8
#file2.write ('Touch me') 
#print (type (kf))                                   # !!!показывает тип объекта
#if type (squares) == list:                          # !!!проверяет, является ли объект тем определённым типом, который мы указали (в данном случае, списком list)
#    print ('type is list')
# print (2.0 != 2.0)                                  # проверяем неравенство значений
#engineers = {'Tom', 'Hillary', 'Ann', 'Bill'}
#managers = {'Sasha', 'Tom'}
#print ('Tom' in engineers)                            # !проверяет, входит ли человек в множество
#print (engineers & managers)                          # !проверяем, кто есть в обоих множествах (одновременно)
#print (engineers | managers)                          # !объединяет два множества (показывает всех в обоих)
#print (engineers - managers)                          # !выбирает из 1-го тех, кого нет во втором множестве
#print (managers - engineers)                          # !выбирает тех из 2-го, кого нет в 1-ом
#print (managers > engineers)                          # !проверяет надмножество (все инженеры - менеджеры)
#print ({'Tom', 'Hillary'} < engineers)                # !проверяет, входят ли они в множество
#print (engineers ^ managers)                          # !кто есть только в своем множестве
import math
import random
from decimal import Decimal 
from fractions import Fraction 
import sys

#a = 3
#b = 4
#c = [1, 2, 3, 4]
# print (a + 1, a - 1)
# print (b * 3, b / 2)
# print (a % 2, b ** 2)
# print (2 + 4.0, 2.0 ** b)
# print (1 / a)
# print (1 < 2)
#x = 2
#y = 4
#z = 6
# print (x < y < z)
# print (x < y and y > z)
# print (1.1 + 2.2 == 3.3)
# print (1.1 + 2.2)
# print (x // y)
# print (math.floor (2.5))
# print (math.floor (-2.5))
# print (5 // - 2)            
# print (math.pi)                 # показывает число Пи
# print (math.sqrt (144))         # !!!вычисляет квадратный корень
# print (math.sin (45))           # !!!вычисляет синус 45
# print (min (1, 2, 3, 4))        # !!!показывает минимальное число    
# print (max (1, 2, 3, 4))        # показывает максимальное число
# print (pow (2, 4))              # !!!возводит в степень
# print (144 ** 0.5)              # !!!возводит в степень (либо так)
# print (random.random ())        # !!!вызов рандомного числа 
# print (random.randint (1, 10))  # !!!вызов рандомного числа из диапазона
#fs = (['1', '2', '3', '4'])
# print (random.choice (fs))      # !!!выбираем из диапазона, тусует 
# print (0.1 + 0.1 + 0.1 - 0.3)   # будет неправильный результат из-за того, что не хватает битов
# decimal.getcontext().prec = 2   # !!!специально ограничиваем количество цифр после нуля (не получилось, потому что не загружается модуль)
# fs = decimal.Decimal ('100') / decimal.Decimal ('700')
# y = Fraction (2, 3)               # !!!показывает фракцию (дробь)
# print (Fraction.from_float (1.75))  # !!!преобразует из цифры с плавающей точкой в дробь
#tm = set ('abc')
#m = set ('bx')
# print (tm  + m)                     # из одного множества вычитаем другое (вычитаем символы)
# tm.add ('kf')                       # вставка 1 элемента в множество
# tm.update (set (['hello', 'hi']))   # !!!вставка нескольких элементов в множество
#tm.remove ('a')                      # удаление 1 элемента из множества
#print (tm)
#print (type (tm))
#print (round (22/7, 2))              # !!!!округляет число до 2 знаков после запятой
#print (float (5))                    # !!!переделывает целое число в число с плавающей точкой
#print (oct (5))                      # !возвращает строковое представление в восьмиричной форме
#print (hex (5))                      # !возвращает строковое представление в шестнадцатиричной форме
#print (bin (5))                      # !возвращает строковое представление в двоичной форме
#print (int (0x5, 16))                # перевод в целое число из другой формы (16, 8, 2) НЕ РАБОТАЕТ
#print (sys.getrefcount (tm))         # !показывает, сколько ссылок на объект имеется
#kt = 'London is the capital of Great Britain'
#print (kt.find ('capital'))           # ищет текст в строке и показывает длину до его начала
#print (kt.rstrip())                   # должен удалить пробельные символы (НЕ РАБОТАЕТ)
#print (kt.endswith ('tain'))          # !показывает, являтся ли выражение последним в строке
#print (kt.encode ('latin-1'))         # перекодирует в другой формат Юникод
#print (kt.decode ('utf8'))            # декодирует юникод НЕ РАБОТАЕТ
#kt = 'London' 'is' 'the' 'capital' 'of' 'Great' 'Britain'   # конкатенция без символов +
#print (kt)
#km = 'trading is \n the music'         # !!!!!!управляющие последовательности (то есть не символы, а типа абзац, новая строка, и так далее, здесь - новая)
#ky = 'trading is \t the music'         # управляющая последовательность (горизонтальная табуляция, таб)
#print (ky)
#myfile = open (r'C:\Users\as_mishagin\Documents\Python\hello.txt') # чтобы python видел строку не как управляющие последовательности, а ккак строку (добавить r)
#kx = '''1234567890'''
#print (kx[0:10:2])                      # !!!!!показ смещения, начиная с 0 до 10 (не включая), каждый второй
#print (kx[::3])                         # !!!показ смещения с начала и до конца, каждый третий, но здесь идет не с нуля, а с 1-го символа, нельзя счислять второй с нуля
#print (kx[::-3])                        # если хочется смещения с противоположной стороны, но здесь нулевого символа не бывает, сразу идет -1
#print (str(545))                        # показывает, как будет выглядеть число при print
#print (repr(145))
#print (eval('145'))
#print (ord ("h"))                       # !преобразует символ строки в двоичный код
#print (chr (200))                       # !преобразует двоичный код в симвод
#print (bin (13))                        # !преобразование целого числа в строку двоичных цифр
#S = 'spam'
#S = S + 'Spam!'
#S = S[:4] + 'Burger' + S [-1]
#print (S)
#S = 'That is %d %s dead bird' % (1, 'dead')         # выражение форматирования (посмотри на % в выражении и !!! перед скобкой), либо вот так
#F = 'That is {0} {1} bird!' .format (1, 'dead')     # либо вот так (по позициям)
#za = 'This is {0} {1} bird'
#print (za.format (1, 'live'))                        # либо вот так
#zx = 'This is {bird}'
#print (zx.format (bird = 'Sinitsa'))                 # либо так (по ключевым словам)
#zc = 'This {0} {bird}'
#print (zc.format ('is', bird = 'Sinitsa'))            # либо по позициям и ключевым словам
#zv = 'This {} {}'
#print (zv.format ('is', 'Sinitsa'))                    # либо вот так (по относительной позиции)
#print (F)
#k = 'summer'
#print (k.replace ('m', 't', 1))                      # заменяет символ только 1 раз
#kf = ['s', 'u', 'm', 'm', 'e', 'r']
#print (''.join (kf))                                  # преобразовывает список в строку ('' означает, как разделять символы, здесь без пробела)
#mf = 'aaa bbb ccc'
#ks = 'ccc'
#cols = line.split ()
#print (cols)
#print ('aaa' in line)                               # проверяет, есть ли в строке символы
#print (mf.endswith (ks))                            # проверяет, есть ли символы одной строки в другой
#print ('%f,' % 1.234567890)                         # форматирует строку, то есть заменяет %f на то, что есть после второго %, либо в скобках, если 2 и больше,
                                                     # но форматирует именно по типу!!! символ после % обозначает свой тип, например %e - плавающее число
#print ('%(ks)d more %(food)s' % {'ks': 1, 'food': 'spam'}) #форматирование по типу шаблона, когда пишется ключ, а в скобках значение, и он меняет на значение
#reply = '''Hello, %(name)s %(surname)s. It' s %(time)i o' clock''' # замечательный пример (3 строки) шаблона и вывода текста по шаблону с заменой шаблонов из массива
#values = {'name': 'Bob', 'surname': 'Smith', 'time': 1}
#print (reply % values)

#parts = somelist [0], somelist [1], somelist [1:3]
#tk = 'first {0}, second {1}, third {2}' .format (*parts)
#print (tk)

#somelist = list ('SPAM')
#tm = 'first = {0[0]}, third = {0[2]}' .format (somelist) # либо такое: 0 - это номер выражения, а [0] - ссылка на somelist
#tf = 'first = {0}, second = {1}' .format (somelist [0], somelist [-1]) # делаем выражение: {0} - это ссылка на формат в конце строки, а внутри скобки ссылка - somelist
#print (tm)

#parts = somelist [0], somelist [1], somelist [2]
#ko = 'first= {0[1]}' .format (parts) #здесь мы делаем ссылку на parts ({0} означает весь кортеж), а {0[1]} - второй элемент в этом кортеже
#print (ko)

#tf = 'Spam'
#tg = list (tf)
#th = '{0:20} = {0:<10} = {0:>10}' .format (tf) # форматирование (стандартное, по левому краю, по правому краю)
#print (th)
#print ('{:>10}' .format ('spam'))              # можно без номера аргумента (без 0)
#print ('{.platform:>100}' .format (sys))       # пример выравнивания 
#ks = 22/7
#print ('{0:g}, {1:.2f}, {2:09.2f}' .format (ks, ks, ks)) # форматирование цифр
                                                        # 1. первый элемент в формате g 
                                                        # 2. второй элемент в формате f с 2 десятичными цифрами
                                                        # 3. третий элемент в формате f из 9 цифр с нулями впереди и двумя цифрами после нуля
#print ('{0:d}' .format (99999999999999))
#print ('{0:,d}' .format (99999999999999))               # показывает точки для цифр по три (отделяет тысячи)
#print ('{0:.3f}' .format (99999999999999.88888888888888))
#d = dict (name = 'bob', job = 'dev')
#print ('{0[name]} {0[job]}' .format (d))
#print ('{name} {job}' .format (**d))        # надо обязательно добавлять **
#print ('%(name)s %(job)s' %d)               # другим способом
#en = 's,pa,m'
#print (en[2:4])
#print (en.split(',')[1])
#l = [x ** 2 for x in range (5)]
#print (x)
#res = [c * 4 for c in 'SPAM']               # списковое включение
#print (res)
#l = [1, 2, 3]
#l[1:2] = '9'                                # заменили
#print (l)
#ks = [1, 2, 3]
#ks[1:1] = '9'                               # добавление, заменяет пустой срез [1:1] двумя элементами
#print (ks)
#lm = ['bb', 'cсc', 'aa']
#lm.sort ()                                  # сортирует, но как-то странно
#print (lm)
#ts = ['Bb', 'CCC', 'aa', 'hi', 'zero', 'zero']
#ts.sort (key=str.lower, reverse=True)       # сортировка по регистру, по возрастанию, но с реверсом - в обратную сторону
#print (ts)
#lm.pop ()                                   # удаляет последний элемент (1 штуку)
#print (lm)
#lm.reverse ()                               # обращает список в обратную сторону
#lm.append (1)                               # добавляет 1 объект
#lm.pop (1)                                  # удаляет 1 объект 
#print (lm.index ('aa'))
#lm.insert (0, 'Hello')                      # вставка элемента с обозначением положения
#lm.remove ('aa')
#lm.pop (1)                                  # удаляет по позиции
#print (lm)
#ts.append ('twist')
#print (ts)
#print (ts.count ('zero'))                    # подсчитывает количество вхождений
#del ts [1:]                                   # удаляет объекты по месту
#print (ts)
#ts = {'name': {'first': 'Aleks', 'second': 'Troy'}, 'family': 'Smith', 'family1': True}

#print (ts ['name']['second'])        # индексация по ключу
#print ('second' in 'name')           # проверка на вхождение объекта в словарь (присутствия ключа)
#print (ts.keys ())                   # показывает все ключи
#print (ts.values ())                 # показывает все значения
#print (ts.items ())                  # показывает все кортежи (ключ - значение)
#ts.copy ()                           # копирование верхнего уровня
#ts.clear ()                          # очистка (удаление всех элементов)
#print (ts.get ('family'))            # извлекает значение по ключу
#print (ts.pop ('family'))            # удаляет значение по ключу
#print (ts.pop ())                    # удаляет последний объект
#ts ['family'] = 'Morgan'             # замена значения по ключу
#del ts['family']                     # удаление ключа и значения по ключу
#print (len(ts))                      # показывает количество символов словаря
#print (list (ts.keys ()))            # показывает все ключи в виде списка
#ts['family2'] = 'Black'              # добавление элемента
#ts1 = {'family1': 'Smith', 'family2': True}
#ts.update (ts1)                      # объединяет два словаря (если одинаковые ключи, то переписывает их значения на новые)  
#print (ts)
#lf = {'1975': 'Holy',
#'1979': 'Life',
#'1983': "the meaning"}
#year = '1983'
#movie = lf [year]                    # создали запрос из 2 строк, в одном ключ, в другом - ссылка на ключ

#for year in table:                      # тоже самое, что и for year in table.keys () НЕ РАБОТАЕТ
#print (year + '\t' + table[year])
#print (movie)

#movie = lf.keys ()
#for movie in lf:                       # прогон по ключу
#    print (str(movie))
#print (lf['1975'])
#print (list (lf.items ()))
#lf [movie]
#matrix = {}
#matrix[(2, 3, 4)] = 88
#matrix[(7, 8, 9)] = 99 
#matrix[(3, 4, 7)] = 55
#x = 2
#y = 3
#z = 4
#m = 7
#print (matrix[y, z, m])
#print (lf.get('1975'))              # получение значения по ключу
#rec = {}                            # !!!создаем словарь
#rec ['name'] = 'bob'                 # заполняем словарь объектами ключ: значение 
#rec ['surname'] = 'smith'
#rec ['age'] = '1975'
#print (rec)
#kn = dict.fromkeys(['name', 'surname', 'age'], 0)  #!!! классный способ быстрого создания словарей со значением по умолчанию, в данном случае со значением "0"
#print (kn)
#d = dict (name = 'bob', age = 40, surname = ['smith', 'black'])   # словарь в таком виде через =
#d['surname'].remove ('black')                                     # !!!удаление значения из словаря таким способом
#print (d)
#tm = ['name', 'surname', 'age', 'job']
#ks = ['aleks', 'smith', '40', 'policeman']
#fm = list(zip(tm, ks))                       # !!!с помощью zip соединили много ключей и много значений
#print (fm)
#te = dict(zip(tm, ks))                        # создание словаря из результата zip
#print (te)
#bf = ['name', 'surname', 'age']
#rm = {x: x ** 1 for x in [1, 2, 3, 4]}        # создания словаря или
#ko = {es: b * 1 for es in bf}                 # !!! такое созданиe словаря
#print (ko)
#mh = dict.fromkeys (bf)                     # создание словаря из списка, значение по умолчанию 0
#print (mh)
#th = {k: None for k in 'spam'}              # создание словаря из ключей из букв слова
#print (th)
#d = dict(a=1, b=2, c=3)
#k = d.keys ()                   
#print (list (k))                            # ключи в виде списка
#v= d.values ()
#print (v)
#print (d.items())
#print (list(d.items ()))
#for k in d.keys ():                 #итерация
#    print (k)
#for key in d:                       # либо так без ключа
#    print (key)
#D = {'b': 2, 'c': 3, 'a': 1}
#Ks = D.keys ()
#for k in Ks:
#    print (k, D[k])
#Ks.sort ()
#for k in Ks:
#    print (k, D[k])
#Ks = D.keys ()
#for k in sorted (Ks):           # построение вертикального списка ключ значение (например, "а 1")
#    print (k, D[k])
#Ks = {'b': 2, 'c': 3, 'a': 1}
#Ks = list (Ks)
#for k in Ks: print(k, Ks[k])            
#print (Ks)
#if 'c' in Ks:
#    print ('present', Ks['c'])          # легко (просто просматривает условие и печатает)
#t = ('a', 'b', 'c')
#tmp = list (t)
#T = tuple (tmp)                         # создание кортежа из списка
#print (T)
#m = ('x', 'y', 'z')
#bob = ('bob', 40.5, ['dev', 'mgr'])     # кортеж
#bb = dict (name='bob', age=40.5, jobs=['dev', 'mgr'])   # словарь
#print (bb ['age'], bb['jobs'] [0])          # доступ по позиции
#print (bob[2])
#print (tuple (bb.values ()))                   # преобразуем кортеж в словарь
#print (list(bb.items ()))                      # преобразование элементов в список кортежей

from collections import namedtuple
#Lf = namedtuple ('Rec', ['name', 'age', 'jobs'])   # создание производного класса
#bob = Lf ('Bob', age=40.5, jobs=['dev', 'mgr'])    # запись в виде именованного кортежа
#print (bob)

#tt = namedtuple ('Mrd', ['name', 'surname', 'age', 'work'])         # создаем производный класс, просто без типа (по сути, кортеж)
                                                                     # с именем Mrd и ключами в скобках
#information = tt ('Susan', 'Ivanov', 40, 'tinker')                  # так как кортеж неизменяемый, то создаем новый элемент information
                                                                     # с ключами и названием из tt и значениями ключей в скобках
#print (information)
#print (information[0]), print (information.age)                 # доступ по позиции и по атрибуту (ключу)
#o = information._asdict ()                                      # превращение в словарь из кортежа, а точнее возвращает подлинный словарь
#print (o['surname']), print (o['work'])

# можно так создать кортеж и ключи к нему:
#bob = Rec ('Jim', 'fourty', 'tailor')                      # присваивание кортежей
#name, age, job = bob                                       # НЕ РАБОТАЕТ
#name, job
#for x in information:                                       # итерационный контекст (показывает ключи)
#    print (information)
#output = open (r'C:\Users\as_mishagin\Documents\Python\first.py', 'w')  # создание файла
#input = open ('first.py', 'r')                                          # создает входной файл
#open ('first.py', encoding = 'latin-1')                                 # текстовые файлы в Unicode

#output = open (r'C:\Users\as_mishagin\Documents\Python\apple.txt', 'w') # создали текстовый файл в директории
#tx = open ('apple.txt', 'w')                                          # открыли файл с параметром записи (w - write)
#tx.write ('Hello \n')                                                 # записали hello в файл, \n означает абзац
#tx.write ('Buy \n Goodbye')
#tf = open ('apple.txt').read ()         # чтение файла
#open (tf)
#for line in open ('apple.txt'):             # НЕ РАБОТАЕТ
#    print (line, end='')

#X, Y, Z = 43, 44, 45
#S = 'Spam'
#D = {'a': 1, 'b': 2}
#L = [1, 2, 3]
#F = open ('datafile.txt', 'w')                  # создание выходного текстового файла
#F.write (S + '\n')
#F.write('%s, %s, %s\n' % (X, Y, Z))             # преобразование чисел в строки (запись данных в файл)
#F.write (str(L) + '$' + str (D) + '\n')         # преобразование и разделение между объектами (L и D) посредством $
#F.close ()                                      # надо обязательно закрыть файл, происходит как раз запись данных
#chars = open ('datafile.txt').read ()           # показ содержимого файла
#print (chars)
#F = open ('datafile.txt', 'w')                  # повторное открытие файла
#F.write ('43, 44, 45')
#line = F.readline ()                            # чтение одной строки НЕ РАБОТАЕТ
#line.rstrip ()                                  # удаление символа конца строки НЕ РАБОТАЕТ
#parts = line.split (',')                        # разбиение (разбор) по запятым НЕ РАБОТАЕТ

#rec = {'job': ['dev', 'mgr'], 'name': {'last': 'Smith', 'first': 'Bob'}, 'age': 40.5}
#import json
#S = json.dumps(rec)                                             # забрать данные из строки
#print (S)
#o = json.loads (S)
#print (o == rec)
#json.dump (rec, fp=open ('textjson.txt', 'w'), indent=4)        # сделать json файлом и записать файл
#print (open ('textjson.txt').read ())                           # прочитать json данные из файла
#p = json.load(open('textjson.txt'))                             # сделать из json данных опять данные
#print (p)

#import csv
#rdr = csv.reader (open('csvdata.txt'))                  # данные из csv файла
#for row in rdr:
#    print (row)

#F = open ('data.bin', 'wb')
#import struct
#data = struct.pack ('>i4sh', 7, b'spam', 8)         # преобразование в двоичную запись
#print (data)
#F.write (data)
#F.close ()

#import struct
#F = open ('data.bin', 'rb')                 # открытие двоичного файла
#data = F.read ()
#print (data)
#values = struct.unpack ('>i4sh', data)      # преобразование в объекты python 
#print (values)

#t1 = [1, 2, 3]
#t2 = [1, 2, 3]
#print (t1 == t2, t1 is t2)              # эквивалентны? тот же самый объект?

#l1 = [1, ('a', 3)]
#l2 = [1, ('a', 2)]
#print (l1 < l2, l1 == l2, l1 > l2)      # либо так
#L = [None] * 100                         # !!! создает объект из 100 элементов, по-умолчанию его заполняют объектами None, а потом уже будут менять
#print (bool (1))                        # проверяет булевское значение выражение (проще говоря, пустой всегда будет False, а с чем-то - True)
#t1 = [1, 2, 3]
#Y = [list (t1) for i in range (4)]          # повторяет запрос 4 раза
#print (Y)

#s = ['1', '2']
#print (s[:])                                # !!! копирует выражение
#print (s[:0])                               # !!! пустое выражение

#q = [0, 1, 2, 3]
#print (q[-1000:100])                        # ? почему-то сделает копию объекта
#print (q[3:1])                              # выдаст пустое выражение
#q [2:3] = []                                # !!!по сути удаляет объект
#del q[1:]                                   # удаление объекта
#q[1:2] = 1                                   # показывает ошибку ???  
#print (q)       

#d = {1: 'a', 2: 'b', 3: 'c'}
#print (d['4'])                               # при попытке индексации по несуществующему ключу выдаёт ошибку
#d ['d'] = 'spam'                             # добавляет ключ со значением
#print (d)
#t = ['hi', 'buy']
#l = 'hello'
#t.append ('ks')         # append работает для списков, но не для словарей
#print (t)

#s = 'spam'
#td = s [0] [0] [0] [0] [0]      # в результате нарезания будет s
#print (td)

#ks = open ('myfile.txt', 'w')  # создание файла
#ks.write ('hello world')       # Запись текста в файл
#ks.close ()
#tf = open ('myfile.txt'). read () # чтение файла
#print (tf)

'''while True:                                         # первый образец работающего кода
    reply = input ('Enter text:')
    if reply == 'stop': break
    print (int(reply) ** 2)
print ('Bye')'''

'''while True:
    reply = input ('Enter text:')
    if reply == 'stop':
        break
    elif not reply.isdigit ():
        print ('You have entered not digits')
    else:
        print (int (reply))
print ('Bye')'''

'''while True:
    reply = input ('Enter text:')
    if reply == 'stop': break
    try:
        num = int (reply)
    except:
        print ('Bad' * 8)
    else:
        print (num ** 2)
print ('Bye')'''

'''while True:
    reply = input ('Enter text:')
    if reply == 'stop':
        break
    elif not reply.isdigit ():
        print ('You have entered not digits')
    else:
        num = int (reply)
        if num < 20:
            print ('You have entered too small digit')
        else:
            print (int (reply))
print ('Bye')'''

'''while True:
    reply = input ('Enter text:')
    if reply == 'stop': break
    try:
        print (int (reply) ** 2)
    except:
        print ('Bad' * 8)
print ('Buy')'''

#a, b, c, d = 'spam'        # каждой букве слева будет присвоено по букве справа
#print (d)

#a, *b = 'spam'              # a присвоено s, b присвоено ['p', 'a', 'm']
#print (a)
#print (b)

#spam = ham = 'lunch'        # обоим именам слева будет присвоено значение справа ('lunch')
#print (spam)
#print (ham)

'''seq = [1, 2, 3, 4]
a, b, c, d = seq
print (a)'''

'''L = [1, 2, 3, 4]
while L:
    front, *L = L
    print (front, L)'''

'''s = 'spam'
s += 'SPAM'             # по сути выполняется конкатенция значений
print (s)'''

#x = 'hello'
#y = 'spam'
#print (x, y, sep = '')           # sep убирает разделитель между объектами, который присутствует по умолчанию при принте
#print (x, y, sep = '-')          # либо можно сделать разделитель 
#print (x, y, end = '...\n\n')          # а так мы убираем символ конца строки, выводимый принт по умолчанию, и сделать другим (после =)
#print (list (range (100)), y * 5, sep = ';', end = '...', file = open ('result.txt', 'w'))
#print (open ('result.txt'). read ())

#print ('hello, world')                    # можно так

#import sys
#sys.stdout.write ('hello, world\n')       # а можно так

#x = 'hello'
#y = 'spam'
#log = open ('2.txt', 'a')
#print (x, y, file = log)                    # вывод в объект, подобный файлу
#print (x, y)
#log.close ()

'''x = 'killer rabbit'
if x == 'roger':
    print ('shave and clear')
elif x == 'bugs':
    print ('what s up doc')
else: 
    print ('run away. run away')'''

'''s = """aa
bb
cc"""
print (s)'''

#a = 't' if 'spam' else z
#print (a)

#l = [1, 2, 0, '', 'spam', []]
#print (list (filter (bool, l)))     фильтрует, показывает только те, которые не равны нулю, а которые равны (0, '', []) отсеивает
#print (any (l), all (l))             any, all - показывают, если ли среди значений ненулевые объекты (), any показывает, есть ли хоть какие-то true, all - есть ли все true

'''x = 'spam'
while x:
    print (x, end= ' ')
    x = x [1:]'''

'''a = 0; b = 10; c = 100
while a <= b:
    print (a, 'x', sep= '', end= ' ')
    a += 1
else:
    while a <= c:
        print (a, 'y', sep='', end = ' ')
        a += 1'''

'''x = 10
while x:
    x = x - 1
    if x % 2 != 0: continue         # если при делении на 2 остается остаток не равный 0, тогда начать цикл заново
    print (x, end = ' ')'''

'''x = 10
while x:
    x = x - 1
    if x % 2 == 0:         # если при делении на 2 остается остаток не равный 0, тогда начать цикл заново
        print (x, end = ' ')'''

'''while True:
    name = str (input ('Enter name:'))
    if name == 'stop': break
    age = input ('Enter age:')
    if not age.isdigit ():
        print ('You have entered not digit in your age!')
    else:
        print ('Hello, ', name, '!', ' Your age is ', age, '.', sep = '')'''

'''while True:
    name = str (input ('Enter name:'))
    if name == 'stop': break
    age = input ('Enter age:')
    if age.isdigit ():
        print ('Hello, ', name, '!', ' Your age is ', age, '.', sep = '')
    else:
        print ('You have entered not digit in your age!')'''       

'''y = 6
x = y // 2
while x > 1:
    if y % x == 0:
        print (y, 'has factor', x)
        break
    x -= 1
else:
    print (y, 'is prime')'''

'''sum = 0
for x in range (100):
    sum += x
    print (sum)'''

'''sum = 0
for x in [1, 2, 3, 4]):
    sum = sum + x
    print (sum)'''

'''prod = 1
for item in [1, 2, 3, 4]:
    prod += item
    print (prod)'''

'''s= 'hello'
for x in s:
    print (x, sep='.', end='.')'''

'''s = ('hello', 'hi', 'bye')
for x in s:
    print (x, sep='', end=', ')'''

'''t = [(1, 2), (3, 4), (5, 6)]
for (a, b) in t:
    print (a, b)'''

'''d = {'a': 1, 'b': 2, 'c': 3}
for key in d:
    print (key, ':', d[key])'''

'''d = {'a': 1, 'b': 2, 'c': 3}
for (key, value) in d.items ():
    print (key, ':', value)'''

'''d = {'a': 1, 'b': 2, 'c': 3}
for both in d.items ():
    a, b = both
    print (a, ':', b)'''

'''for ((a,b), c) in [((1, 2), 3), ((4, 5), 6)]:
    print (a, b, c)'''

'''for all in [(1, 2, 3, 4), (5, 6, 7, 8)]:
    a, b, c = all[0], all[1:3], all[3]              # нарезание вручную
    print (a, b, c)'''

'''items = ['aaa', 111, (4, 5), 2.01]
tests = [(4, 5), 3.14]
for key in tests:
    for item in items:
        if item == key:
            print (key, 'is founded')
            break
    else:
        print (key, 'bad')'''           # или pass (пропустит)

'''items = ['aaa', 111, (4, 5), 2.01]
tests = [(4, 5), 3.14]
for key in tests:                       # берем key и прогоняем все значения из items
    if key in items:
        print (key, 'good')
    else:
        print (key, 'bad')'''

'''a = 'spam'
b = 'scam'
seq = []
for x in a:
    if x in b:
        seq.append (x)
print (seq)'''

'''file = open ('test.txt')
while True:
    line = file.readline ()         # чтение строка за строкой
    if not line: break              
    print (line.rstrip())           # строка уже содержит \n'''

'''print (list (range (5)))         # !!!от 0 до 4 вкллючительно
print (list (range (2, 5)))         # !!!от 2 до 4 включительно 
print (list (range (0, 10, 2)))     # !!!от 0 до 8, каждые 2'''
#print (list (range (-5, 5)))
#print (list (range (5, -5, -1)))

'''t = (1, 2, 3, 4, 5, 6, 7)
f = ('a', 'b', 'c', 'd', 'e', 'f', 'g')'''

'''s = 'abcdefghijklmno'
for i in range (0, len(s), 2):      # проход по каждому второму списку 
    print (s[i], end = ', ')'''

'''s = 'abcdefghijklmno'
for i in s [::2]:
    print (i, end = ', ')'''

'''L = [1, 2, 3, 4, 5]
for i in range(len(L)):             # прогоняет по позиции, а не по элементу    НЕ РАБОТАЕТ
    len[i]+=1'''                    # print (i) работает

'''L = [1, 2, 3, 4, 5]
i = 0
while i < len(L):
    L[i] +=1
    i+=1
print (L)'''

'''l1 = range(1, 7)
l2 = ('a', 'b', 'c', 'd', 'e', 'f', 'g')        # соединили данные 
for (x, y) in zip (l1, l2):
    print (x, ':', y)'''

'''f = list (map(ord, 'tank'))                     # map применяет вызов функции к каждому элементу в переданном итерируемом объекте
print (f)'''

'''s = 'judo'
k = 0
for x in s:
    print (x, k)
    k += 1'''

'''s = 'spam'
for (k, l) in enumerate (s):                    # функция enumerate сама делает подсчёт
    print (k, l)'''

'''l = [1, 2, 3, 4, 5]
for i in range (len(l)):
    l[i] +=10                                   #значение нулевой позиции + 10...
print (l)'''

'''l = [1, 2, 3, 4, 5]                          # или так
l = [x + 10 for x in l]
print (l)'''

'''[line.upper() for line in open ('1.py')]                     # списковые включения
[line.rstrip().upper () for line in open ('1.py')]              # удаление последнего символа + поднятие в верхний регистр
[line.split() for line in open ('1.py')]                        # разделение по словам
[line.replace ('', '!') for line in open ('1.py')]              # замена символов
['sys' in line, line [:5] in open ('1.py')]'''                  #???

#lines = [line.rstrip () for line in open ('1.py') if line [0] == 'p']   # исключаем строки, начинающиеся на 'p'

'''res = []
for line in open ('1.py'):              # аналогичный способ с большим объёмом кода
    if line[0] == 'p':
        res.append (line.rstrip ())
print (res)'''

#lines = [line.rstrip () for line in open ('1.py') if line.rstrip () [-1].isdigit ()] # проверяет, что последний символ в обрезанной строке - цифра

'''f = r 'c:\books\1.py'
len (open (f).readlines ())         # посчитать количество строк из файла'''

'''f = r 'c:\books\1.py'
len([line for line in open (f) if line.strip () != '']) # не учитывать пустые строки'''

'''[x + y for x in 'abc' for y in 'lmn'] # более сложное списковое включение'''

'''res = []
for x in 'abc':
    for y in 'lmn':                 # можно так более длинным кодом
        res.append (x + y)
print (res)'''

#list (zip (open ('1.py'), open ('2.py')))
#list (filter (bool, open ('1.py')))         # если не пустой, тогда true

#a, b, c, d = open ('1.py')          # присваивание последовательностей

'''l = [11, 12, 13, 14]
l [1:3] = open ('1.py')''' # присваивание срезов

'''l = [11]
l.extend (open('1.py'))'''

#{line for line in open ('1.py') if line == 'p'}

#{ix: line for (ix, line) in enumerate (open ('1.py')) if line [0] == 'p'} # если первый символ p

#list (line.upper () for line in open ('1.py'))

'''def f (a, b, c, d):
    print (a, b, c, d, sep = ':')               # пример функции
f(1, 2, 3, 4)'''

'''x = (1, 2)
y = (3, 4)
list (zip (x, y))                       # сжатие кортежей в [(1, 3), (2, 4)] по вертикали!!!

a, b = zip (*zip (x, y))                # развёртывание сжатых кортежей 
print (a)                               # получается (1, 2)'''

'''z = zip ((1, 2, 3), (10, 20, 30))
for pair in z:
    print (pair)'''                        # покажет такие (1, 10), (2, 20), (3, 30), только в столбик каждое выражение в скобках

list (filter (bool, ['spam', '', 'ni']))        # фильтр bool (то есть пусто или не пусто)
[x for x in ['spam', '', 'ni'] if bool (x)]     # либо фильтр пишется так
[x for x in ['spam', '', 'ni'] if x]            # либо так'''

'''d = dict (a = 1, b = 2, c = 3)
for (k, v) in d.items ():
    print (k, v, end = ' ')'''                     # покажет "a 1 b 2 c 3"

'''d = dict (a = 1, b = 2, c = 3)
for k in sorted (d.keys ()):                          # проход по ключам
    print (k, d[k], end = ' ')'''                     # покажет "a 1 b 2 c 3"

'''d = dict (a = 1, b = 2, c = 3)
for k in sorted (d):                                  # проход по всему словарю
    print (k, d[k], end = ' ')'''                     # покажет "a 1 b 2 c 3"

#import sys
#dir (sys)

#len ([x for x in dir (sys) if not x.startswith ('_')])
#len ([x for x in dir (sys) if not x[0] == '_'])

#tf = len (dir ([])), len ([x for x in dir ([]) if not x.startswith ('_')])      # покажет (48, 11) атрибутов
#print (tf)

'''tf = len (dir ('')), len ([x for x in dir ([]) if not x.startswith ('_')])      # покажет (81, 11)
print (tf)'''

'''import docstrings
print (docstrings._doc_)'''             # для извлечения строки документации метода из класса внутри модуля, надо просто указать 

#print (docstrings.square._doc_)         # путь к классу: "модуль.класс.метод._doc_"

'''import sys
print (int.__doc__)                     # документация по встроенной функции'''

#help (sys)

#C:\python33\python -m pydoc -b                               # документация, ссылка, открывается браузер НЕ РАБОТАЕТ

'''s = 'abc'
x = 0
for c in s:
    x += ord(c)     # !!!x = x + ord (c)    преобразует в двоичный код, а потом эти цифры суммирует 97 + 98 + 99
print (x)'''

'''s = 'abc'
x = []
for c in s:
    x.append (ord (c))
print (x)'''

'''s = 'abc'
print (list (map (ord, s)))'''

'''s = 'a'
tf = list (map (ord, s))
print (tf)'''

'''s = 'abc'
print ([ord (c) for c in s])'''

'''for i in range (2):
    print ('hello %d\n\a' %i)'''

'''s = {'b': 1, 'a': 2, 'z': 3, 'c': 4}
for c in sorted (s.keys ()):
    print (c)'''

'''s = {'b': 1, 'a': 2, 'z': 3, 'c': 4}
keys = list (s.keys ())
keys.sort ()
for key in keys:
    print (key, ':', s[key])'''

'''L = [1, 2, 4, 8, 16, 32, 64]
X = 5
found = False
i = 0
while not found and i < len (L):
    if 2 ** X == L [i]:
        found = True
    else: 
        i = i + 1
    if found:
        print ('at index', 1)
    else:
        print (X, 'not found')'''

'''L = [1, 2, 4, 8, 16, 32, 64]
x = 5
for p in L:
    if (2 ** x) == p:                                   # прогнать P по списку
        print ((2 ** x), 'is founded', L.index(p))
        break
    else: 
        print (x, 'is not founded')'''

'''L = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]
x = 9
for p in L:
    if (2 ** x) == p:                                   # сам переделал
        print ('2 **', x, '=', 2 ** x)
        break
    else: 
        pass'''

'''L = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]
for p in L:
    for x in range (1, 11):
        if (2 ** x) == p:                                   # сам переделал
            print ('2 **', x, '=', 2 ** x)
            break
        else: 
            pass'''

'''ks = []
tm = input ('Ввод ')
ks.append (tm)
print (ks)'''

'''ks = ['dir', 'str', 'len', 'list', 'append', 'pop', 'input', 'reload', 'remove', 'sort', 'reverse', 'range', 'sum', 'open', 'read', 'type', 'int', 'float', 'index', 'count', 'trunc', 'oct', 'hex', 'bin', 'add', 'frozenset', 'round', 'getrefcount', 'slice', 'repr', 'eval', 'ord', 'chr', 'vars', 'iter', 'map', 'zip', 'enumerate', 'print', 'bool', 'LIFO', 'parts', 'append']
km = sorted (ks)
print (km)'''

'''ks = ['dir', 'str', 'len', 'list', 'append', 'pop', 'input', 'reload', 'remove', 'sort', 'reverse', 'range', 'sum', 'open', 'read', 'type', 'int', 'float', 'index', 'count', 'trunc', 'oct', 'hex', 'bin', 'add', 'frozenset', 'round', 'getrefcount', 'slice', 'repr', 'eval', 'ord', 'chr', 'vars', 'iter', 'map', 'zip', 'enumerate', 'print', 'bool', 'LIFO', 'parts', 'append']
ks.sort ()
print (ks)'''

'''ks = ['dir', 'str', 'len', 'list', 'append', 'pop', 'input', 'reload', 'remove', 'sort', 'reverse', 'range', 'sum', 'open', 'read', 'type', 'int', 'float', 'index', 'count', 'trunc', 'oct', 'hex', 'bin', 'add', 'frozenset', 'round', 'getrefcount', 'slice', 'repr', 'eval', 'ord', 'chr', 'vars', 'iter', 'map', 'zip', 'enumerate', 'print', 'bool', 'LIFO', 'parts', 'append']
for km in sorted (ks):
    print (km)'''                         #!!! в столбик функции будут показываться

'''ks = ['dir', 'str', 'len', 'list', 'append', 'pop', 'slice', 'input', 'reload', 'remove', 'sort', 'reverse', 'range', 'sum', 'open', 'read', 'type', 'int', 'float', 'index', 'count', 'trunc', 'oct', 'hex', 'bin', 'add', 'frozenset', 'round', 'getrefcount', 'slice', 'repr', 'eval', 'ord', 'chr', 'vars', 'iter', 'map', 'zip', 'enumerate', 'print', 'bool', 'LIFO', 'parts', 'append']
for km in sorted (ks):
    if km[0] == 's':
        if km [-1] == 't' or km [-1] == 'u':
            print (km)'''                    #!!! c фильтрацией начального символа и последнего символа

'''ks = ['dir', 'str', 'len', 'list', 'pop', 'input', 'reload', 'remove', 'sort', 'reverse', 'range', 'sum', 'open', 'read', 'type', 'int', 'float', 'index', 'count', 'trunc', 'oct', 'hex', 'bin', 'add', 'frozenset', 'round', 'getrefcount', 'slice', 'repr', 'eval', 'ord', 'chr', 'vars', 'iter', 'map', 'zip', 'enumerate', 'print', 'bool', 'LIFO', 'parts', 'append']
for km in sorted (ks):
    if km [0] == 'i':
        if km [-1] == 't' and len (km) == 5:
            print (km)'''

'''ks = ['dir', 'str', 'len', 'list', 'pop', 'input', 'reload', 'remove', 'sort', 'reverse', 'range', 'sum', 'open', 'read', 'type', 'int', 'float', 'index', 'count', 'trunc', 'oct', 'hex', 'bin', 'add', 'frozenset', 'round', 'getrefcount', 'slice', 'repr', 'eval', 'ord', 'chr', 'vars', 'iter', 'map', 'zip', 'enumerate', 'print', 'bool', 'LIFO', 'parts', 'append']
ks.sort ()
for (x, y) in enumerate (ks):
    print (x, y, len (y))'''                # сам

#(0 °C × 9/5) + 32 = 32 °F      формула
#print ([[x, ((x * 9/5)+32)] for x in range (10)])     # перевод цельсия в фаренгейты (сам сделал)

'''for x in range (-45, 46):
    print ((x, (round(x * 9/5))+32))'''                # или так, в столбик (сам сделал)

'''for x in range (-45, 46):
    print ((x, (x * 9/5)+32))'''

'''for x in range (0, 100):
    print (x, round (((x-32) * 5/9), 1))                # перевод градусов фаренгейтов в градусы цельсия (сам сделал)'''

'''while True:                                         # или так, программа (сам сделал)
    reply = input ('Введите число градусов Цельсия:')
    tf = 'это'
    tom = 'градуса (ов) Фаренгейта'
    print (reply, tf, ((round(int (reply) * 9/5))+32), tom)'''

'''while True:                                         # или так, программа (сам сделал)
    reply = input ('Введите число:')
    if reply == 'stop': break
    try:
        num = int (reply)
    except:
        print ('Введите, пожалуйста, число!')
    else:
        tf = 'градусов цельсия'
        to = 'равно'
        tm = (round(num * 9/5))+32
        tl = 'градусов фаренгейта'
        print (num, tf, to, tm, tl)
print ('Программа завершена')'''

'''to = 0
for x in range (1, 5):
    if x % 2 != 0:
        to +=x
        print(to)'''

#print(min (range (1, 50)))

'''to = 0
[x, y, z for x in range (1, 10) for y in range (11, 20) for z in range (21, 30)] # НЕ СРАБОТАЛО
to +=x
to +=y
to +=z
print (to)'''

'''for (x, y) in enumerate (range (1, 50)):
    if y % 3 == 0:
        print (x, ':', y)'''

#mp = open ('hello.txt', 'w')                        # !!!создание файла в каталоге в режиме записи ('w')
#mp.write ('Touch me')                               # !!!записать в файл строку символов, хотя в примере было mp.write ('Touch me\n')

#file2 = open ('unidata.txt', 'w', encoding='utf-8') # !!!записать файл, закодировать текст в кодировку UTF-8

#print (kt.endswith ('tain'))          # !показывает, являтся ли выражение последним в строке

#kt = 'London' 'is' 'the' 'capital' 'of' 'Great' 'Britain'   # конкатенция без символов +

#za = 'This is {0} {1} bird'
#print (za.format (1, 'live'))                        # либо вот так

#zc = 'This {0} {bird}'
#print (zc.format ('is', bird = 'Sinitsa'))            # либо по позициям и ключевым словам

#print (''.join (kf))                                  # преобразовывает список в строку ('' означает, как разделять символы, здесь без пробела)

#print ('aaa' in line)                               # проверяет, есть ли в строке символы

#print ('%f,' % 1.234567890)                          # форматирует строку, то есть заменяет %f на то, что есть после второго %, либо в скобках, если 2 и больше,

#reply = '''Hello, %(name)s %(surname)s. It' s %(time)i o' clock''' # замечательный пример (3 строки) шаблона и вывода текста по шаблону с заменой шаблонов из массива
#values = {'name': 'Bob', 'surname': 'Smith', 'time': 1}
#print (reply % values)

#parts = somelist [0], somelist [1], somelist [1:3]
#tk = 'first {0}, second {1}, third {2}' .format (*parts)
#print (tk)

#parts = somelist [0], somelist [1], somelist [2]
#ko = 'first= {0[1]}' .format (parts) #здесь мы делаем ссылку на parts ({0} означает весь кортеж), а {0[1]} - второй элемент в этом кортеже
#print (ko)

#print ('{0:,d}' .format (99999999999999))               # показывает точки для цифр по три (отделяет тысячи)

#d = dict (name = 'bob', job = 'dev')
#print ('{0[name]} {0[job]}' .format (d))

#d = dict (name = 'bob', job = 'dev')
#print ('{name} {job}' .format (**d))        # надо обязательно добавлять **

#ts = ['Bb', 'CCC', 'aa', 'hi', 'zero', 'zero']
#ts.sort (key=str.lower, reverse=True)       # сортировка по регистру, по возрастанию, но с реверсом - в обратную сторону

#print (ts.count ('zero'))                    # подсчитывает количество вхождений

#print (ts.get ('family'))            # извлекает значение по ключу

#print (ts.pop ('family'))            # удаляет значение по ключу

#ts['family2'] = 'Black'              # добавление элемента
#ts1 = {'family1': 'Smith', 'family2': True}
#ts.update (ts1)                      # объединяет два словаря (если одинаковые ключи, то переписывает их значения на новые)  

#kn = dict.fromkeys(['name', 'surname', 'age'], 0)  #!!! классный способ быстрого создания словарей со значением по умолчанию, в данном случае со значением "0"

#d['surname'].remove ('black')                                     # !!!удаление значения из словаря таким способом

#tm = ['name', 'surname', 'age', 'job']
#ks = ['aleks', 'smith', '40', 'policeman']
#fm = list(zip(tm, ks))                       # !!!с помощью zip соединили много ключей и много значений

#te = dict(zip(tm, ks))                        # создание словаря из результата zip

#ko = {es: b * 1 for es in bf}                    # !!! такое созданиe словаря

#mh = dict.fromkeys (bf)                     # создание словаря из списка, значение по умолчанию 0

#th = {k: None for k in 'spam'}              # создание словаря из ключей из букв слова

#D = {'b': 2, 'c': 3, 'a': 1}
#Ks = D.keys ()
#for k in Ks:
#    print (k, D[k])

#for k in sorted (Ks):           # построение вертикального списка ключ значение (например, "а 1")

#if 'c' in Ks:
#    print ('present', Ks['c'])          # легко (просто просматривает условие и печатает)

from collections import namedtuple
#Lf = namedtuple ('Rec', ['name', 'age', 'jobs'])   # создание производного класса
#bob = Lf ('Bob', age=40.5, jobs=['dev', 'mgr'])    # запись в виде именованного кортежа
#print (bob)

#o = information._asdict ()                                      # превращение в словарь из кортежа, а точнее возвращает подлинный словарь

#for x in information:                                       # !!!итерационный контекст (показывает ключи)
#    print (information)

#input = open ('first.py', 'r')                                          # создает входной файл

#tx = open ('apple.txt', 'w')                                          # открыли файл с параметром записи (w - write)
#tx.write ('Hello \n')                                                 # записали hello в файл, \n означает абзац

#tf = open ('apple.txt').read ()         # чтение файла

#F.write (str(L) + '$' + str (D) + '\n')         # преобразование и разделение между объектами (L и D) посредством $

#rec = {'job': ['dev', 'mgr'], 'name': {'last': 'Smith', 'first': 'Bob'}, 'age': 40.5}
#import json
#S = json.dumps(rec)                                             # забрать данные из строки
#print (S)
#o = json.loads (S)
#print (o == rec)
#json.dump (rec, fp=open ('textjson.txt', 'w'), indent=4)        # сделать json файлом и записать файл
#print (open ('textjson.txt').read ())                           # прочитать json данные из файла
#p = json.load(open('textjson.txt'))                             # сделать из json данных опять данные

#L = [None] * 100                        # !!! создает список из 100 элементов, по-умолчанию его заполняют объектами None, а потом уже будут менять
#print (L)

#q [2:3] = []                                # !!!по сути удаляет объект

#print (s[:])                                # !!! копирует выражение
#print (s[:0])                               # !!! пустое выражение

'''while True:
    reply = input ('Enter text:')
    if reply == 'stop': break
    try:
        num = int (reply)
    except:
        print ('Bad' * 8)
    else:
        print (num ** 2)
print ('Bye')'''

'''L = [1, 2, 3, 4]
while L:
    front, *L = L
    print (front, L)'''         #?

#print (x, y, sep = '')          # sep убирает разделитель между объектами, который присутствует по умолчанию при принте

#print (x, y, end = '...\n\n')          # а так мы убираем символ конца строки, выводимый принт по умолчанию, и сделать другим (после =)

#y = 'spam'
#print (list (range (100)), y * 5, sep = ';', end = '...', file = open ('result.txt', 'w'))

#x = 'hello'
#y = 'spam'
#log = open ('2.txt', 'a')
#print (x, y, file = log)                    # вывод в объект, подобный файлу

'''x = 'spam'
while x:
    print (x, end= ' ')
    x = x [1:]'''

'''s = 'abcdefghijklmno'
for i in range (0, len(s), 2):      # проход по каждому второму списку 
    print (s[i], end = ', ')'''

'''s = 'abcdefghijklmno'
for i in s [::2]:
    print (i, end = ', ')'''

'''L = [1, 2, 3, 4, 5]
for i in range(len(L)):             # прогоняет по позиции, а не по элементу
    print (i)'''

'''L = [1, 2, 3, 4, 5]
i = 0
while i < len(L):
    L[i] +=1
    i+=1
print (L)'''

'''l1 = range(1, 7)
l2 = ('a', 'b', 'c', 'd', 'e', 'f', 'g')        # соединили данные 
for (x, y) in zip (l1, l2):
    print (x, ':', y)'''

'''f = list (map(ord, 'tank'))                     # !!!map применяет вызов функции к каждому элементу в переданном итерируемом объекте
print (f)'''

'''s = 'judo'
k = 0
for x in s:
    print (x, k)
    k += 1'''

'''s = 'spam'
for (k, l) in enumerate (s):                    # функция enumerate сама делает подсчёт
    print (k, l)'''

'''l = [1, 2, 3, 4, 5]
for i in range (len(l)):            0-4
    l[i] +=10                                      #значение нулевой позиции + 10...
print (l)'''

'''l = [1, 2, 3, 4, 5]                    # или так
l = [x + 10 for x in l]
print (l)'''

#[line.rstrip().upper () for line in open ('1.py')]              # удаление последнего символа + поднятие в верхний регистр

#lines = [line.rstrip () for line in open ('1.py') if line [0] == 'p']   # исключаем строки, начинающиеся на 'p'

'''res = []
for line in open ('1.py'):              # аналогичный способ с большим объёмом кода
    if line[0] == 'p':
        res.append (line.rstrip ())
print (res)'''

#lines = [line.rstrip () for line in open ('1.py') if line.rstrip () [-1].isdigit ()]  #!!!

'''[x + y for x in 'abc' for y in 'lmn'] # более сложное списковое включение'''

'''res = []
for x in 'abc':
    for y in 'lmn':                 # можно так более длинным кодом
        res.append (x + y)
print (res)'''

#list (filter (bool, open ('1.py')))         # если не пустой, тогда true

'''l = [11]
l.extend (open('1.py'))'''

#{line for line in open ('1.py') if line == 'p'}

#{ix: line for (ix, line) in enumerate (open ('1.py')) if line [0] == 'p'} # если первый символ p

'''x = (1, 2)
y = (3, 4)
list (zip (x, y))                       # сжатие кортежей в [(1, 3), (2, 4)] по вертикали!!!

a, b = zip (*zip (x, y))                # развёртывание сжатых кортежей 
print (a)                               # получается (1, 2)'''

'''z = zip ((1, 2, 3), (10, 20, 30))
for pair in z:
    print (pair)'''                        # покажет такие (1, 10), (2, 20), (3, 30), только в столбик каждое выражение в скобках

'''[x for x in ['spam', '', 'ni'] if bool (x)]'''     # либо фильтр пишется так
'''[x for x in ['spam', '', 'ni'] if x]'''               # либо так

#len ([x for x in dir (sys) if not x.startswith ('_')])
#len ([x for x in dir (sys) if not x[0] == '_'])

'''s = 'abc'
x = 0
for c in s:
    x += ord(c)     # !!!x = x + ord (c)    преобразует в двоичный код, а потом эти цифры суммирует 97 + 98 + 99
print (x)'''

'''s = {'b': 1, 'a': 2, 'z': 3, 'c': 4}
for c in sorted (s.keys ()):
    print (c)'''

'''s = {'b': 1, 'a': 2, 'z': 3, 'c': 4}
keys = list (s.keys ())
keys.sort ()
for key in keys:
    print (key, ':', s[key])'''

'''L = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]
for p in L:
    for x in range (1, 11):
        if (2 ** x) == p:                                   # сам переделал
            print ('2 **', x, '=', 2 ** x)
            break
        else: 
            pass'''

'''ks = []
tm = input ('Ввод ')
ks.append (tm)
print (ks)'''

'''ks = ['dir', 'str', 'len', 'list', 'append', 'pop', 'slice', 'input', 'reload', 'remove', 'sort', 'reverse', 'range', 'sum', 'open', 'read', 'type', 'int', 'float', 'index', 'count', 'trunc', 'oct', 'hex', 'bin', 'add', 'frozenset', 'round', 'getrefcount', 'slice', 'repr', 'eval', 'ord', 'chr', 'vars', 'iter', 'map', 'zip', 'enumerate', 'print', 'bool', 'LIFO', 'parts', 'append']
for km in sorted (ks):
    if km[0] == 's':
        if km [-1] == 't' or km [-1] == 'u':
            print (km)'''                    #!!! c фильтрацией начального символа и последнего символа

'''ks = ['dir', 'str', 'len', 'list', 'pop', 'input', 'reload', 'remove', 'sort', 'reverse', 'range', 'sum', 'open', 'read', 'type', 'int', 'float', 'index', 'count', 'trunc', 'oct', 'hex', 'bin', 'add', 'frozenset', 'round', 'getrefcount', 'slice', 'repr', 'eval', 'ord', 'chr', 'vars', 'iter', 'map', 'zip', 'enumerate', 'print', 'bool', 'LIFO', 'parts', 'append']
for km in sorted (ks):
    if km [0] == 'i':
        if km [-1] == 't' and len (km) == 5:
            print (km)'''

'''ks = ['dir', 'str', 'len', 'list', 'pop', 'input', 'reload', 'remove', 'sort', 'reverse', 'range', 'sum', 'open', 'read', 'type', 'int', 'float', 'index', 'count', 'trunc', 'oct', 'hex', 'bin', 'add', 'frozenset', 'round', 'getrefcount', 'slice', 'repr', 'eval', 'ord', 'chr', 'vars', 'iter', 'map', 'zip', 'enumerate', 'print', 'bool', 'LIFO', 'parts', 'append']
ks.sort ()
for (x, y) in enumerate (ks):
    print (x, y, len (y))'''

'''for x in range (0, 100):
    print (x, round (((x-32) * 5/9), 1))                # перевод градусов фаренгейт в градусы цельсия(сам сделал)'''

'''while True:                                         # или так, программа (сам сделал)
    reply = input ('Введите число:')
    if reply == 'stop': break
    try:
        num = int (reply)
    except:
        print ('Введите, пожалуйста, число!')
    else:
        tf = 'градусов цельсия'
        to = 'равно'
        tm = (round(num * 9/5))+32
        tl = 'градусов фаренгейта'
        print (num, tf, to, tm, tl)
print ('Программа завершена')'''

#1004 переделать из фаренгейт в цельсия

'''def times (x, y):
    print (x * y)
times (2, 4)'''

'''def intersect (seq1, seq2):
    res = []
    for x in seq1:
        if x in seq2:
            res.append (x)
            print (res)

t1 = 'hello'
t2 = 'hi'
intersect (t1, t2)'''

#[x for x in t1 if x in t2]

'''X = 99
def setX (new):
    global X
    X = new

first.setX (88)'''

'''X = 2
def func (Y):
    global Z
    Z = X + Y
    return Z
func (3)

def calc ():
    T = Z + 4
    print (T)
calc ()'''

'''def maker (N):
    def action (X):
        return X * N
    return action
f = maker (2)               #!!! "фабричная функция" (замыкание)
print (f (3))'''

'''def maker (N):
    def action (X):
        return X * N
    return action
print (maker (2) (3))'''               #!!! либо так, без назначения промежуточной переменной f

'''def func1 (N):
    def func2 (m):
        return N * m
    return func2
f = func1 (2)
print (f (3))'''

'''def maker (N):
    return lambda X: X ** N
h = maker (3)
print (h (4))'''

'''def f1():
    x = 88
    f2 (x)                      # ссылка допустима, потому что вызов функции ещё не произведён

def f2 (x):
    print (x)
f1 ()'''

'''def makeActions ():
    acts = []
    for i in range (5):
        acts.append (lambda x: i ** x)      #замкнутый цикл (сложно), не понял, все будут возвращать i = 4
    return acts

acts = makeActions ()
print (acts [1] (1))                # будет 4
print (acts [1] (2))                # будет 16
print (acts [1] (3))                # будет 64'''

'''def makeActions ():
    acts = []
    for i in range (5):
        acts.append (lambda x, i = i: i + x)      # здесь чтобы обеспечить работу кода, мы должны передать текущее значение переменной из объемлющей области видимости
    return acts

acts = makeActions ()
print (acts [4] (0))                # будет 2 (4 из списка range)
print (acts [2] (2))                # будет 4
print (acts [2] (3))                # будет 8'''

'''def tester (start):
    state = start
    def nested (label):
        print (label, state)
    return nested
F = tester (0)
F ('spam')'''

'''def tester (start):
    state = start
    def nested (label):
        nonlocal state         # надо было поставить именно сюда, а не ниже
        print (state, label)
        state += 1
    return nested
F = tester (0)
F ('spam')
F ('eggs')              # все 3 будут одним проходом, а если отдельно, то все будут иметь значение в 0
F ('shi')
G = tester (42)         # здесь сделали новые настройки, и "погнали", каждый вызов имеет разную информацию о состоянии
G ('spam')
G ('eggs')
G ('shi')'''

'''def tester (start):             # от 1  !!!!!
    def nested (label):         # от 2
        global state            # делает state глобальным
        state = start + label   # подсчитывает сумму и скидывает в глобальную переменную (3)
        print (label, state)    # просто печать для проверки (на всякий случай)
    return nested
tester (1) (2)                  # запуск функции

def hello (name):               # от 4
    t = name + state            # берет введенный name (4) и прибавляет глобальный state (3)
    print (t)                   # показывает, сколько получилось (7)
hello (4)'''                       # запуск функции

'''def tester (start):
    state = start               # каждый вызов получает собственное значение state, так как и значения всегда будут с разными вызовами
    def nested (label):
        nonlocal state 
        print (state, label)
        state += 1
    return nested
F = tester (0)
F ('spam')'''

'''class tester:                   # !!!НЕ РАБОТАЕТ, пишет ошибку "tester() takes no arguments"
    def _init_ (self, start):
        self.state = start
    def nested (self, label):
        print (label, self.state)
        self.state += 1
F = tester (0)
F.nested ('spam')'''

'''def tester (start):                 # от 0
    def nested (label):             # от 'spam'
        print (label, nested.state) # nested.state - это атрибут функции
        nested.state +=1            # пока не запустили, поэтому вначале будет 0, сработает на следующем разе
    nested.state = start
    return nested
F = tester (0)
F ('spam')
F ('ham')
print (F.state)
print (F.state)'''

'''def min1 (*args):                   # СЛОЖНО! взять все аргументы в кортеж 
    res = args [0]                  # взять первый аргумент
    for arg in args [1:]:           # пройтись по остальным, начиная со 2-го
        if arg < res:               # если любой из остальных меньше 1-го, то 
            res = arg               # res заменяется вместо 1-го аргумента аргументом меньшего его 
    return res                      # возвращается
def min2 (first, *rest):            # первый аргумент, и остальные в кортеже
    for arg in rest:                # пройтись по остальным 
        if arg < first:             # если остальные меньше 1-го, то
            first = arg             # first заменяется с вместо 1-го аргумента другим меньшим
    return first                    # возвратить значение
def min3 (*args):                   # взять аргументы в кортеж
    tmp = list (args)               # создать временную переменную = списку из аргументов
    tmp.sort ()                     # отсортировать список
    return tmp[0]                   # вернуть первый из списка, то есть первый по сортировке 
print (min (3, 4, 1, 2))
print (min2 ('bb', 'aa', 'cc', 'dd', 'zz'))
print (min3 ([2, 2], [1, 1], [3, 3]))   # но почему-то нельзя использовать единичные данные ???'''

'''def minmax (test, *args):               # сложно стр. 562
    res = args [0]                      # res = 4 
    for arg in args [1:]:               # проходим по цифрам 4, 2, 1, 5, 6, 3, начиная с 2
        if test (arg, res):             # если lessthan (2, 4), то применить нижнюю функцию, то есть показать наименьшую цифру из 2 < 4
            res = arg                   # res = 2 и заново начать 
    return arg
def lessthan (x, y): return x < y
def grtrthan (x, y): return x > y
print (minmax (lessthan, 4, 2, 1, 5, 6, 3))         # получается 1
print (minmax (grtrthan, 4, 2, 1, 5, 6, 3))         #            6'''

'''def intersect (*args):             # от ('spam', 'scam')
    res = []
    for x in args [0]:             # от 'spam'
        if x in res: continue       # если есть повторение, то начать заново, но перебирая другой символ!!!!!!
        for other in args [1:]:     # от 'sсam'
            if x not in other: break
        else:
            res.append (x)
    return res
def union (*args):
    res = []
    for seq in args:
        for x in seq:
            if not x in res:
                res.append (x)
    return res

s1, s2, s3 = 'spam', 'scam', 'slam'
print (intersect (s1, s2), union (s1, s2))          # выведет ['s', 'a', 'm'] ['s', 'p', 'a', 'm', 'c']
print (intersect ([1, 2, 3], (1, 4)))               # выведет [1]
print (intersect (s1, s2, s3))                      # выведет ['s', 'a', 'm']
print (union(s1, s2, s3))                           # выведет ['s', 'p', 'a', 'm', 'c', 'l']'''

'''def inter (*args):
    seq = []
    for x in args [0]:
        if x in seq: continue
        for y in args [1:]:
            if x not in y: break
        else:
            seq.append (x)
    print (seq)
s1, s2, s3 = 'spam', 'scam', 'slam'
inter (s1, s2, s3)
inter ([1, 2, 3], (1, 4))'''

'''def inter (*args):               # сам сделал (для букв работает)
    seq = []
    for x in args:                  # берем из всех аргументов по слову
        for y in x:                 # берем из каждого слова по букве
            if not y in seq:        # если в seq нет этого, то идем сначала
                seq.append (y)      # добавляем буквы в seq
    print (seq)
s1, s2, s3 = 'spam', 'scam', 'slam'
inter (s1, s2, s3)
inter ([1, 2, 3], (1, 4))'''

'''def tester (func, items, trace = True):         # вот это не понял?????????
    for i in range (len(items)):                # то есть надо пройти столько раз, сколько количества аргументов есть в items
        items = items [1:] + items  [:1]        # гонять все аргументы после первого, потом первый аргумент, потом на следующем этапе меняем
        if trace:                               # это просто будет всегда true
            print (items)                       # распечатать аргументы
        print (sorted (func (*items)))          # это не понял ????????

def intersect (*args):             # от ('spam', 'scam')
    res = []
    for x in args [0]:             # от 'spam'
        if x in res: continue       # если есть повторение, то начать заново, но перебирая другой символ!!!!!!
        for other in args [1:]:     # от 'sсam'
            if x not in other: break
        else:
            res.append (x)
    return res
  
tester (intersect, ('a', 'abcdefg', 'abdst', 'albmcnd')) # не понял?????'''

'''def intersect (*args):                          # сам!!!    
    res = []
    for x in args:             
       for y in x:
            if y in res: continue
            else:
                res.append (y)
    print (sorted (res))
intersect ('a', 'abcdefg', 'abdst', 'albmcnd')'''

'''def mysum (L):
    if not L:
        return 0
    else:
        return L[0] + mysum (L[1:])
print (mysum ([1, 2, 3, 4, 5]))'''

'''def mysum (L):
    print (L)
    if not L:
        return 0
    else:
        return L[0] + mysum (L[1:])
mysum ([1, 2, 3, 4, 5])'''

'''def mysumm (L):
    return 0 if not L else L[0] + mysum (L[1:])'''

'''def mysum (L):
    return L[0] if len (L) == 1 else L[0] + mysum (L[1:])'''

'''def mysum (L):
    first, *rest = L
    return first if not rest else first + mysum (rest)'''

'''def mysum (L):
    if not L:
        return 0
    return nonempty (L)             # ссылка на nonempty

def nonempty (L):
    return L[0] + mysum (L[1:])     # ссылка на mysum
mysum ([1.1 + 2.2 + 3.3 + 4.4])'''

'''def sumtree (L):
    tot = 0
    for x in L:
        if not isinstance (x, list):    # непонятно
            tot += x                    # сложение чисел напрямую
        else:
            tot += sumtree (x)          # рекурсия для подсписков, просто такое выражение не работает, пишет, что L не итерабельное, но считает по нему
    return tot
L = [10, [20, [30, 40], 50], 60, [70, 80]]
print (sumtree (L))                     # выведет 36'''

'''def sumtree (L):
    tot = 0
    items = list (L)
    while items:
        front = items.pop (0)               # удалить первый элемент
        if not isinstance (front, list):    
            tot += front                    # напрямую суммировать числа
        else:
            items.extend (front)            # добавить все из вложенного подсписка
    return tot
L = [1, [2, [3, 4], 5], 6, [7, 8]]
print (sumtree (L))'''

'''def echo (message):
    print (message)
echo ('hello')
x = echo                                    # новая переменная (ссылка)
x ('hi')

def indirect (func, arg):
    func (arg)                              # ссылка на указанную выше функцию
indirect (echo, 'h')

schedule = [(echo, 'spam'), (echo, 'ham')]
for (func, arg) in schedule:
    func (arg)'''

'''def make (label):
    def echo (message):
        print (label, ':', message)
    return echo
F = make ('name')
F ('George')
F ('Mike')'''

'''def func (a):
    b = 'spam'
    return b * a
func (8)'''

'''def func (a: 'spam', b: '(1, 10)', c: float) -> int:
    return a + b + c

print (func (1, 2, 3))       # 6
print (func.__annotations__) # делать с двойным подчёркиванием, выведет {'a': 'spam', 'b': '(1, 10)', 'c': <class 'float'>, 'return': <class 'int'>}'''

'''def func (a: 'spam', b, c: 99):
    return a + b + c
print (func.__annotations__) # выведет {'a': 'spam', 'c': 99}
for tx in func.__annotations__:
    print (tx, ':', func.__annotations__[tx])   # выведет a: spam, c: 99 (в столбик)'''

586

'''f = lambda x, y, z: x + y + z
print (f (1, 2, 3))'''

'''def knights ():
    title = 'Sir'
    action = (lambda x: title + ' ' + x) # можно делать lambda и без скобок, но лучше со скобками (видимо, правило)
    return action
msg = knights ()
klm = msg ('Alan')
print (klm)'''

'''L = [lambda x: x ** 2,      # покажет 4, 8, 16
    lambda x: x ** 3,
    lambda x: x ** 4]

for f in L:
    print (f(2))
print (L[0] (3))'''            # !!!отрабатывает первый аргумент L, то есть lambda x: x ** 2 от 3, получается 9

'''def f1 (x): return x ** 2
def f2 (x): return x ** 3
def f3 (x): return x ** 4

L = [f1, f2, f3]
for f in L:
    print (f(2))
print (L[0] (3))'''                # !!!отрабатывает первый аргумент L, то есть f1 от 3, получается 9

'''key = 'got'
f = {'already': (lambda: 2 + 2), 'got': (lambda: 2 * 4), 'one': (lambda: 2 ** 6)}
print (f [key] ())'''                 # должен вывести 8: берёт f, ключ got, выполняет функцию

'''def f1 (): return 2 + 2
def f2 (): return 2 * 4
def f3 (): return 2 ** 6
key = 'one'
s = {'already': f1, 'got': f2, 'one': f3} # в примере "[key] ()" стоял здесь без нижней строки
print (s [key] ())'''                              # вывел 64

'''lower = (lambda x, y: x if x < y else y)
print (lower ('bb', 'aa'))
print (lower ('aa', 'bb'))'''

'''def action (x):
    return (lambda y: x + y)
act = action (99)
print (act (1))'''                      # 100

'''action = (lambda x: (lambda y: x + y))
act = action (99)
print (act (3))                         # 102

lambda x: (lambda y: x + y) (99) (3)'''    # 102 !!! кратко

'''counter = [1, 2, 3, 4]
updated = []
for x in counter:
    updated.append (x + 10)
print (updated)'''                         # [11, 12, 13, 14]

'''counter = [1, 2, 3, 4]
def inc (x): return x + 10
print (list (map (inc, (counter))))'''     # [11, 12, 13, 14]

'''counter = [1, 2, 3, 4]
print (list (map((lambda x: x + 3), counter)))''' # [4, 5, 6, 7]

'''def inc (x): return x + 10
print (list (map (inc, [1, 2, 3])))'''          # встроенная функция является итерируемым объектом

'''def inc (x): return x + 10
def mymap (func, seq):                  # взять от mymap (inc, [1, 2, 3])
    res = []
    for x in seq: res.append (func(x))  # !!!!! прогнать цикл от [1, 2, 3], добавить к res результаты функции inc (выше) от прогона 
    print (res)                         # [11, 12, 13]
mymap (inc, [1, 2, 3])'''

593

'''from functools import reduce 
print (reduce ((lambda x, y: x * y), [1, 2, 3, 4]))''' # 24 reduce возвращает одиночный результат

'''def myreduce (function, sequence):
    tally = sequence [0]                # от 1
    for next in sequence [1:]:          # от 2 и далее 
        tally = function (tally, next)  # lambda от 1, 2, затем далее
    return tally

print (myreduce ((lambda x, y: x + y), [1, 2, 3, 4, 5]))
print (myreduce ((lambda x, y: x * y), [1, 2, 3, 4, 5]))'''

'''import operator, functools
print (functools.reduce (operator.add, [2, 4, 6]))      #!!!!! стандартный библиотечный модуль operator, предлагающий функции
                                                        # соответствующие встроенным выражениям
functools.reduce ((lambda x, y: x + y), [2, 4, 6])'''      # тоже самое

'''res = []
for x in 'spam':
    res.append (ord (x))
print (res)'''                 # [115, 112, 97, 109]

#res = list (map (ord, 'spam'))

#res = [ord (x) for x in 'spam']

#list (map ((lambda x: x * 2), range (10)))

#print ([x for x in range (10) if x % 2 == 0])

#print (list (filter ((lambda x: x % 2 == 0), range (10))))  #[0, 2, 4, 6, 8]

'''res = []
for x in range (10):
    if x % 2  == 0:
        res.append (x)
print (res)'''

#print (list (map ((lambda x: x ** 2), filter ((lambda x: x % 2 == 0), range (10)))))

'''res = [x + y for x in [1, 2, 3] for y in [100, 200, 300]]
print (res)'''                                                     # [101, 201, 301, 102, 202, 302, 103, 203, 303]

#[x + y for x in 'spam' for y in 'SPAM']

'''ls = [x + y for x in 'spam' if x in 'sm' for y in 'SPAM' if y in ('P', 'A')]        # условия для каждого 
print (ls)'''          # ['sP', 'sA', 'mP', 'mA']

'''tf = [x + y + z for x in 'spam' if x in 'sm'                                 #условия для каждого 
    for y in 'SPAM' if y in ('P', 'A')
    for z in '123' if z > '1']
print (tf)'''                          # ['sP2', 'sP3', 'sA2', 'sA3', 'mP2', 'mP3', 'mA2', 'mA3']

'''ks = [(x, y) for x in range (5) if x % 2 == 0 for y in range (5) if y % 2 == 1]                  !!!!!
print (ks)'''      # [(0, 1), (0, 3), (2, 1), (2, 3), (4, 1), (4, 3)]

'''res = []
for x in range (5):
    if x % 2 == 0:
        for y in range (5):
            if y % 2 == 1:
                res.append ((x, y))
print (res)'''                             # [(0, 1), (0, 3), (2, 1), (2, 3), (4, 1), (4, 3)]

'''m = [[1, 2, 3],
     [4, 5, 6],
     [7, 8, 9]]

n = [[2, 2, 2],
     [3, 3, 3],
     [4, 4, 4]]'''

#print (m [1])           # [4, 5, 6]
#print (m [1] [2])       # 6      
#print ([row [1] for row in m])  # [2, 5, 8]
#[m[row] [1] for row in (0, 1, 2)]  # [2, 5, 8] # непонятно ?

#print ([m[i] [i] for i in range (len (m))])            # будет диагональ [1, 5, 9]
#print ([m[i] [len (m) -1 -i] for i in range (len (m))]) #!!!!!! будет диагональ в обратную сторону [3, 5, 7]

'''L = [[1, 2, 3],
        [4, 5, 6]]
for i in range (len(L)):            # от 2: 0, 1
    for j in range (len (L[i])):    # от 2: 0 и 1
        L [i] [j] +=10'''           # [11, 12, 13] [14, 15, 16] в столбик

#print ([col + 10 for row in m for col in row])      # [11, 12, 13, 14, 15, 16, 17, 18, 19]
#print ([[col + 10 for col in row] for row in m])    # !!!!! [[11, 12, 13], [14, 15, 16], [17, 18, 19]]

'''res = []
for row in m:
    for col in row:
        res.append (col + 10)
print (res)'''

'''res = []
for row in m:
    tm = []
    for col in row:
        tm.append (col + 10)
    res.append (tm)
print (res)'''                     # [[11, 12, 13], [14, 15, 16], [17, 18, 19]]

'''ks = [m[row] [col] * n [row] [col] for row in range (3) for col in range (3)]
print (ks)'''      # !!!!![2, 4, 6, 12, 15, 18, 28, 32, 36]

'''res = []
for row in range (3):
    tmp = []
    for col in range (3):
        tmp.append (m[row] [col] * n [row] [col])'''

'''res = []
for (row1, row2) in zip (m, n):
    tmp = []
    for (col1, col2) in zip (row1, row2):
        tmp.append (col1, col2)
    res.append (tmp)'''                     # совсем непонятно

# [line.rstrip () for line in open ('myfile').readlines ()]

# list (map ((lambda line: line.rstrip ()), open ('myfile'))) #!!! но можно только 1 функцию, к сожалению

#listoftuple = [('bob', 35, 'mgr'), ('sue', 40, 'dev')]
#[age for (name, age, job)  in listoftuple]                  # !!!!! [35, 40]
#[list (map ((lambda row: row [1]), listoftuple))]           # !!!!!
#list (map ((lambda (name, age, job): age), listoftuple))        # только в Python 2

'''def gensquares (n):
    for i in range (n):
        yield i ** 2

for i in gensquares (5):                            # i обращается к верхней функции gensquares 
    print (i, end = ': ')'''       # 0: 1: 4: 9: 16: 

'''kl = gensquares (4)
print (kl.__next__ ())'''          # не работает

'''for x in map ((lambda n: n), range (5)):
    print (x, x ** 2, sep = ': ')'''       # 0: 0...

'''def ups (line):
    for sub in line.split (','):
        yield sub.upper ()

print (list (ups ('aaa,bbb,ccc')))  # ['AAA', 'BBB', 'CCC']
print (tuple (ups ('aaa,bbb,ccc')))''' # ('AAA', 'BBB', 'CCC')

#print ({i: s for (i, s) in enumerate (ups ('aaa,bbb,ccc'))})        #!!!!! {0: 'AAA', 1: 'BBB', 2: 'CCC'}

'''def gen ():
    for i in range (10):
        x = yield i
    print (x)

g = gen ()
next (g)
g.send (77)'''             # Python 2.5

'''G = (x ** 2 for x in range (4))
next (G)'''

'''for num in (x ** 2 for x in range (4)):
    print ('%s, %s' % (num, num / 2.0))'''

# покажет
'''0, 0.0
1, 0.5
4, 2.0
9, 4.5'''

#''.join (x.upper () for x in 'aaa,bbb,ccc'.split (','))  # разделить выражение по запятым, провести проход, поднять в верхний регистр, объединить

#a, b, c = (x + '\n' for x in 'aaa,bbb,ccc'.split (',')) # поставить каждую часть выражения на отдельную строчку
# a, c покажет ('aaa\n', 'ccc\n')

#sum (x ** 2 for x in range (4)) # 14 генераторное выражение, будет добавлять каждый результат по очереди

#sorted (x ** 2 for x in range (4))

#sorted ((x ** 2 for x in range (4)), reverse = True)        # !!!!! обратный порядок

#list (map (abs, (-2, -1, 0, 1, 2)))     # map делает функцию abs на следующее выражение после запятой (то есть на кортеж)

#list (abs(x) for x in (-2, -1, 0, 1, 2))

#list (map (lambda x: x * 2) for x in (-2, -1, 0, 1, 2))

#list (x ** 2 for x in (-2, -1, 0, 1, 2))

#line = 'aaa,bbb,ccc'
#''.join (map (str.upper (), line.split (',')))          # !!! str.upper

#[x ** 2 for x in [abs (x) for x in (-2, 1, 0, 1, 2)]]   # вложенные включения

#list (map ([lambda x: x ** 2, map (abs, (-2, -1, 0, 1, 2))]))  # вложенные отображения

#list (x * 2 for x in (abs (x) for x in (-2, -1, 0, 1, 2))) # вложенные генераторы

#import math
#list (map (math.sqrt, (x * 2 for x in range (4))))  # !!! math.sqrt

#list (map (abs, map (abs, map (abs, (-2, -1, 0, 1, 2)))))

#list (abs (x) for x in (abs (x) for x in (abs (x) for x in (-1, 0, 1))))

#list (abs (x) * 2 for x in (-1, 0, 1))

#list (math.sqrt (x * 2) for x in range (4))

#list (abs (x) for x in (-1, 0, 1))

#line = 'aa bbb c'
#''.join (x for x in line.split () if len (x) > 1)   #!!! генератор с конструкцией if

#''.join (filter (lambda x: len (x) > 1, line.split ()))

'''res = ''
for x in line.split ():
    if len (x) > 1:
        res += x.upper ()

print (res)'''                 # AABBB

'''g = (c * 4 for c in 'spam'.upper ())
print (list (g))'''

'''def timescout (S):
    for c in S:
        yield c * 4
g = timescout ('spam')
print (list (g))'''

'''g = (c * 4 for c in 'spam')
tk = iter (g)
print (next (tk))'''

#line = 'aa bbb c'
#''.join (x.upper () for x in line.split () if lex (x) > 1)

'''def gensub (line):
    for x in line.split ():
        if len (x) > 1:
            yield x.upper ()

''.join (gensub (line))'''

# tk = iter (c * 4 for c in 'spam')

'''def both (n):
    for i in range (n): yield i
    for i in (x ** 2 for x in range (n)): yield  i
print (list (both (5)))'''

'''def both (n):
    yield from range (n)
    yield from (x ** 2 for x in range (n))              #!!!!!
print (list (both (5)))

':'.join (str (i) for i in both (5))'''

#d = {'a': 1, 'b': 2, 'c': 3}
'''x = iter (d)
next (x)'''

'''for key in d:
    print (key, d[key])'''

'''for line in open ('1.py'):
    print (line, end = '')'''              # разделение по строкам

'''import os
#for (root, subs, files) in os.walk ('.'):
    for name in files:
        if name.startswith ('call'):
            print (root, name)'''              # !!!!! средство прохода по каталогам 623
#g = os.walk (r'C:\code\pkg')                # !!!!!

'''def hello (a, b, c): 
    print ('%s, %s and %s' % (a, b, c))'''     # не забывать писать название функции, '' так как это строка
#hello (0, 1, 2)

'''hello (*range (3))      # распаковка аргументов 
hello (*(i for i in range (3)))'''                 # показывает повторение 3 раза

#d = dict (a='bob', b=48, c='smith')
#print (d)           # {'name': 'bob', 'age': 48, 'surname': 'smith'}

'''def hello (a, b, c): 
    print ('%s, %s and %s' % (a, b, c))'''

#hello (c='smith', b=48, a='bob')        #!!! показывает значения, порядок ключей не имеет значения bob, 48 and smith 
#hello (**d)                              # !!!!! показывает значения - bob, 48 and smith
#hello (*d)                               # !!!!! показывает ключи - a, b and c
#hello (*d.values ())                      # !!! bob, 48 and smith

# !!!!!!! одна большая программа из 3 функций 629
'''def intersect (*args):                      # 7. работает сначала от ('aaa', 'abcde', 'ababab') 
    res = []
    for x in args [0]:                      # 8. взять аргументы от 'aaa'
        if x in res: continue       
        for other in args [1:]:             # 9. прогнать 'abcde', 'ababab'
            if x not in other: break        # 10. если у нас a нет в остальных аргументах ('abcde', 'ababab'), тогда остановить
        else:
            res.append (x)                  # 11. иначе добавить a к res
    return res                              # 12. вернуть результаты функции 6. print (sorted (func (*args)))

def scramble (seq):                         # 2. запускаем scramble от ('aaa', 'abcde', 'ababab')
    for i in range (len(seq)):              # 3. по очереди перемежать 'aaa', 'abcde', 'ababab' 0, 1, 2; 1, 2, 0; 2, 0, 1
        yield seq [i:] + seq [:i]           # 4. вернуть по 1 за раз 

def tester (func, items, trace=True):
    for args in scramble (items):           # 1. переход ко 2-ой функции, запустить scramble от ('aaa', 'abcde', 'ababab'), а потом по очереди брать результаты как args
        if trace: print (args)              # 5. распечатать аргументы от args, то есть результаты 4.
        print (sorted (func (*args)))       # 6. переход к 1-ой функции, сортировать выполненной функции, которая будет работать с аргументами 4. от функции intersect

tester (intersect, ('aaa', 'abcde', 'ababab'))'''

# сложноватенько
'''def permute1 (seq):
    if not seq:
        return [seq]
    else:
        res = []
        for i in range (len(seq)):              # 0. прогнать range от 3 то есть 0. (первый заход), 1. (второй заход), 2. (третий заход)
            rest = seq [:i] + seq [i+1:]        # 3. от 0...
            for x in permute1 (rest):           # 2. от 0...
                res.append (seq [i:i+1]+x)      # 1. от 0, потом от 1, потом от 2
        return res

print (permute1 ('abc'))        # ['abc', 'acb', 'bac', 'bca', 'cab', 'cba']

seq = 'abc'
print (seq [:0] + seq [0+1:])
print (seq [:1] + seq [1+1:])
print (permute1 ('bc'))'''

'''def permute2 (seq):
    if not seq:
        yield seq
    else:
        for i in range (len (seq)):
            rest = seq [:i] + seq [i+1:]
            for x in permute2 (rest):
                yield seq [i:i+1] + x'''

'''import math
print (math.factorial (10))'''         # количество различных комбинаций 10 * 9 * 8 ... * 1

'''import random
seq = list (range (20))
random.shuffle (seq)                # !!! перетасовать последовательность случайным образом
print (seq)'''         # [6, 4, 0, 2, 17, 3, 9, 8, 14, 12, 19, 1, 10, 5, 7, 13, 18, 16, 11, 15]

'''s1 = 'abc'
s2 = 'zyz123'
print (list (zip (s1, s2)))              # укорачивает до самого короткого [('a', 'z'), ('b', 'y'), ('c', 'z')] 
print (list (zip ([-2, -1, 0, 1, 2])))'''   # [(-2,), (-1,), (0,), (1,), (2,)]

# map и zip могут принимать произвольные итерируемые объекты
#list (map (lambda x, y: x + y, open ('1.py'), open ('2.py')))

#[x + y for (x, y) in zip (open ('1.py'), open ('2.py'))]

'''def mymap (func, *seqs):                 # накапливает множество аргументов в виде последовательностей
    res = []
    for args in zip (*seqs):                # распаковывает их, как аргументы zip для объединения 
        res.append (func (args))            # прибавить к res модули от вводимых аргументов
    return res

print (mymap (abs, [-2, -1, 0, 1, 2]))
print (mymap (pow, [1, 2,3], [2, 3, 4, 5]))'''

'''def mymap (func, seqs):             # тоже самое, только без * и zip, но здесь может быть ограничение по вводимым параметрам
    res = []
    for args in seqs:
        res.append (func (args))
    return res

print (mymap (abs, [-2, -1, 0, 1, 2]))'''

#def mymap (func, *seqs):
#    [func (*args) for args in zip (*seqs)]

#map (None, [1, 2, 3], [2, 3, 4, 5])     # только в Python 2
#map (None, 'abc', 'zyz123')             # в Python 2: [('a', 'x), ('b', 'y'), ('c', 'z'), (None, '1), (None, '2'), (None, '3')]

#s1 = 'abc'
#s2 = 'zyz123'

# в Python 2
'''def mymapPad (*seqs, pad = None):           # !!! применение аргумента Pad с передачей только по ключевому слову 
    seqs = [list (S) for S in seqs]         # составить список из аргументов
    res = []
    while any (seqs):
        res.append (tuple ((S.pop (0) if S else pad) for S in seqs))    # если S есть, то взять его, если его нет, то взять pad
    return res

def mymapPad1 (*seqs, pad = None):           # !!! применение аргумента Pad с передачей только по ключевому слову 
    seqs = [list (S) for S in seqs]         # составить список из аргументов
    res = []
    while any (seqs):
        yield tuple ((S.pop (0) if S else pad) for S in seqs)    # генератор 
    return res

print (mymapPad (s1, s2, pad = 99))'''

'''def myzip (*seqs):
    minlen = min (len(S) for S in seqs)
    return [tuple (S[i] for S in seqs) for i in range (minlen)]''' # !!!

'''def myzip (*args):
    iters = list (map (iter, args)) # !!!!! iters по сути функция lambda для итерации, list используется для создания объекта, который способен поддерживать множество итераций
    while iters:
        res = [next (i) for i in iters] # проход по итерациям
        yield tuple (res)'''

#ks = ((x * x) for x in range (10)) # генераторное выражение 
'''ks = {(x * x) for x in range (10)}
print ((ks))'''                # {0, 1, 64, 4, 36, 9, 16, 49, 81, 25}

'''res = set ()
for x in range (10):
    res.add (x * x)'''

'''res = {}
for x in range (10):
    res [x] = x * x         # !!! ключ значение будет 0: 0, ... 
print (res)'''

'''g = [(x, x * x) for x in range (10)]
print (g)'''       # [(0, 0), (1, 1), (2, 4), (3, 9), (4, 16), (5, 25), (6, 36), (7, 49), (8, 64), (9, 81)]

#print ([x * x for x in range (10) if x % 2 == 0])       # [0, 4, 16, 36, 64]

#print ({x: x * x for x in range (10) if x % 2 == 0})    # {0: 0, 2: 4, 4: 16, 6: 36, 8: 64}

#print ([x + y for x in [1, 2, 3] for y in [4, 5, 6]]) # [5, 6, 7, 6, 7, 8, 7, 8, 9]    # списки сохраняют дубликаты

#print ({x + y for x in [1, 2, 3] for y in [4, 5, 6]})   # множества не сохраняют дубликаты 642

#print ({x: y for x in [1, 2, 3] for y in [4, 5, 6]})    # !!! хотя выглядят почти также (кроме :) ключи словаря также не сохраняют дубликаты

#print ({x + y for x in 'ab' for y in 'cd'}) # {'bc', 'ad', 'bd', 'ac'}

#print ({x + y: (ord (x), ord (y)) for x in 'ab' for y in 'cd'}) # {'ac': (97, 99), 'ad': (97, 100), 'bc': (98, 99), 'bd': (98, 100)}

#print ({x: (ord (x)) for x in 'abcd'})  # !!! сам {'a': 97, 'b': 98, 'c': 99, 'd': 100} 

#print ([k for k in ('spam', 'ham', 'tam', 'sam', 'sa') if k[0] == 's' and len (k) == 3])

'''ks = (k for k in ('spam', 'ham', 'tam', 'sam', 'sa', 'sat') if k[0] == 's' and len (k) == 3)
next (ks)'''

'''import re # модуль для работы с регулярными выражениями
tl = 'Hello, world! How are you? What are you doing now, my little brother?'
tk = re.split ('[,!?]', tl) # !!!!!!
print (tl)
print (list (tk))
ls = ''.join (k.lower () for k in tk if len (k) == 5)
print (ls)'''

'''import time
def timer (func, *args):              
    start = time.perf_counter ()             # !!!!! упрощенная функция измерения времени
    for i in range (1000):
        func (*args)
    return time.perf_counter () - start # СУММАРНОЕ истекшее время в секундах извлекает значения времени из модуля Python по имени time и вычитает системное время начала из времени останова после выполнения 1000 вызовов переданной функции с переданными инструментами последнее время минут время старта (просто)

#print (timer (pow, 2, 1000))       # 0.0005772000004071742
#print (timer (str.upper, 'spam'))  # 5.129999954078812e-05

import sys
reps = 1000
repslist = list (range (reps))

def forLoop ():
    res = []
    for x in repslist:
        res.append (abs (x))
    return res

def listComp ():
    return [abs (x) for x in repslist]

def mapCall ():
    return list (map (abs, repslist))

def genExpr ():
    return list (abs (x) for x in repslist)

def genFunc ():
    def gen ():
        for x in repslist:
            yield abs (x)
    return list (gen ())'''

'''def bestof (reps, func, *pargs, **kargs):   # самое быстрое время прогона среди всех прогонов
    best = 2 ** 32                          # время, с которым сравнивают (132 года)
    for i in range (reps):                  
        start = timer ()                    
        ret = func (*pargs, **kargs)        
        elapsed = timer () - start          
        if elapsed < best:                  # если время прогона меньше эталонного,
            best = elapsed                  # то сделать его эталонным
    return (best, ret)'''                      # вернуть лучшее время, результат функции

#for test in list ((forLoop, listComp, mapCall, genExpr, genFunc)): # !!!!!!! сделал сам
    #print (test.__name__,':',timer (test))
    #print (test.__name__,':', round(timer (test), 3))'''

'''forLoop : 0.30033259999618167
listComp : 0.2247819999975036
mapCall : 0.1836295000030077
genExpr : 0.42523919999803184
genFunc : 0.42533019999973476'''

'''forLoop : 0.31
listComp : 0.22
mapCall : 0.16
genExpr : 0.44
genFunc : 0.45'''

'''for test in (forLoop, listComp, mapCall, genExpr, genFunc):
    (bestof, (total, result)) = timer.bestoftotal (5, 1000, test)       # не работает
    print ('%-9s: %.5f => [%s...%s]' % (test.__name__, bestof, result [0], result [-1]))'''

'''import time, sys
timer = time.perf_counter if sys.platform [:3] == 'win' else time.time  # вынесли из функции запуск счётчика времени

def total  (reps, func, *pargs, **kargs):   # суммарное время выполнения функции reps раз
    repslist = list (range (reps))          # количество прогонов
    start = timer ()                        # засечь время начала
    for i in repslist:                      # начать прогон
        ret = func (*pargs, **kargs)        # результат функции
    elapsed = timer () - start              # подсчитать время конца - время начала
    return (elapsed, ret)'''                   # написать время прогона, результат

#min (total (1000, str.upper, 'spam') for i in range (50))  # !!!!!!! генератор

'''def bestoftotal (reps1, reps2, func, *pargs, **kargs):
    return bestoftotal (reps1, total, reps2, func, *pargs, **kargs)''' # лучшее время из reps1 запусков (суммарное время reps2 запусков func)) ???

#import timer                               # если бы делали это в другом файле, то импортировали бы все функции, либо отдельную
#timer.total (1000, pow, 2, 1000) [0]       # соответственно, вызываем конкретную функцию

#print (total (1000, pow, 2, 1000) [0])             # 0.0006205000000818472 ??? что означает [0]?
#print (bestof (1000, str.upper, 'spam'))           # (9.999985195463523e-08, 'SPAM')
#print (bestof (50, total, 1000, str.upper, 'spam')) # (7.590000018353749e-05, (6.540000003951718e-05, 'SPAM'))
#print (bestoftotal (50, 1000, str.upper, 'spam'))

'''if sys.version_info [0] >= 3 and sys.version_info [1] >= 3:
    timer = time.perf_counter () 
else:
    timer = time.clock if sys.platform [:3] == 'win' else time.time'''

#print (sys.version_info)    # sys.version_info(major=3, minor=13, micro=0, releaselevel='final', serial=0)

#import timeit
#print (min (timeit.repeat (stmt='[x ** 2 for x in range (1000)]', number=1000, repeat=5)))  # !!! 0.06053959999917424, показывает лучшее время среди прогонов

#import timeit
#print(min (timeit.repeat(number=10000, repeat=3, stmt='L=[1, 2, 3, 4, 5]\nfor i in range (len(L)): L[i] +=1')))   # 0.003525800000716117

#import timeit
#print (min (timeit.repeat (number=1000, repeat=3, stmt='L=[1, 2, 3, 4, 5]\nfor i in range (len(L)): L[i] +=1')))

'''from timeit import repeat
min (repeat (number=1000, repeat=3,
setup='from mins import min1, min2, min3\n' # проще говоря, то, что в setup не будет считаться во времени, не работает ??? 
'vals=list (range (1000))',
stmt= 'min3 (*vals)'))'''

'''import timeit
print (max (timeit.repeat (number=1, repeat=3, stmt='L=[1, 2, 3, 4, 5]\nfor i in range (len(L)): L[i] += 1')))  # !!!
#распечатать лучшее суммарное время, которое необходимо для выполнения теста 1000 раз 3 прогона'''

#import timeit
#print (timeit.timeit (stmt='[x ** 2 for x in range (1000)]', number = 1000)) # 0.02126999999745749 суммарное время
#print (timeit.Timer (stmt='[x ** 2 for x in range (1000)]'). timeit (1000)) # !!!!!! 0.06063930000527762 API-интерфейс класса модуля 

#print (timeit.repeat (stmt='[x ** 2 for x in range (1000)]', number=1000, repeat=10)) # !!!!! [0.059721400000853464, 0.060011799998392235, 0.06055170000036014]
# timerit.repeat (stmt='...' (выражение), number=... (сколько раз прогнать), repeat=... (сколько прогонов)) расположение number и repeat не имеет значения
# возвращает список, дающий суммарное время, которое заняло выполнение теста number раз для каждого из прогонов repeat

'''def testcase ():
    y = [x ** 2 for x in range (1000)]  # вызываемые объекты или строки кода

print (min (timeit.repeat (stmt=testcase, number=1000, repeat=3)))''' # !!!!! 0.05961369999931776, выведение тест-кейса за границы выражения

#print (timeit.repeat (stmt='def forLoop ():\n    res = []\n    for x in range (10):\n        res.append (abs (x))\n    return res', number=100000, repeat=1))
# !!!!! сам сделал (не забывать делать переносы строк и 4 пробела)

'''def tf ():
    for test in list ((forLoop, listComp, mapCall, genExpr, genFunc)):
        test ()

print ((timeit.repeat (stmt=tf, number=1000)))'''   # [0.1928922999995848, 0.2008769999993092, 0.19985079999969457, 0.1996925999992527, 0.19861479999963194]

#import timeit
'''res = []
def tf ():
    for test in list ((forLoop, listComp, mapCall, genExpr, genFunc)):  # сам сделал
        for less in range (1):
            best = 2 ** 4
            start = time.perf_counter ()
            test ()
            elapsed = time.perf_counter () - start
            if elapsed < best: 
                best = elapsed
    res.append (best)

print ((timeit.repeat (stmt=tf, number=1000)))'''

'''def f1 (a, b): print (a, b)
def f2 (a, *b): print (a, b)
def f3 (a, **b): print (a, b)
def f4 (a, *b, **c): print (a, b, c)
def f5 (a, b=2, c=3): print (a, b, c)'''
#def f6 (a, b=2, *c): print (a, b, c)

#f1 (1, 2)
#f1 (b=2, a=1)
#f2 (1, 2, 3)            # !!! 1 (2, 3)
#f3 (1, x=2, y=3)        # !!! 1 {'x': 2, 'y': 3}
#f4 (1, 2, 3, x=2, y=3)  # ! 1 (2, 3) {'x': 2, 'y': 3}
#f5 (1)
#f5 (1, 4)
#f6 (1)                   # !!! 1 2 () 
#f6 (1, 3, 4)             # !!! 1 3 (4,)

'''import math
import timeit

#4 разных способа построения 

def forLoop ():
    res = []
    for x in [2, 4, 9, 16, 25]:
        res.append (math.sqrt (x))
    return res

print (list (math.sqrt (x) for x in [2, 4, 9, 16, 25]))
print (list (map (math.sqrt, [2, 4, 9, 16, 25])))
print (list (math.sqrt (x) for x in [2, 4, 9, 16, 25]))

#подсчёт времени всех 4 способов через timeit.repeat

print (timeit.repeat ('def forLoop ():\n    res = []\n    for x in [2, 4, 9, 16, 25]:\n        res.append (math.sqrt (x))\n    return res', number=1000000, repeat=1))
print (timeit.repeat ('[pow (x, .5) for x in [2, 4, 9, 16, 25]]', number=1000000, repeat=1))
print (timeit.repeat (stmt=str (list (map (math.sqrt, [2, 4, 9, 16, 25]))), number=1000000, repeat=1))  # !!!!!! надо перевести в строку, тогда получится
print (timeit.repeat (stmt=str (list (math.sqrt (x) for x in [2, 4, 9, 16, 25])), number=1000000, repeat=1))

# Подсчёт времени другим способом

import time
def timer (func, *args):              
    start = time.perf_counter ()             # !!!!! упрощенная функция измерения времени
    for i in range (1000000):
        func (*args)
    return time.perf_counter () - start # СУММАРНОЕ истекшее время в секундах извлекает значения времени из модуля Python по имени time и вычитает системное время начала из времени останова после выполнения 1000 вызовов переданной функции с переданными инструментами последнее время минут время старта (просто)

#print (timer (pow, 2, 1000))

import math
repslist = [2, 4, 9, 16, 25]
def forLoop ():
    res = []
    for x in repslist:
        res.append (math.sqrt (x))
    return res

def listComp ():
    return [math.sqrt (x) for x in [2, 4, 9, 16, 25]]

def mapCall ():
    return list (map (math.sqrt, repslist))

def genExpr ():
    return list (math.sqrt (x) for x in repslist)

def genFunc ():
    def gen ():
        for x in repslist:
            yield math.sqrt (x)
    return list (gen ())

for test in list ((forLoop, listComp, mapCall, genExpr, genFunc)): # !!!!!!! сделал сам
    print (test.__name__,':',timer (test))'''

'''def countdown (x):       # нашёл в интернете
    print (x)
    if x == 0:
        print ('stop')
    else:
        countdown (x - 1)

countdown (5)'''

'''import small
small.x [0] = 42        # просто ссылка

from small import x     # полное копирование (здесь и в другом файле - это совершенно разные вещи)
x [0] = 42'''

#763

'''print ('I  m:', __name__)

def minmax (test, *args):           # lessthan...
    res = args [0]                  #4
    for arg in args [1:]:           #2 
        if test (arg, res):         #lessthan (2, 4)
            res = arg               # 4, 2
        return res                  # ничего не возвращать
def lessthan (x, y): return x < y   # 2 < 4
def grtrthan (x, y): return x > y   # 4 > 2

if __name__ == '__main__':
    print (minmax (lessthan, 4, 2, 1, 5, 6, 3))
    print (minmax (grtrthan, 4, 2, 1, 5, 6, 3))'''

'''def commas (N):
    digits = str (N)
    assert digits.isdigit ()                                 # проверка, что введена цифра
    result = ''
    while digits:
        digits, last3 = digits [:-3], digits [-3:]           # с начала до последних 3 цифр, с последних 3 цифр до начала
        result = (last3 + ',' + result) if result else last3 # !!!!!! с последних 3 цифр до начала + , + дальше опять следующие цифры с конца
    return result

def money (N, numwidth=0, currency='S'):
    sign = '-' if N else ''
    N = abs (N)
    whole = commas (int (N))            
    fract = ('%.2f' % N) [-2:]                      #!!!!!
    number = '%s%s.%s' % (sign, whole, fract)       #!!!!!
    return '%s%*s' % (currency, numwidth, number)   #!!!!!

if __name__ == '__main__':
    def selftest ():
        tests = 0, 1
        tests += 12, 123, 1234, 12345, 123456, 1234567
        tests += 2 ** 32, 2 ** 100
        for test in tests:
            print (commas (test))
        print ('')
        tests = 0, 1, -1, 1.23, 1., 1.2, 3.14159
        tests += 12.34, 12.344, 12.345, 12.346
        tests += 2 ** 32, (2 ** 32 + .2345)
        tests += 1.2345, 1.2, 0.2345
        tests += -1.2345, -1.2, -0.2345
        tests += -(2 ** 32), - (2 ** 32 + .2345)
        tests += (2 ** 100), - (2 ** 100)
        for test in tests:
            print ('%s [%s]' % (money (test, 17), test))
    import sys
    if len (sys.argv) == 1:
        selftest ()
    else:
        print (money (float (sys.argv [1]), int (sys.argv [2])))'''

#766

'''from money import money                                                      # пример устарел
X = 54321.987
print (money (X), money (X, 0, ''))
print (money (X, currency=u'\xA3'), money (X, currency=u'\u00A5'))
print (money (X, currency=b'\xA3'.decode ('latin-1')))
print (money (X, currency=u'\u20AC'), money (X, 0, b'\xA4'.decode ('iso-8859-15')))
print (money (X, currency=b'\xA4'.decode ('latin-1')))'''

'''import locale
locale.setlocale(locale.LC_ALL, '')     #по умолчанию будут рубли, но если вставить "English_United States.1252", то будет доллар
x = 54321.987
print (locale.currency (x))'''

'''import sys
print (sys.path)    # показывает списки импортирования
sys.path.append ('C:\\sourcedir')
import string'''

# или так

'''sys.path = [r'd:\temp']                  # изменение пути поиска модулей (только для этого процесса)
sys.path.append ('c:\\lp5e\\examples')
sys.path.insert (0, '...')'''

'''seplen = 170
sepchr = '-'

def listing (module, verbose=True):
    sepline = sepchr * seplen               # просто граница в виде большого количества тире (60 раз по минусу)
    if verbose:
        print (sepline)
        print ('name:', module.__name__, 'file:', module.__file__)
        print (sepline)

    count = 0
    for attr in sorted (module.__dict__):
        print ('%02d) %s' % (count, attr), end = '')
        if attr.startswith ('__'):
            print ('<built-in name>')
        else:
            print (getattr (module, attr))      # или getattr (module, module.__dict__)
        count += 1

    if verbose:
        print (sepline)
        print (module.__name__, 'has %d names' % count)
        print (sepline)

if __name__ == '__main__':
    import task

listing (task)'''

'''import types

def status (module):                                    # 9 написать reloading такой-то модуль
    print ('reloading ' + module.__name__)

def tryreload (module):                                 # 10 перезагружаем модуль 
    try:
        import importlib
        importlib.reload (module)
    except: 
        print ('FAILED: %s' % module)                   # на всякий случай, если не сможем, то тогда написать об ошибке

def transitive_reload (module, visited):                # 8 
    if not module in visited:                           # 9 если у нас нет модуля в visited,
        status (module)                                 # 9 тогда 
        tryreload (module)                              # 10 
        visited [module] = True                         # так как у нас пустой словарь, то здесь мы добавляем к этому словарю, что модуль = True
        for attrobj in module.__dict__.values ():       # 11 погнали по списку имен модуля 
            if type (attrobj) == types.ModuleType:      # 12 если тип - динамический
                transitive_reload (attrobj, visited)    # 13 тогда перезагрузить 

def reload_all (*args):                             # 6 запускаем его, аргументы - это будут имя 2-го параметра.          
    visited = {}                                    # создаём пустой словарь
    for arg in args:                                # 7 погнали по 1 пункту 
        if type (arg) == types.ModuleType:          # если у нас тип этого аргумента - динамический тип, тогда
            transitive_reload (arg, visited)        # 8 перешли к transitive_reload

def tester (reloader, modname):                     # 2 запустить его
    import importlib, sys                           # 3 импортировать перезагрузчик
    if len (sys.argv) > 1: modname = sys.argv [1]   # 4 если количество символов (длина) параметра командной строки (то есть имен импортирования или просто имен функций) > 1, тогда reloadall будет означать 2-ой параметр

    module = importlib.import_module (modname)      # 5 тогда module означает динамическое импортирование имени параметра, который 2-ой по порядку

    reloader (module)                               # 6 запускаем reload_all от этого динамического 2-го имени параметра

if __name__ == '__main__':                          # 1 если есть имена верхнего уровня (которые имеют атрибут __main __)
    tester (reload_all, 'reloadall')                # 2 тогда запустить tester'''

'''def countLines (name):               # стандартный вариант
    file = open (name)
    return len (file.readlines ())

def countChairs (name):
    return len (open (name).read ())

def test (name):
    print (countLines (name))
    print (countChairs (name))

test ('Вопросы.txt')'''

'''def count_lines (name): return sum (+1 for line in open (name))              # !!!!! супер простой стандартный вариант
def count_numbers (name): return sum (len (line) for line in open (name))

def test (name):
    print (count_numbers (name))
    print (count_lines (name))

test ('Вопросы.txt')'''

'''def count_numbers (name):                # мой вариант
    file = open (name)
    number_of_symbols = 0
    for liness in file.readlines ():
        number_of_symbols += len (liness)
    return number_of_symbols

def count_lines (name):
    file = open (name)
    return len (file.readlines ())

def test (name):
    print (count_numbers (name))
    print (count_lines (name))

test ('Вопросы.txt')'''

'''def countnumbers (name):
    number_of_symbols = 0
    for line in open (name):
        number_of_symbols += len (line)
    return number_of_symbols

def countnumbers (name): return sum (len (line) for line in open (name))

def countLines (name): 
    for line in open (name): 
        return len (line)                   # вернуть количество строк

def test ():
    file = input ('Введите название файла:')
    print (countnumbers (file))
    print (countLines (file))

test ()

def countChars (file):
    file = input ('Введите название файла:')
    number_of_symbols = 0
    for file.readlines () in open (file):
        number_of_symbols += len (str (file.readlines ()))
    print (number_of_symbols)

def test ():
    file = input ('Введите название файла:')
    if file:
        countLines (file)
        countChars (file)

test ()'''

'''import math
from decimal import *

def calculating ():
    figure = float (input ('Введите число в квадратных метрах:'))  

    print ((figure) / 1000000, 'км2')               # 1

    getcontext().prec = 1
    test = Decimal (figure) / 1000000

    print (test, 'км2')
    print ((round (figure / 1000000, 3)), 'км2')    # 2 
    print ('%.3f' % (figure / 1000000), 'км2')      # 3
    print (format (test, '.2f'))                    # 4
    print ((test).normalize ())                     # 5                     

calculating ()

#ks = 0.0123456
#print ('{1:.2f}'.format (ks))'''

'''
class Employee:
    def __init__ (self, name, salary=0):
        self.name = name
        self.salary = salary
    def giveRaise (self, percent):
        self.salary = self.salary + (self.salary * percent)
    def work (self):
        print (self.name, 'does stuff')
    def __repr__ (self):
        return '<Employee: name=%s, salary=%s>' % (self.name, self.salary)  # 5. вернуть <Employee: name=Pat, salary=0>
    
class Chef (Employee):
    def __init__ (self, name):
        Employee.__init__ (self, name, 50000)
    def work (self):
        print (self.name, 'makes food')

class Server (Employee):
    def __init__ (self, name):
        Employee.__init__ (self, name, 40000)           # 4. выполнить Employee.__init__ от 'Pat',
                                                        # 6. переопределить пришедший Employee.__init__ от 'Pat' (вместо salary=0 будет 40000)
    def work (self):
        print (self.name, 'interfaces with customer')

class PizzaRobot (Chef):
    def __init__ (self, name):
        Chef.__init__ (self, name)
    def work (self):                            # 9. распечатать Bob makes pizza
        print (self.name, 'makes pizza')

if __name__ == '__main__':
    bob = PizzaRobot ('Bob')
    print (bob)
    bob.work ()
    bob.giveRaise (0.20)
    print (bob); print ()

    for klass in Employee, Chef, Server, PizzaRobot:
        obj = klass (klass.__name__)
        obj.work ()'''

'''
from employees import Employee, Chef, PizzaRobot, Server

class Customer:
    def __init__ (self, name):
        self.name = name
    def order (self, server):
        print (self.name, 'orders from', server)            # 7. распечатать Homer orders from 6. То есть 'Homer orders from <Employee: name=Pat, salary=40000>'
    def pay (self, server):
        print (self.name, 'pays for item to', server)       # 12. Homer pays for item to 'Homer orders from <Employee: name=Pat, salary=40000>'

class Oven:
    def bake (self):
        print ('oven bakes')

class PizzaShop:
    def __init__ (self):
        self.server = Server ('Pat')    # 3. выполнить Server ('Pat')
        self.chef = PizzaRobot ('Bob')
        self.oven = Oven ()
    def order (self, name):
        customer = Customer (name)
        customer.order (self.server)    # 2. выполнить Customer ('Homer').order от 3. 
        self.chef.work ()               # 8. PizzaRobot ('Bob').work () то есть 9. то есть 'Bob makes pizza'
        self.oven.bake ()               # 10. распечатать 'oven bakes'
        customer.pay (self.server)      # 11. выполнить customer.pay от 'Homer orders from <Employee: name=Pat, salary=40000>'

if __name__ == '__main__':
    scene = PizzaShop ()
    scene.order ('Homer')           # 1. выполнить PizzaShop().order ('Homer')
    print ('...')
    scene.order ('Shaggy')
    '''