def convertFtoC(degree: float):
    conversion = (degree - 32) * 5 / 9
    return conversion

def convertFtoK(degree: float):
    conversion = convertFtoC(degree) + 273.15
    return conversion

def convertCtoF(degree: float):
    conversion = degree * 9/5 + 32
    return conversion

def convertCtoK(degree: float):
    conversion = degree + 273.15
    return conversion

def convertKtoC(degree: float):
    conversion = degree - 273.15
    return conversion

def convertKtoF(degree: float):
    conversion = degree * 9/5 - 459.67
    return conversion

fahrenheit = ["fahrenheit", "f"]
celsius = ["celsius", "c"]
kelvin = ["kelvin", "k"]

def prompt_and_convert():
    exit_phrases = ["exit", "quit", "q"]

    while True:
        tempscale1 = input(
            "Please input the temperature scale you are using "
            "(Kelvin, Celsius, Fahrenheit, or K,C, or F) OR "
            "type exit, quit or q to exit the program.  ").lower()
        if tempscale1 in exit_phrases:
            print("Exiting the program.")
            break
        elif tempscale1 not in fahrenheit and tempscale1 not in celsius and tempscale1 not in kelvin:
            print("Invalid input for temperature scale. Please try again.")
            continue

        tempscale2 = input(
            "Please input the temperature scale you would like to convert to"
            " (Kelvin, Celsius, Fahrenheit, or K,C, or F) OR "
            "type exit, quit or q to exit the program.  ").lower()
        if tempscale2 in exit_phrases:
            print("Exiting the program.")
            break
        elif tempscale2 not in fahrenheit and tempscale2 not in celsius and tempscale2 not in kelvin:
            print("Invalid input for temperature scale. Please try again.")
            continue

        if tempscale1 in fahrenheit and tempscale2 in celsius:
            degree = float(input("Enter the temperature in Fahrenheit: "))
            print("Converted temperature:", convertFtoC(degree), "Celsius")
        elif tempscale1 in fahrenheit and tempscale2 in kelvin:
            degree = float(input("Enter the temperature in Fahrenheit: "))
            print("Converted temperature:", convertFtoK(degree), "Kelvin")
        elif tempscale1 in celsius and tempscale2 in fahrenheit:
            degree = float(input("Enter the temperature in Celsius: "))
            print("Converted temperature:", convertCtoF(degree), "Fahrenheit")
        elif tempscale1 in celsius and tempscale2 in kelvin:
            degree = float(input("Enter the temperature in Celsius: "))
            print("Converted temperature:", convertCtoK(degree), "Kelvin")
        elif tempscale1 in kelvin and tempscale2 in celsius:
            degree = float(input("Enter the temperature in Kelvin: "))
            print("Converted temperature:", convertKtoC(degree), "Celsius")
        elif tempscale1 in kelvin and tempscale2 in fahrenheit:
            degree = float(input("Enter the temperature in Kelvin: "))
            print("Converted temperature:", convertKtoF(degree), "Fahrenheit")
        else:
            print("Invalid input, please try again.")

prompt_and_convert()
