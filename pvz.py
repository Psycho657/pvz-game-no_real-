import random

zombies = ["Zombie normal", "Zombie cono", "Zombie cubeta"]
nm_zmb = [1, 2, 3]
kills = 0
print("Bienvenido, escoge un numero del 1-3 para eliminar a los zombies!")

while True:
        zombie = random.choice(zombies)
        ele_zmb = random.choice(nm_zmb)
        print("¡Un", zombie,"se acerca!, adivina el numero que escogio el zombie(1, 2, 3) para eliminarlo!")
        while True:
                try:
                        ele_tu = input("Elige tu numero(1,2,3,salir): ")
                        if ele_tu.lower() == "salir":
                                print("saliendo...")
                                exit()
                        ele_tu = int(ele_tu)

                        if 1 <= ele_tu <= 3:
                                break
                        else:
                                        print("Mal bro")
                except ValueError:
                        print("Eso no es un numero")
                        continue
        print("La eleccion del zombie:", ele_zmb)
        if ele_zmb == ele_tu:
                kills += 1
                print("Kills:", kills)
                print("Eeaa lo eliminaste bro")
        else:
                print("Te elimino el zombie bro :(")
        if kills == 10:
                print("GANASTEEE")
                break

