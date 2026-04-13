acl = input("Ingrese número de ACL: ")

if acl.isdigit():
    acl = int(acl)

    if (1 <= acl <= 99) or (1300 <= acl <= 1999):
        print("ACL Estándar")
    elif (100 <= acl <= 199) or (2000 <= acl <= 2699):
        print("ACL Extendida")
    else:
        print("No corresponde a una ACL")
else:
    print("Error: Debe ingresar un número válido")
