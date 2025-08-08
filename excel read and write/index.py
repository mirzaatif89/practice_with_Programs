#write file
f=open('readandwrite.txt', 'a+')
city= input('Enter the city name: ')
f.write(city+ '\n' )
f.close()
f=open('readandwrite.txt','r')
print(f.read())
f.close()

