# class OTTSubscription:
#     def __init__(self, subscripton_id, plan, total_payment):
#         self.id = subscripton_id
#         self.plan = plan
#         self.total_payment = total_payment

#     def subscribe(self):
#         print(f"Subscriber with {self.id} id subscribed to {self.plan} plan")

#     def unsubscribe(self):
#         print(f"Subscriber with {self.id} id Unsubscribed to {self.plan} plan")


# class PremiumSubscripton(OTTSubscription):
#     def __init__(self, subscripton_id, plan, total_payment, screens):
#         super().__init__(subscripton_id, plan, total_payment)
#         self.max_screens = screens

#     def set_max_screens(self, screens):
#         self.set_max_screens = screens
#         print(f"Maximum screen set to {self.max_screens} in the Premium Plan")

# netflix = PremiumSubscripton("123456", "yearly", 1, 999)
# netflix.subscribe()
# netflix.set_max_screens(4)





class First_year_student:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject
    def display(self):
        print("Name: {self.name}, subject {self.subject}")
s1 = First_year_student( "Samad", "Python")
s1.display()

class Second_year_student:
    def __init__(self, name, subject  ):
        self.name = name
        self.subject = subject
    def display(self):
        print("Name: {self.name}, subject {self.subject}")
s2 = Second_year_student( "Arman", "C++")
s2.display()

        