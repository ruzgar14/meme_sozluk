meme_dict = {
            "CRINGE": "Garip ya da utandırıcı bir şey",
            "LOL": "Komik bir şeye verilen cevap",
            "SLAY": "harika görünmek",
            "NPC": "kendi fikri yokmuş gibi davranmak",
            "GLOW UP": "birinin görünüşünün değişm"
            }


word = input("Anlamadığınız bir kelime yazın (hepsini büyük harflerle yazın!): ")

if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("böyle bir kelime bulunamadı.")
