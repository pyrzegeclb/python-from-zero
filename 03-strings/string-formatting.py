# ============================================================
# STRING FORMATLAMA (METİN BİÇİMLENDİRME)
# ============================================================

isim = "Poyraz Ege"
yas = 15

# 1. Eski yöntem (%)
print("Merhaba, benim adım %s ve %d yaşındayım." % (isim, yas))

# 2. .format() yöntemi
print("Merhaba, benim adım {} ve {} yaşındayım.".format(isim, yas))

# 3. Modern yöntem: f-string (En çok önerilen!)
# Başına 'f' koyarak süslü parantez içinde doğrudan değişken yazabiliriz.
print(f"Merhaba, benim adım {isim} ve {yas} yaşındayım.")

# Sayıları yuvarlayarak yazdırma örneği:
pi = 3.1415926535
print(f"Pi sayısı yaklaşık olarak: {pi:.2f}") # Virgülden sonra 2 basamak gösterir.
