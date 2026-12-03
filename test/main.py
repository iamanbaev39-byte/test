#  1-masala: 5 ta o'quvchining ballarini tekshiramiz
# ismlar = []
# ballar = []
#
# for i in range(3):
#     ism = input("Ism kiriting: ")
#     ball = int(input("Ball kiriting: "))
#     ismlar.append(ism)
#     ballar.append(ball)
#
# for i in range(3):  # Har bir o'quvchi o'tganmi, tekshiramiz
#     if ballar[i] >= 60:
#         # print(ismlar[i], "- O'tdi")
#     # else:
#         # print(ismlar[i], "- Yiqildi")
#
# #print("O'rtacha ball:", sum(ballar) / 3)
# #print("Eng yuqori ball:", ismlar[ballar.index(max(ballar))], max(ballar))
# #print("Eng past ball:", ismlar[ballar.index(min(ballar))], min(ballar))


# 2-masala: bitta sonni tahlil qilamiz
# son = int(input("\nButun son kiriting: "))
#
# if son > 0:
#     print("Musbat")
# elif son < 0:
#     print("Manfiy")
# else:
#     print("Nol")
#
# if son % 2 == 0:
#     print("Juft")
# else:
#     print("Toq")
#
# yigindi = 0
# teskari = 0
# raqamlar = abs(son)
#
# while raqamlar > 0:  # Oxirgi raqamni olib, yig'indi va teskari sonni tuzamiz
#     raqam = raqamlar % 10
#     yigindi = yigindi + raqam
#     teskari = teskari * 10 + raqam
#     raqamlar = raqamlar // 10
#
# if son < 0:
#     teskari = -teskari
#
# print("Raqamlar yig'indisi:", yigindi)
# print("Teskari son:", teskari)


# 3-masala: bank hisobini boshqaramiz
# balans = 100000
#
# while True:  # Menyu 4 tanlanmaguncha qayta chiqadi
#     print("\n1 - Balansni ko'rish")
#     print("2 - Hisobni to'ldirish")
#     print("3 - Pul yechish")
#     print("4 - Chiqish")
#     tanlov = input("Tanlov: ")
#
#     if tanlov == "1":
#         print("Balans:", balans, "so'm")
#     elif tanlov == "2":
#         summa = int(input("Qo'shiladigan pul: "))
#         balans = balans + summa
#     elif tanlov == "3":
#         summa = int(input("Yechiladigan pul: "))
#         if summa <= balans:
#             balans = balans - summa
#         else:
#             print("Balansda yetarli pul yo'q")
#     elif tanlov == "4":
#         print("Dastur tugadi")
#         break
#     else:
#         print("1 dan 4 gacha tanlang")


# 4-masala: 1 dan N gacha mukammal sonlarni topamiz
# n = int(input("N sonini kiriting: "))
#
# for son in range(1, n + 1):
#     boluvchilar_yigindisi = 0
#
#     for boluvchi in range(1, son):
#         if son % boluvchi == 0:
#             boluvchilar_yigindisi = boluvchilar_yigindisi + boluvchi
#
#     if boluvchilar_yigindisi == son:
#         print("Mukammal son:", son)
#
#
#  5-masala: kiritilgan matnni tahlil qilamiz
# matn = input("\nMatn kiriting: ")
# sozlar = matn.split()
#
# unli_soni = 0
# unlilar = "aeiou"
#
# for harf in matn.lower():
#     if harf in unlilar:
#         unli_soni = unli_soni + 1
#
# eng_uzun_soz = ""
# eng_uzunlik = 0
# for soz in sozlar:
#     soz_uzunligi = 0
#     for harf in soz:
#         soz_uzunligi = soz_uzunligi + 1
#     if soz_uzunligi > eng_uzunlik:
#         eng_uzun_soz = soz
#         eng_uzunlik = soz_uzunligi
#
# belgilar_soni = 0
# for belgi in matn:
#     belgilar_soni = belgilar_soni + 1
#
# sozlar_soni = 0
# for soz in sozlar:
#     sozlar_soni = sozlar_soni + 1
#
# teskari_matn = ""
# for harf in matn:
#     teskari_matn = harf + teskari_matn
#
# print("Belgilar soni:", belgilar_soni)
# print("So'zlar soni:", sozlar_soni)
# print("Unli harflar soni:", unli_soni)
# print("Eng uzun so'z:", eng_uzun_soz)
# print("Teskari matn:", teskari_matn)
