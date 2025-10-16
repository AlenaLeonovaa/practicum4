answer1 = input("Собака короткошерстной породы?")

if answer1 == "да":
    answer2 = input("Рост собаки менее 50 см?")

    if answer2 == "да":
        answer3 = input("У собаки короткий хвост?")

        if answer3 == "да":
            print("английский бульдог")
        else:
            answer4 = input("У собаки длинные уши?")

            if answer4 == "да":
                print("гончая")
            else:
                answer5 = input("У собаки короткое тело?")

                if answer5 == "да":
                    print("мопс")
                else:
                    print("чихуахуа")
    else:
        answer6 = input("Собака весит более 50 кг?")

        if answer6 == "да":
            print("датский дог")
        else:
            print("фоксхаунд")
else:
    answer7 = input("Рост собаки менее 50 см?")

    if answer7 == "да":
        answer8 = input("У собаки доброжелательный характер?")

        if answer8 == "да":
            print("кокер-спаниель")
        else:
            print("ирландский сеттер")
    else:

        answer9 = input("У собаки рост менее 70 см?")

        if answer9 == "да":
            answer10 = input("У собаки длинные уши?")

            if answer10 == "да":
                print("большой вандейский гриффон")
            else:
                print("колли")
        else:
            answer11 = input("Окрас рыжий с белыми отметинами?")

            if answer11 == "да":
                print("сенбернар")
            else:
                answer12 = input("У собаки белые отметины?")

                if answer12 == "да":
                    print("ньюфаундленд")
                else:
                    print("немецкий дог")