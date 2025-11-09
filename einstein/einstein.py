def main():
    mass= int(input("enter the mass: "))
    mass= energy(mass)
    print(mass)

def energy(m):
    e =m*(300000000**2)
    return e

main()
