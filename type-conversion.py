"""
x = input('1. Sayıyı giriniz: ')
y = input('2. Sayıyı giriniz: ')

print(int(x) + int(y))
"""
# Tür dönüşümleri ile ilgili bir örnek yapalım. Kullanıcıdan iki sayı alıp bu sayıları toplayalım. Ancak kullanıcı 
# sayıları string olarak girecek. Bu yüzden bu string ifadeleri int tipine dönüştürmemiz gerekecek.


x = 4 #int
y = 300 #int
name = "Ege" #string
isOnline = False #bool
isOnline = int(isOnline)


print('X değeri' ,type(x))
print('name değeri' ,type(name))
print('Onlinemı' ,type(isOnline))
print('Tür dönüştürülüyor...')

# Tür dönüşümü sonradanda yapılabilir örneğin: X verisi int şimdi onu float yapacağız.

x = float(x) 
print('X değeri' ,type(x))


result = x + y 
print(result)
print('Result değeri' ,type(result))



#Bool veriside dönüştürülebilir örneğin:

isOnline = True #bool
isOnline = int(isOnline)
print(isOnline)


#Cevap True ise Çıktı 1 False ise Çıktı 0 olur.


