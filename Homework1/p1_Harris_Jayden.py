import math
import matplotlib.pyplot as plt
import numpy as np

NUM_POINTS = 150
DEFAULT_MARGIN = 4.0
MIN_MARGIN = 2.0


def compute_domain(a, b, c):

    discriminant = b**2 - 4 * a * c

    if discriminant < 0:
        x_opt = -b / (2 * a)
        return x_opt - DEFAULT_MARGIN, x_opt + DEFAULT_MARGIN

    if discriminant == 0:
        x1 = -b / (2 * a)
        return x1 - DEFAULT_MARGIN, x1 + DEFAULT_MARGIN

    sqrt_discriminant = math.sqrt(discriminant)
    x1 = (-b - sqrt_discriminant) / (2 * a)
    x2 = (-b + sqrt_discriminant) / (2 * a)
    lower, upper = min(x1, x2), max(x1, x2)
    margin = max(MIN_MARGIN, (upper - lower) * 0.5)
    return lower - margin, upper + margin

#solves quadratic equation
def solve_and_report(a, b, c):

    discriminant = b**2 - 4 * a * c

    if discriminant < 0:
        print('no real solutions')
    elif discriminant == 0:
        x1 = -b / (2 * a)
        print(f'one solution: {x1:.5f}')
    else:
        sqrt_discriminant = math.sqrt(discriminant)
        x1 = (-b - sqrt_discriminant) / (2 * a)
        x2 = (-b - sqrt_discriminant) / (2 * a)
        print(f'two solutions: x1={x1:.5f} x2={x2:.5f}')

#plot
def plot_quadratic(a, b, c):

    x_min, x_max = compute_domain(a, b, c)
    x = np.linspace(x_min, x_max, NUM_POINTS)
    y = a * x**2 + b * x + c

    plt.figure()
    plt.plot(x, y, 'b.')
    plt.title('Quadratic function chart')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.show()

#this runs the loop until enter is pressed
def main():

    while True:
        a_input = input('Enter a: ')
        if not a_input:
            break
        a = float(a_input)
        b = float(input('Enter b: '))
        c = float(input('Enter c: '))

        solve_and_report(a, b, c)
        plot_quadratic(a, b, c)


if __name__ == '__main__':
    main()