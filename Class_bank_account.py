class BankAccount:

    bank_name = 'Bank_Bank'
    interest_rate = 0.05 # Процентная ставка

    def __init__ (self, name, number_account, sum_score=0, date_registration=None, transaction=None): #создание нового счета
        self.name = name
        self.number_account = number_account
        self.sum_score = sum_score
        self.date_registration = date_registration
        self.transaction = []

    def diposit(self, amount): # Пополнение счета
        if amount >= 0:
            self.sum_score += amount
            self.transaction.append(f'Пополнение счета на {amount} рублей')
            print(f'Счет: {self.number_account} поплнен на {amount} рублей, текущий баланс {self.sum_score} рублей')
        else:
            print('Сумма пополнения должна быть больше нуля')

    def take_cash(self, amount): # Снятие наличных
        if amount >= 0:
            if self.sum_score >= amount:
                self.sum_score -= amount
                print(f'Снятие со счета {amount} рублей')
                self.transaction.append(f'Снятие со счета {self.amount} рублей, баланс на счету {self.sum_score}')
            else:
                print("Недостаточно средств")
        else:
            print('Сумма снятия должна быть больше нуля рублей')

    def replenish(self, amount, other_account): # Перевод на другой счет

        if self.sum_score >= amount:
            if amount >= 0:
                self.sum_score -= amount
                self.transaction.append(f'Перевод со счета: {self.number_account} на {other_account} {amount} рублей')
                print(f'Перевод со счета: {self.number_account} на {other_account} {amount} рублей')
            else:
                print('Сумма перевода должна быть больше нуля')
        else:
            print("Недостаточно средств")