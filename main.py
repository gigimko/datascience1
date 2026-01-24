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

sampleArray = np.array([329, 239, 209, 328, 2380, 298 , 238])

print(sampleArray[0:4])

print(sampleArray[:5])
print(sampleArray[2:])
print(sampleArray[::-1])

my2DArray = np.array([[23, 3489, 34892], [328928, 2398, 32890]])
print(my2DArray)

print(my2DArray[0:4, 2:3])

#Create a 7x7 array and slice the middle 3x3 section
print('new output _______________')

bigArray = np.arange(1, 50).reshape(7,7)
print(bigArray)
inp = '2:5'
print('other output _______________')
print(eval(f'bigArray[{inp}, {inp}]'))
def even(n):
    return n % 2 == 0
myOneDimensionalArrayTest = np.array([97665, 8972, 89, 8909, 89987])
#print(myOneDimensionalArrayTest % 2 == 0)
print(myOneDimensionalArrayTest[myOneDimensionalArrayTest > 1000])
print(myOneDimensionalArrayTest[[0, 3, 4, 2]])
myFunListForAllToEnjoyTestYayEnjoyMyList = [1, 2, 3, 4, 5]
temporary = []
addition = 2
for item in myFunListForAllToEnjoyTestYayEnjoyMyList:
    temporary.append(item + addition)
myFunListForAllToEnjoyTestYayEnjoyMyList = temporary
print(myFunListForAllToEnjoyTestYayEnjoyMyList)