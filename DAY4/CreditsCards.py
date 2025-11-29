class VISACard:
    def _init_(self, card_number, name):
      self.name=name
      self.card_number = card_number 

      def display_details(self):
         print(self.name)
         print(self.Card_number)
         #DESCOUNT METHOD
      def compute_discount(self, amount):
         discount=amount*0.01
         print(float(discount))

         #LETS CREATE THE  CHILD CLASS
         class HPVISACard(VISACard):
            def compute_discount(self, amount,purchase_type):
               discount=amount*0.01
               if purchase_type=="Fuel":
                  discount+=10
               print(float(discount))

    #//MAIN ()

    purchase_type=input("Enter the card type(VISA/HPVISA:")
    card_number=input("Enter the card number:")
    name=input("Enter the card holder name:")
    amount=float(input("Enter the purchase amount:"))
    if purchase_type=="VISA":
       card=HPVISACard(card_number,name)
       card.compute_discount(amount)
    elif purchase_type=="HPVISA":
       card=HPVISACard(card_number,name)
       purchase_type=input("Enter the purchase type(Fuel/Other):")
       card.compute_discount(amount,purchase_type)
    else:
       print("Invalid Card Type")

             