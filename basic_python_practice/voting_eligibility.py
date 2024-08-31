def can_you_vote():
    print("Welcome to the voting eligibility helper!")
    country = input("Where are you from? ")
    age = input("How old are you? ")
    if country.lower() in novoting:
        print(f"You cannot vote in {country}")
    elif country.lower() in votingage16 and int(age) >=16:
        if country.lower() in mandatoryvote:
            print("You must vote.")
        else:
            print("You can vote.")
    elif country.lower() in votingage17 and int(age) >=17:
        if country.lower() in mandatoryvote:
            print("You must vote.")
        else:
            print("You can vote.")
    elif country.lower() in votingage18 and int(age) >= 18:
        if country.lower() in mandatoryvote:
            print("You must vote.")
        else:
            print("You can vote.")
    elif country.lower() == votingage19 and int(age) >= 19:
        if country.lower() in mandatoryvote:
            print("You must vote.")
        else:
            print("You can vote.")
    elif country.lower() in votingage20 and int(age) >= 20:
        if country.lower() in mandatoryvote:
            print("You must vote.")
        else:
            print("You can vote.")
    elif country.lower() in votingage21 and int(age) >= 21:
        if country.lower() in mandatoryvote:
            print("You must vote.")
        else:
            print("You can vote.")
    else:
        print("Sorry, you cannot vote.")

votingage16 = ["brazil", "argentina", "austria", "ecuador", "nicaragua",
               "scotland", "wales", "northern ireland", "isle of man",
               "guernsey", "cuba", "malta", "palestine"]
votingage17 = ["greece", "north korea", "east timor", "timor leste", "timor-leste",
               "timor", "indonesia", "seychelles"]
votingage18 = ["afghanistan", "albania", "algeria", "united states", "usa",
               "andorra", "angola", "antigua and barbuda", "antigua", "barbuda",
               "armenia", "america", "us", "canada", "azerbaijan", "bahamas",
               "bangladesh", "barbados", "belarus", "belize", "benin", "bhutan",
               "bolivia", "bosnia and herzegovina", "bosnia", "herzegovina", "botswana",
               "bulgaria", "burkina faso", "burundi", "cabo verde", "cambodia",
               "central african republic", "chad", "chile", "comoros", "congo",
               "democratic republic of the congo", "the republic of the congo",
               "croatia", "czech republic", "denmark", "djibouti", "dominica",
               "united kingdom", "great britain", "england", "uk", "britain",
               "australia", "germany", "france", "japan", "india", "sweden",
               "norway", "denmark", "finland", "netherlands", "belgium",
               "spain", "italy", "portugal", "cyprus", "new zealand", "nz",
               "south africa", "switzerland", "israel", "thailand","philippines",
               "the philippines", "mexico", "chile", "colombia", "peru", "venezuela",
               "russia", "china", "iran", "nigeria", "kenya", "ghana", "egypt"
               "morocco", "tanzania", "algeria", "uganda", "ethiopia", "zimbabwe", "zambia",
               "mozambique", "angola", "botswana","namibia","rwanda", "senegal", "tunisia",
               "ivory coast","liberia","uruguay", "paraguay","luxembourg",
               "bolivia", "costa rica", "dominican republic", "peru", "el salvador",
               "equatorial guinea", "guinea", "estonia", "eswatini", "ethiopia",
               "fiji", "finland", "france", "gabon", "gambia", "georgia", "germany",
               "ghana", "grenada", "guatemala", "guinea-bissau", "guinea bissau", "guyana",
               "haiti", "honduras", "hungary", "iceland", "india", "iran", "iraq","ireland",
               "israel", "italy", "jamaica", "jordan", "kazakhstan", "kenya", "kiribati",
               "kosovo", "kyrgyzstan", "laos", "latvia", "lesotho", "libya", "liechtenstein",
               "lithuania", "madagascar", "malawi", "maldives", "mali", "marshall islands",
               "mauritania", "mauritius", "mexico", "micronesia", "moldova", "monaco", "mongolia",
               "montenegro", "morocco", "mozambique", "myanmar", "burma","namibia", "nepal",
               "netherlands", "niger", "north macedonia", "macedonia", "norway", "pakistan",
               "palau", "panama", "papua new guinea", "new guinea", "paraguay", "poland", "portugal",
               "romania", "russia", "rwanda", "saint kitts and nevis", "saint kitts", "nevis",
               "saint lucia", "saint vincent and the grenadines", "grenadine", "saint vincent",
               "san marino", "sao tome and principe", "principe", "sao tome", "senegal", "serbia",
               "sierra leone", "slovakia", "slovenia", "solomon islands", "south sudan", "sudan",
               "spain", "sri lanka", "suriname", "surinam", "sweden", "switzerland", "syria",
               "tajikstan", "tanzania", "togo", "tonga", "trinidad and tobago", "trinidad",
               "tobago", "tunisia", "turkey", "turkmenistan", "tuvalu", "uganda", "ukraine",
               "uzbekistan", "uruguay", "vanuatu", "venezuela", "vietnam", "yemen", "zambia",
               "zimbabwe"]
votingage19 = "south korea"
votingage20 = ["taiwan","nauru", "bahrain", "cameroon"]
votingage21 = ["singapore", "malaysia", "lebanon", "samoa"]
novoting = ["uae", "saudi arabia", "united arab emirates", "oman", "brunei", "qatar"
            "the vatican", "vatican city", "eritrea", "kuwait", "somalia"]
mandatoryvote = ["australia", "belgium", "dominican republic", "ecuador", "peru", "nauru",
                 "singapore", "bolivia", "cyprus", "honduras", "liechtenstein", "north korea",
                 "argentina", "brazil", "uruguay", "paraguay", "luxembourg", "greece"]

can_you_vote()