'''class C1:
    def setname (self, who):        # класс
        self.who = who

I1 = C1 ()
I1.setname ('bob')
print (I1.__dict__)'''

'''class Rec: 
    pass

Rec.name = 'bob'
Rec.age = 40
print (Rec.name)
print (list (Rec.__dict__.keys ()))
print (Rec.__class__)
print (Rec.__bases__)'''

'''class Person:
    def __init__ (self, name, pay, job=None):
        self.name = name
        self.pay = pay
    def lastName (self):
        return self.name.split () [-1]
    def giveRaise (self, percent):
        self.pay = int (self.pay * (1 + percent))

class Manager (Person):
    def giveRaise(self, percent, bonus=.10):
        Person.giveRaise (self, percent + bonus)'''            # перегрузили метод суперкласса, добавив в него бонус

'''class Manager (Person):
    def __init__ (self, name, pay):
        Person.__init__ (self, name, mgr, pay)'''

'''if __name__ == '__main__':
    sue = Person ('Sue Jones', job = 'dev', pay = 100000)
    sue.giveRaise (.10)
    print ('Person: %s %s' % (sue.name, sue.pay))           # Person: Sue Jones 110000'''

'''def __getattr__ (self, attr):
    return getattr (self.Person, attr)'''

'''import shelve
db = shelve.open ('persondb')       # хранение в shelve
db[tom.name] = obj
db.close ()'''

'''import glob
glob.glob ('person')
print (open ('persondb.dir').read ())'''

'''sue = db ['Sue Jones']
sue.giveRaise (.10)
db['Sue Jones'] = sue
db.close ()'''

'''class Super:
    def method (self): ...
    def delegate (self):
        self.action ()          # делегирование методу класса от суперкласса

class Provider (Super):
    def action (self):

x = Provider ()
x.delegate () '''

#x.__dict__['data']

'''def classtree (cls, indent):
    print ('.' * indent + cls.__name__)         # код, как можно просмотреть классы в виде дерева
    for supercls in cls.__bases__:
        classtree (supercls, indent + 3)

def instancetree (inst):
    print ('Tree of %s' % inst)
    classtree (inst.__class__, 3)'''

'''import file
file.class.method.__doc__ # импортирование документации из файла file, класса class, метода класса method'''

'''class Number:
    def __init__ (self, start):
        self.data = start

    def __sub__ (self, other):              # встроенные методы перегрузки
        return Number (self.data - other)
    
x = Number (5)
Y = x - 2
print (Y.data)'''

'''class Indexer:
    def __init__(self, index):
        self.index = index

    def __getitem__ (self, index):
        return index * 2
    
x = Indexer (2)
print (x[2])

for i in range (5):
    print (x[i], end = ' ')'''

'''l = [5, 6, 7, 8, 9]
print (l[1:])
print (l[slice (2,4)])                  [7, 8]'''

'''class Indexer:
    def __init__ (self, index):
        self.index = index

    data = [5, 6, 7, 8, 9]
    def __getitem__ (self, index):
        return self.data[index]
    
x = Indexer ('spam') 
print (x[0])'''

'''class Indexer:
    def __init__ (self, index):
        self.index = index
    
    def __getitem__ (self, index):
        if isinstance (index, int):                     #!!!
            print ('indexing', index)
        else:
            print ('slicing', index.start, index.stop, index.step)

x = Indexer (99)
print (x[1:99:2])'''

'''class C:
    def __index__ (self):
        return 255

x = C ()
hex (C)
bin (C)
oct (x)'''

'''class StepIndex:
    def __getitem__ (self, i):
        return self.data [i]

x = StepIndex ()
x.data = 'spam'
print (x[1])

for item in x:
    print (item, end = ' ')'''

'''class Squares:
    def __init__ (self, start, stop):
        self.value = start - 1
        self.stop = stop

    def __iter__ (self):
        return self
    
    def __next__ (self):
        if self.value == self.stop:
            raise StopIteration
        self.value += 1
        return self.value ** 2
    
x = Squares (1, 5)
I = iter (x)
print (next (I))'''

'''class SkipObject:
    def __init__ (self, wrapped):
        self.wrapped = wrapped
    def __iter__ (self):
        return SkipObject (self.wrapped)'''
    
'''def gen (x):
    for i in range (x):
        yield i ** 2

g = gen (5)
print (list (g))'''     # без list будет выдавать 1 результат за раз

'''class Empty: 
    def __getattr_ (self, attrname):
        if attrname == 'age':
            return 40
        else:
            return AttributeError (atrrname)

x = Empty ()
x.age = 40
print (x.name)'''
    
'''class AccessControl:
    def __setattr__ (self, attr, value):
        if attr == 'age':
            self.__dict__ (attr) = value + 10               # контроль за назначением значений атрибутов
        else:
            raise AttributeError (attr + 'not allowed')

x = AccessControl ()
x.age = 40
x.age = 50
print (x.name)'''

