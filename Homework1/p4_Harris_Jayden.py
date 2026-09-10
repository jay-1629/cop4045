import math
import matplotlib.pyplot as plt

TABLE_COLUMN_WIDTH = 10

def plot_function(fun_str, domain, ns):

    xmin, xmax = domain
    step = (xmax - xmin) / (ns - 1)
    xs = [xmin + i * step for i in range(ns)]

    ys = []
    for x in xs:
        y = eval(fun_str)
        ys.append(y)

    header = '{:>{width}} {:>{width}}'.format(
        'x', 'y', width=TABLE_COLUMN_WIDTH)
    print(header)
    print('-' * len(header))
    for x, y in zip(xs, ys):
        row = '{:>{width}.4f} {:>+{width}.4f}'.format(
        x, y, width=TABLE_COLUMN_WIDTH)
        print(row)

    plt.figure()
    plt.plot(xs, ys, 'b.-')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title(fun_str)
    plt.show()


fun_str = input('Enter function with variable x: ')
ns = int(input('Enter number of samples": '))
xmin = float(input('Enter xmin: '))
xmax = float(input('Enter xmax: '))
plot_function(fun_str, (xmin, xmax), ns)
