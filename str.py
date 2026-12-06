tanıt = 'My name is \n Poyraz'
print(tanıt)
print(tanıt[0])
#Yukarıda ilk başta tanıt değişkenine My name is Poyraz ifadesini yazdık tüm cümleyi tek satırda değilde Poyraz'ı farklı
#satırda yazması için ondan hemen önce \n yazdık bu sayede çıktı şöyle oldu:
"""ÇIKTI :My name is 
            Poyraz"""
#sonrasında tekrardan print(tanıt[0]) bu kodu girdik bu kod şunu belirtiyor:  yazdır(degisken[0. harf(ilk harf)]) 0 - 9 arası rakamdır ve rakamlar 
#0dan başlar bu yüzden pythonda 0 ilki temsil etmektedir ve çıktı şu hale geliyor:
"""ÇIKTI:
My name is 
 Poyraz
M"""
print(len(tanıt))
#len burada uzunluğu ölçtü cümlenin uzunluğu 19 karakter ama son harfi 
# yazdırmak için -1 yapıp 18. karakter yaazmalıyız onu yaptığımızda son karakter gelir