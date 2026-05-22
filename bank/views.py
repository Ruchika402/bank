from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
# Create your views here.
class Bank_v1():
    bank_name = 'SAS'
    bank_balance = 0
    bank_spot = 7
    
    def __init__(self, n, a, c, b):
        self.name = n
        self.age = a
        self.account = c
        self.balance = b
    
    def customer_details(self):
        return [
            f'Name: {self.name}, Age: {self.age}',
            f'Bank Balance: ${self.balance}',
            f'Customer Account: {self.account}',
            f'Customer Balance: ${self.balance}'
        ]
    
    @classmethod
    def bank_details(cls):
        return [
            f'Bank Name: {cls.bank_name}',
            f'Bank Balance: ${cls.bank_balance}',
            f'Bank Spot: {cls.bank_spot}'
        ]
class Bank_v2(Bank_v1):  # Inheriting from Bank_v1
    bank_manager = 'Eroogi'
    bank_number = 12345678
    
    def __init__(self, n, a, c, b, pin):
        super().__init__(n, a, c, b)  # Call parent constructor
        self.pin = pin
    
    @classmethod
    def bank_details(cls):
        details = super().bank_details()
        details.append(f'Bank Manager is {cls.bank_manager}')
        details.append(f'Bank Number is {cls.bank_number}')
        return details
class Bank_v3(Bank_v2):  # Multilevel Inheritance
    bank_size = "Large"  # Added missing class variable
    bank_balance = 0
    
    def __init__(self, n, a, c, b, pin, address):
        super().__init__(n, a, c, b, pin)
        self.address = address
    
    @classmethod
    def bank_details(cls):
        details = [f'Bank Size is {cls.bank_size}']
        details.extend(super().bank_details())
        return details
    
    def customer_details(self):
        details = super().customer_details()
        details.append(f'Customer Address is {self.address}')
        return details
def bank_view(request):
    # Creating object inside the view
    Ram = Bank_v3('Ram', 23, 2345, 1234, 23456, '6305 Main Street')
    
    data = {
        'cust_details': Ram.customer_details(),
        'b_details': Ram.bank_details(),
    }
    return JsonResponse(data)