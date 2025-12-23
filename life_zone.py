import math 
#---------------------------------------------------------------
lsun = 3.86 * 10**33
def life (Lstar):
    dau = lambda lstar : math.sqrt(lstar/lsun) * 149597870700
    return dau(Lstar)
def main(): 
    lstar = int(input('Введите показатель (светимость) звезды:'))
    print(life(lstar), 'средний радиус обитаемой зоны')
#---------------------------------------------------------------      
if __name__ == '__main__':
    main()