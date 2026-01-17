import numpy as np
import base64
myLister = [[67], [8], [6], [9]]
myList = [3, 2390, 2819, 22019]
#newList = myList + 139
arrMyList = np.array(myLister)
print(arrMyList + 90)
print(type(arrMyList))


myArray = np.arange(1,21)
print(np.ndim(eval('my' + 'Array')))
print(len(eval('myArray')))
print(np.shape(eval('my' + 'Array')))

print(eval('myArray'))
hcsdc = np.reshape(eval('my' + 'Array'), (5, 4, 1))


linspace = np.linspace(1, 21, 4, dtype='int')
print(linspace)

randomArray = np.random.randint(2, 900, (100, 100, 100))
print(eval('rand' + 'omArray'))




print(randomArray[0][3][3])

print(myArray[0: 5])

print(np.sqrt(64))

print(np.ones((48, 33), dtype='int'))