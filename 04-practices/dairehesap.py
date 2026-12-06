# ============================================================
# PROBLEM 3: DAİRENİN ALANINI VE ÇEVRESİNİ HESAPLAMA (GELİŞTİRİLMİŞ)
# ============================================================

# Alan   : π x r²
# Çevre  : 2 x π x r
# π (pi) : 3.14

# Kullanıcıdan yarıçapı alıyoruz (input her zaman string döndürür).
yaricap = input('Lütfen yarı çapı giriniz: ')

pi = 3.14

# String olan yarıçapı, işlem yapabilmek için float'a çeviriyoruz.
yaricap = float(yaricap)

alan = pi * yaricap ** 2
cevre = 2 * pi * yaricap

print(f'Alan = {alan:.2f}')

# \n sayesinde çevre değeri bir alt satırda yazdırılır.
print(f'Çevre = \n {cevre:.2f}')
