class Category:
    def __init__(self, name, ):
        self.name = name
        self.balance = 0.0
        self.ledger = []

    def deposit(self, amount, description=""):
        transaction = {
            'amount': amount,
            'description': description
        }

        self.ledger.append(transaction)

        self.balance += amount

    def withdraw(self, amount, description=
    ""):
        if not self.check_funds(amount):
            return False

        transaction = {
            'amount': -amount,
            'description': description
        }
        self.ledger.append(transaction)

        self.balance -= amount
        return True

    def get_balance(self):
        return self.balance

    def get_total_withdrawls(self):

        withdrawals = 0
        for item in self.ledger:
            if item["amount"] < 0:
                withdrawals += abs(item["amount"])
        return withdrawals

    def transfer(self, amount, destination_category):

        if not self.check_funds(amount):
            return False

        if self.withdraw(amount, f"Transfer to {destination_category.name}"):
            destination_category.deposit(amount, f"Transfer from {self.name}")

            return True

        return False

    def __str__(self):
        title = f"{self.name:*^30}\n"

        items = ""
        for entry in self.ledger:
            description = entry['description']
            amount = entry['amount']

            if len(description) > 23:
                description = description[:23]

            amount_str = f"{amount:>7.2f}"

            items += f"{description:<23}{amount_str}\n"

        total_line = f"Total: {self.balance:.2f}"
        return title + items + total_line

    def check_funds(self, amount):
        return amount <= self.balance


def create_spend_chart(categories):
    withdrawls = []
    category_names = []

    for category in categories:
        total_withdrawn = category.get_total_withdrawls()
        withdrawls.append(total_withdrawn)
        category_names.append(category.name)

    total_withdrawn = sum(withdrawls)

    percentages = []
    for withdrawl in withdrawls:
        if total_withdrawn == 0:
            percentage = 0

        else:
            percentage = (withdrawl / total_withdrawn) * 100
            percentage = int(percentage // 10 * 10)

        percentages.append(percentage)

        # Build the chart
    chart = "Percentage spent by category\n"

    # Y-axis and bars (100 down to 0)
    for i in range(100, -1, -10):
        # Add percentage label
        chart += f"{i:3}| "

        # Add bars for each category
        for percentage in percentages:
            if percentage >= i:
                chart += "o  "
            else:
                chart += "   "
        chart += "\n"

    # Add horizontal line
    chart += "    " + "-" * (len(categories) * 3 + 1) + "\n"

    # Add category names vertically
    max_name_length = max(len(name) for name in category_names)

    for i in range(max_name_length):
        chart += "     "
        for name in category_names:
            if i < len(name):
                chart += name[i] + "  "
            else:
                chart += "   "
        if i < max_name_length - 1:  # Don't add newline after last line
            chart += "\n"

    return chart


if __name__ == "__main__":
    # Create categories and transactions
    food = Category("Food")
    entertainment = Category("Entertainment")
    business = Category("Business")

    # Add transactions
    food.deposit(900, "deposit")
    food.withdraw(105.55, "groceries")
    food.withdraw(22.50, "restaurant")

    entertainment.deposit(900, "deposit")
    entertainment.withdraw(33.40, "movies")
    entertainment.withdraw(12.50, "concert")

    business.deposit(900, "deposit")
    business.withdraw(10.99, "supplies")
    business.withdraw(50.25, "software")

    # Test the chart
    print(create_spend_chart([food, entertainment, business]))

    print("\n" + "=" * 50 + "\n")

    # Another test case
    food = Category("Food")
    clothing = Category("Clothing")
    auto = Category("Auto")

    food.deposit(1000, "initial deposit")
    food.withdraw(10.15, "groceries")
    food.withdraw(15.89, "restaurant and more food")
    food.transfer(50, clothing)

    clothing.deposit(500, "initial deposit")
    clothing.withdraw(25.55, "shirt")
    clothing.withdraw(100, "jacket")

    auto.deposit(1000, "initial deposit")
    auto.withdraw(15, "gas")
    auto.withdraw(200, "repairs")

    print(create_spend_chart([food, clothing, auto]))

    print("\n" + "=" * 50 + "\n")

    # Test with your original example
    food = Category('Food')
    food.deposit(1000, 'initial deposit')
    food.withdraw(10.15, 'groceries')
    food.withdraw(15.89, 'restaurant and more food for dessert')
    clothing = Category('Clothing')
    food.transfer(50, clothing)

    clothing.deposit(200, 'initial deposit')
    clothing.withdraw(25.50, 'shoes')

    print(create_spend_chart([food, clothing]))