'''class Callee:
    def __call__ (self, *pargs, **kargs):       # !!! переделывает, чтобы соответствовать вводным данным других функций
        print ('Called: ', pargs, kargs)

C = Callee ()
print (C (1, 2, 3))'''

'''class Wrapper:
    def __init__ (self, object):
        self.wrapped = object
    def __getattr__ (self, attrname):
        return getattr (self.wrapped, attrname)'''

'''class Spam:
    def doit (self, message):

object = Spam ()                # связанный метод     
object.doit ('hello, world')

object = Spam ()                # несвязанный метод (нет в Питон 3, там просто простые функции)
x = object.doit 
x ('hello, world')'''

'''for (key, value) in label.items:
    print ('{0:2} - {1}'.format (key, value))'''

'''def factory (aClass, *pargs, **kargs):
    return aClass (*pargs, **kargs)

class Spam:
    def doit (self, message):
        print (message)

class Person:
    def __init__ (self, name, job = None):
        self.name = name
        self.job = job

object = factory (Spam)
object2 = factory (Person, "Arthur King")           # фабричная функция
object3 = factory (Person, name = 'Brian')'''

'''def __attrnames__ (self):
    result == ''
    for attr in sorted (self.__dict__):
        result += 't%s = %s\n' % (attr, self.__dict__ [attr])       # просмотр словаря экземпляра
    return result
    
def __str__ (self):
    return '<Instance of %s, address %s: \n %s>' % (self.__class_.__name__, id (self, self.__attrnames__))'''

'''def __attrnames__ (self):
    result = ''
    for attr in dir (self):
        if attr [:2] == '__' and attr [-2:] == '__':
            print (result += '\t%s\n' % attr)
        else:
            result += '\t%s = %s\n' % (attr, getattr (self, attr))
    return result'''

'''above = ''
for super in aClass.__bases__:
    above += self.__listclass__ (super, indent + 4)'''

'''class D (B, C):
    attr = C.attr           # чтобы не думать, а знать, какой класс будет браться'''

'''class Limiter (object):
    __slots__ = ('age', 'name', 'job')  # слоты

x = Limiter ()
x.age = 40                  # для использования сначала надо присвоить значение
x.name = 'Brian'
x.help          # ошибка
setattr (x, 'job', 2)'''    # установили значение атрибута

#print (x.__slots__)         # извлечение слотов из экземпляра

'''class Properties (object):           # свойства
    def getage (self):
        return 40
    def setage (self, value):
        print ('set age: %s' % value)
        self._age = value
    

age = property (getage, setage, None, None)     # что-то неправильно
x.properties ()
print (x.age)'''

'''class AgeDesc (object):
    def __get__ (self, instance, owner):
        return 40
    def __set__ (self, instance, value):
        instance.__age = value

class Descriptors (object):
    age = AgeDesc ()                # направление другому классу (дескрипторы)

x = Descriptors ()'''

'''class Spam: 
    numInstances = 0
    def __init__ (self):
        Spam.numInstances = Spam
    Instances + 1'''

'''def smeth (x):              # статический метод (без экземпляра или класса)
    print ([x])

def cmeth (cls, x): 
    print ([cls, x])

smeth = staticmethod (smeth)    # метод класса (принимает имя класса)
cmeth = classmethod (cmeth)'''

'''class C:
    def act (self):
        print ('spam')

class D (C):
    def act (self):
        super.act ()        # заменяет ссылку на суперкласс 
        print ('eggs')

x = D ()
x.act ()'''

'''def catcher:
try:
    fetcher (x, 4)
except IndexError:
    print ('got exception')
print ('continuing')

catcher ()'''         

'''class AlreadyGotOne (Exception): # 3. запустить его
    pass

def grail ():                   # 2. у него запустить 3.
    raise AlreadyGotOne

try:
    grail ()                    # 1. запустить grail
except AlreadyGotOne:
    print ('got exception')     # 4. запустить исключение запуска'''

'''class MyError (Exception):
    def stuff (file):
        raise MyError ()
    
file = open ('data', 'w')
try:
    MyError.stuff (file)
finally:
    file.close ()
print ('not reached')'''

'''try:
    1/0
except Exception as x:
    print (x)

saveit = x
print (saveit)'''

#with open (r' C:\misc\data') as myfile:
#    for line in myfile:
#        print (line)'''

#'''with open ('data') as fin, open ('res', 'w') as fout:
#   for line in fin:
#        if 'some key' in line:
#            fout.write (line)'''

#'''with open ('script1.py') as f1, open ('script2.py') as f2:
#    for (lineum, (line1, line2)) in enumerate (zip (f1, f2)):
#        if line1 != line2:
#            print ('%s\n%r\%n%r' % (lineum, line1, line2))'''

'''try:
    f = open ('nonesuch.txt')
except IOError as V:
    if V.errno == 2:
        print ('No such file')
    else:
        raise ...'''
    
