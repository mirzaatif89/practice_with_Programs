# DEFINATION FIRST



# CONTEXT MANGER AK AYSSA CINSTRUCTOR HOTA HA JO RECOURCES MANAGEMENT KO ASAN BNATI HA MEAN DATABASE KO 
# MANAGE KRNY ME ASANI FRAHAM KRTI HA OR ISKO HM "WITH" KEYWORD K ZARIYE USE KRTY HAIN

# for write:
with open('contextmanger.txt', 'w')as contextmanger:
    contextmanger.write('This is the python programming ')
    contextmanger.write('USED FOR MULTIPLE PROJECT IN INFORMATION TECHNOLOGY FIELDS')


# for appand:
with open('contextmanger.txt', 'a+')as contextmanger:
    name= str(input("enter your name is :"))
    contextmanger.write(name)

