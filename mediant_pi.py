import fractions
import math

def mediant_fraction(x, y):
    return fractions.Fraction(x.numerator + y.numerator, x.denominator + y.denominator)


def compute_pi_approximation(limit):
    approximations = []
    x = fractions.Fraction(0, 1)
    y = fractions.Fraction(1, 1)
    while True:
        m = mediant_fraction(x, y)
        if m < fractions.Fraction(math.pi):
            approximations.append(m)
            x = m  # Move to the right
        else:
            y = m  # Move to the left
        if m.denominator > limit:
            break
    return approximations


if __name__ == '__main__':
    precision_limit = int(input('Enter the precision limit (denominator): '))
    approximations = compute_pi_approximation(precision_limit)
    print("Approximations of pi up to a denominator limit of {}:".format(precision_limit))
    for approx in approximations:
        print(approx)