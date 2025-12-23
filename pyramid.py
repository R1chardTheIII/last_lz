import math
def V_of_pyramid (S1, S2, h):
    if S1 < 0 or S2 < 0 or h < 0:
        return "Не могут быть отрицательными"
    V_of_usech_pyramid =  (1/3) * h * (S1 + S2 + math.sqrt(S1 * S2))
    return V_of_usech_pyramid
def main():
    S1 = float(input('Введите площадь верхнего основания :'))
    S2 = float(input('Введите площадь нижнего основания :'))
    h = float(input('Введите высоту пирамиды :')) 
    V_of_usech_pyramid = V_of_pyramid (S1, S2, h)
    print(f"Объем усеченной пирамиды: {V_of_usech_pyramid}")

if __name__ == '__main__':
    main()