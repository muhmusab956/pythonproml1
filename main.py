meme_dict = {
            "CRINGE": "Garip ya da utandırıcı bir şey",
            "LOL": "Komik bir şeye verilen cevap",
            "ROFL":"bir şakaya karşılık cevap",
            "CREEPY":"Korkunç",
            "AGGRO":"sinirlenmek"
            }
word = input("Anlamadığınız bir kelime yazın :U(CRINGE,LOL,ROFL,CREEPY,AGGRO)")
if word in meme_dict.keys():
    print(meme_dict[word])  
else:
    print("Üzgünüz,öyle bir kelime mevcut değil")