'''class FormatError (Exception):
    def __init__ (self, line, file):
        self.line = line
        self.file = file

def parser():
        raise FormatError (42, file = 'spam.txt')
    
try:
    parser ()
except FormatError as x:
    print ('Error as: %s %s' % (x.file, x.line))'''

'''class FormatError (Exception):
    logfile = 'formaterror.txt'
    def __init__ (self, line, file):
        self.line = line
        self.file = file
    
    def logerror (self):
        log = open ('self.logfile', 'a')
        print ('Error at:', self.file, self.line, file = log)
    
def parser ():
    raise FormatError (40, 'spam.txt')

if __name__ == '__main__':
    try:
        parser ()
    except FormatError as exc:
        exc.logerror ()'''

'''def action2 ():
    print (1+ [])

def action1 ():
    try:
        action2 ()
    except TypeError:
        print ('inner try')     # только последний try, на более верхний try не переходит

try:
    action1 ()
except TypeError:
    print ('outer try')'''

#ord ('a')       # даёт 2-ое значение
#hex (97)        # даёт 16-ое значение
#chr (97)        # 

'''B = b'spam'
str (B, encoding = 'ASCII')'''

#C = bytearray (S, 'latin-1')

#open ('latindata', 'w', encoding = 'latin-1').write (s)

#open ('latin-1', 'r', encoding = 'latin-1').read()

'''S = 'Burger all down here on earth'
re.match ('(.*) down (.*) on (.*)', S).groups ()'''     # поиск по значению

'''from struct import struct
f = open ('data.bin', 'wb')
data = pack ('>i4sh', 7, b'spam', 8)
F.write (data)
F.close ()'''

'''import re
text = open ('1.xml').read ()
found = re.findall ('<title>(.*)</title>', text)        # модуль сравнения
for title in found:
    print (title)'''

'''import sys
f = open ('1.html', encoding = 'utf-8')         # нахождение непонятного символа !!!!!
t = f.read ()
for (i, c) in enumerate (t):
    try:
        x = c.encode (encoding = 'ascii')
    except:
        print (i, sys.exc_info () [0])'''

'''class Person:
    def __init__ (self, name):          # свойства
        self.name = name
    def getName (self):
        print ("Fetch")
        return self.name
    def setName (self, value):
        self.__name = value
    def delName (self):
        del self.__name

name = property (Person.getName, Person.setName, Person.delName, 'name property docs')

Bob = Person ('Bob Smith')
print (Bob.name)
Bob.name = 'Robert'
del Bob.name'''

'''def getx (self):
    return self.value ** 2

x = property (getx, setx)'''

'''class Person:
    def __init__ (self, name):
        self.name = name

    @name.settler
    def name (self, value):
        self.__name = value

bob.name = 'Robert'''     # запускает метод setter свойства name

'''class Descriptor:
    'docs'
    def __get__ (self, instance, owner): ...        # классы с любым таким именем считаются дескриптором
    def __set__ (self, instance, value): ...
    def __delete__ (self, instance): ...'''

'''class Descriptor:
    def __get__ (self, instance, owner):
        print (self, instance, owner, sep = '\n')

class Subject:
    attr = Descriptor ()

x = Subject ()
x.attr ()'''

'''class D:
    def __get__ (*args):
        print ('get')
    
class C:
    a = D ()

x = C ()'''

'''class D:
    def __get__ (*args):
        print ('get')
    def __set__ (*args):
        raise AttributeError ('cannot set')

class C:
    a = D ()

x = C ()
x.a = 99'''

'''class Descriptor:
    def __init__ (self, start):
        self.value = start
    def __get__ (self, instance, owner):        # дескриптор
        return self.value ** 2
    def __set__ (self, instance, value):
        self.value = value

class Client1:
    x = Descriptor (3)

class Client2:
    x = Descriptor (32)

c1 = Client1 ()
c2 = Client2 ()
print (c1.x)
c1.x = 4
print (c1.x)
print (c2.x)'''

'''class Catcher:
    def __getattr__ (self, name):
        print ('Get: %s' % name)
    def __setattr__ (self, name, value):
        print ('Set: %s %s' % (name, value))

x = Catcher ()
x.job
x.pay
x.pay = 99'''

'''def annotate (text):
    def decorate (func):
        func.label = text
        return func
    return decorate

@annotate ('spam date')
def dpam (a, b):
    return a + b

spam.label = 'spam data'''

#@rangetest (a=(1, 5), c = (0.0, 1.0))

'''def extras (Class):
    if required ():
        Class.extra = extra

class Client1:
    extras (Client1)'''                # управляющая функция

'''def extra (self, arg):
    class Extras (type):
        def __init__ (Class, classname, superclasses, attributedict):       # метаклассы
            if required ():
                Class.extra = extra

class Client1 (metaclass = Extras): ...

x = Client1 ()
x.extra ()'''

'''class A (type):
    def __getitem__ (cls, i):       # наследование в метаклассе
        return cls.data [i]

class B (metaclass = A):
    data = 'Spam'

B [0]
I = B ()'''

'''import sys
print (sys.version)'''