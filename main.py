meme_dict = {
            "CRINGE": "Garip ya da utandırıcı bir şey",
            "LOL": "Komik bir şeye verilen cevap",
            "TUFF": "Havalı, Müthiş, Taş gibi",
            "WDYM": "What do you mean yani Ne anlatmak istiyorsun",
            "KNK": "Kanka demek(bu kadar kolay)",
            }


word = input("Anlamadığınız bir kelime yazın (hepsini büyük harflerle yazın!): ")



if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("Knk öyle bir kelime mi var?")
