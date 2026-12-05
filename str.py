# ============================================================
# STRING (METİN) İŞLEMLERİ
# ============================================================

# \n : metni ikiye böler, sonrasını yeni satırdan yazdırır.
tanıt = 'My name is \n Poyraz'
print(tanıt)
# Çıktı:
# My name is
#  Poyraz

# Köşeli parantez ile metnin belirli bir karakterine erişilir.
# Python'da saymaya 0'dan başlanır: [0] ilk karakteri verir.
print(tanıt[0])  # Çıktı: M

# len() fonksiyonu metnin kaç karakter olduğunu söyler.
print(len(tanıt))
