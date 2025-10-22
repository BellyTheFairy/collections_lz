import numpy as np    #импортируем библиотеки
import matplotlib.pyplot as plt            

x = np.linspace(0,10,150)                   #задаем область определения функции
y = 2 * x ** 3 - 7 * x ** 2 + 5 * x - 1     #функция
plt.plot(x, y)                              #создание графика
plt.show()    