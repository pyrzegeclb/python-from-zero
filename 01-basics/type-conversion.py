"""
Örnek: Kullanıcıdan iki sayı alıp toplama.

x = input('1. Sayıyı giriniz: ')
y = input('2. Sayıyı giriniz: ')

print(int(x) + int(y))
"""

# ============================================================
# 1) NEDEN TÜR DÖNÜŞÜMÜ YAPARIZ?
# ============================================================
# input() her zaman string döndürür. Kullanıcının girdiği sayılarla
# matematiksel işlem yapmak için bu string'leri int veya float'a
# dönüştürmemiz gerekir.


# ============================================================
# 2) DEĞİŞKENLER VE TÜRLERİ
# ============================================================

x = 4               # int
y = 300             # int
name = "Ege"        # str
isOnline = False    # bool
isOnline = int(isOnline)

print('X değeri', type(x))        # <class 'int'>
print('name değeri', type(name))  # <class 'str'>
print('Onlinemı', type(isOnline)) # <class 'int'>  (False -> 0 dönüştü)
print('Tür dönüştürülüyor...')


# ============================================================
# 3) SONRADAN TÜR DÖNÜŞÜMÜ
# ============================================================
# x int idi, şimdi float yapıyoruz. int + float işleminin sonucu
# da float olur.

x = float(x)
print('X değeri', type(x))   # <class 'float'>

result = x + y
print(result)                # 304.0
print('Result değeri', type(result))


# ============================================================
# 4) BOOL -> INT DÖNÜŞÜMÜ
# ============================================================
# Bool değerleri de sayıya çevrilebilir:
# True  -> 1
# False -> 0

isOnline = True   # bool
isOnline = int(isOnline)
print(isOnline)   # Çıktı: 1
