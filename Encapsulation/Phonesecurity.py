class Mobile:
    def __init__(self):
        self.__pin="1234"

    def verify_pin(self,pin):
        return self.__pin==pin

    def change_pin(self,old_pin,new_pin):
        if self.verify_pin(old_pin):
            if len(new_pin)==4 and new_pin.isdigit():
                self.__pin=new_pin
                print("PIN changed successfully.")
            else:
                print("New pin must contain 4 digits.")
        else:
            print("Incorrect old pin.pin change failed.")

m=Mobile()
old_pin=input("Enter old pin:")
new_pin=input("Enter new pin:")

m.change_pin(old_pin,new_pin)

pin=input("Enter pin to verify:")

if m.verify_pin(pin):
    print("Pin verified successfully.")
else:
    print("Incorrect pin.")    