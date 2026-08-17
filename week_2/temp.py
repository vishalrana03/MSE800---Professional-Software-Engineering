# class for temperature conversion
class TemperatureConvert:
    def __init__(self, val):

        # store user value
        self.val = val; 

    # function to convert farenheit to celsius
    def convert_F_to_C(self, temp):
        first = temp - 32
        celsius = first* 5/9
        return celsius

    # function to convert celsius to fahrenheit
    def convert_C_to_F(self, temp):
        fahrenheit = temp* 9/5 +32;
        return fahrenheit

def main():
    
    userInput = input("enter the tempertaure (like F51 or C11): ")

    # for checking if input length is valid
    if len(userInput) > 1:
        prefix = userInput[0]
        num_str = userInput[1:]

        # for checking if string is digit
        if num_str.isdigit():

            val = int(num_str)
            converter = TemperatureConvert(val)

            if prefix == 'F':

                result = converter.convert_F_to_C(val)
                
                print(userInput + ' degrees Fahrenheit is converted to ' + str(round(result, 2)) + " degree Celsius")
            
            elif prefix == "C":

                result = converter.convert_C_to_F(val)
                
                print(userInput + " degrees Celsius is converted to " + str(round(result, 2)) + " degrees Fahrenheit")
            
            else:
                print("Invalid input. Enter the temperature with correct 'C' or F' prefix.")
        else:
            print("Invalid input. Please enter the temperature with the correct 'C' or F' prefix.")
    else:
        print("Invalid input. Please enter temperature with the correct 'C' or F' prefix.")

if __name__ == '__main__':
    main()