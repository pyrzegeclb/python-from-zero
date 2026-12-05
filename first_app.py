# ============================================================
# 1) DEĞİŞKEN TANIMLAMA
# ============================================================

# Basit bir komisyon hesabı (şimdilik kapalı, örnek olarak duruyor):
#
# pyrzege = 5000
# komisyon = 0.300
#
# print(pyrzege - (pyrzege * komisyon))

# Değişken tanımlama kuralları:
# - Değişken asla rakamla başlamaz.
# - Türkçe harfler ile değişken yazılmaz.
# - Değişkenlerde büyük/küçük harf duyarlılığı vardır.
# - Değişkenlerde boşluk olmaz: "Last Name" yanlıştır, "lastname" doğrudur.

# number1 = 10
# print(number1)

# Aynı değişkene yeni bir değer atayabiliriz:
# number1 = 300
# print(number1)

# Var olan değerin üzerine ekleme yapabiliriz:
# number1 += 300
# print(number1)


# ============================================================
# 2) DEĞİŞKEN TÜRLERİ
# ============================================================

yas = 20

x = 1               # int   -> tam sayı
y = 2.3             # float -> ondalıklı sayı
name = "Ege"        # str   -> metinsel ifade (çift tırnak)
isStudent = True    # bool  -> evet/hayır değeri (True / False)


# ============================================================
# 3) SAYILAR VE METİNLERİN TOPLANMASI
# ============================================================

# int değerlerle toplama: matematiksel toplama yapılır.
a = 10      # int
b = 20      # int
print(a + b)  # Çıktı: 30

# Aynı değerler tırnak içinde (string) yazılırsa toplama değil,
# metin birleştirme (concatenation) yapılır.
a = "10"    # str
b = "20"    # str
print(a + b)  # Çıktı: 1020


# ============================================================
# 4) ÖRNEK: İSİM VE SOYİSİM YAZDIRMA
# ============================================================

firstname = "Poyraz Ege"   # str
lastname = " ÇELEBİ"       # str (başındaki boşluk ayrım için)
print(firstname + lastname)  # Çıktı: Poyraz Ege ÇELEBİ
