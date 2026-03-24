class Restaurant:
    def __init__(self):
        self.menu = {
            1: {"name": "Burger", "price": 120},
            2: {"name": "Pizza", "price": 250},
            3: {"name": "Pasta", "price": 180},
            4: {"name": "Sandwich", "price": 100},
            5: {"name": "Coffee", "price": 80}
        }
        self.order = []

    def display_menu(self):
        print("\n------ MENU ------")
        for key, item in self.menu.items():
            print(f"{key}. {item['name']} - ₹{item['price']}")

    def take_order(self):
        while True:
            try:
                choice = int(input("\nEnter item number to order (0 to finish): "))
                if choice == 0:
                    break
                elif choice in self.menu:
                    qty = int(input("Enter quantity: "))
                    self.order.append((choice, qty))
                    print("Item added!")
                else:
                    print("Invalid choice!")
            except ValueError:
                print("Please enter valid input!")

    def generate_bill(self):
        print("\n------ BILL ------")
        total = 0
        for item_id, qty in self.order:
            item = self.menu[item_id]
            cost = item["price"] * qty
            total += cost
            print(f"{item['name']} x {qty} = ₹{cost}")
        print("------------------")
        print(f"Total Amount: ₹{total}")
        print("------------------")

    def run(self):
        print("Welcome to the Restaurant!")
        self.display_menu()
        self.take_order()
        self.generate_bill()


# Run the system
if __name__ == "__main__":
    restaurant = Restaurant()
    restaurant.run()
    from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

menu = {
    1: {"name": "Burger", "price": 120},
    2: {"name": "Pizza", "price": 250},
    3: {"name": "Pasta", "price": 180},
    4: {"name": "Sandwich", "price": 100},
    5: {"name": "Coffee", "price": 80}
}

@app.route('/')
def index():
    return render_template('index.html', menu=menu)

@app.route('/order', methods=['POST'])
def order():
    data = request.json
    total = 0
    bill = []

    for item in data:
        item_id = int(item['id'])
        qty = int(item['qty'])
        name = menu[item_id]['name']
        price = menu[item_id]['price']
        cost = price * qty

        total += cost
        bill.append({
            "name": name,
            "qty": qty,
            "cost": cost
        })

    return jsonify({"bill": bill, "total": total})

if __name__ == '__main__':
    app.run(debug=True)