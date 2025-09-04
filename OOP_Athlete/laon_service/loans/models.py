from django.db import models

# Models based on ERD initialised
#Borrower 1
class Borrower(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

#Lender 2
class Lender(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

#Adressee 3
class Addressee(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

#Intermidiary 4
class Intermediary(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

#LoanRequest 5
class LoanRequest(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

# Loan 6
class Loan(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

# Repayments 7
class Repayment(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

# Deadline 8
class Deadline(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

# Lender Borrower 9
class LenderBorrower(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

# Lender Request Lender 10
class LenderRequestLender(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name
