# laundry_management.py

class LaundryService:
    def __init__(self, service_id, name, price_per_item):
        self.service_id = service_id
        self.name = name
        self.price_per_item = price_per_item

    def __str__(self):
        return f"{self.service_id}. {self.name} - ₹{self.price_per_item}/item"


class Order:
    order_counter = 1

    def __init__(self, user, services_selected):
        self.order_id = Order.order_counter
        Order.order_counter += 1
        self.user = user
        self.services_selected = services_selected  # {service: quantity}
        self.status = "Pending"

    def calculate_total(self):
        total = 0
        for service, qty in self.services_selected.items():
            total += service.price_per_item * qty
        return total

    def __str__(self):
        items = "\n".join(
            [f"{s.name} x {q} = ₹{s.price_per_item*q}" for s, q in self.services_selected.items()]
        )
        return f"\nOrder ID: {self.order_id}\nUser: {self.user.name}\nItems:\n{items}\nTotal: ₹{self.calculate_total()}\nStatus: {self.status}"


class User:
    def __init__(self, user_id, name, email, password):
        self.user_id = user_id
        self.name = name
        self.email = email
        self.password = password
        self.orders = []

    def place_order(self, system):
        print("\nAvailable Services:")
        for service in system.services:
            print(service)

        selected_services = {}
        while True:
            sid = input("Enter service ID to add (or 'done' to finish): ")
            if sid.lower() == 'done':
                break
            service = next((s for s in system.services if str(s.service_id) == sid), None)
            if service:
                qty = int(input(f"Enter quantity for {service.name}: "))
                selected_services[service] = qty
            else:
                print("Invalid service ID.")

        if selected_services:
            order = Order(self, selected_services)
            self.orders.append(order)
            system.orders.append(order)
            print("\n✅ Order placed successfully!")
            print(order)
        else:
            print("No services selected.")

    def view_orders(self):
        if not self.orders:
            print("\nNo orders placed yet.")
        else:
            for order in self.orders:
                print(order)


class Admin:
    def __init__(self, admin_id, name, email, password):
        self.admin_id = admin_id
        self.name = name
        self.email = email
        self.password = password

    def view_all_orders(self, system):
        if not system.orders:
            print("\nNo orders found.")
        else:
            for order in system.orders:
                print(order)

    def update_order_status(self, system):
        oid = int(input("Enter Order ID to update: "))
        order = next((o for o in system.orders if o.order_id == oid), None)
        if order:
            new_status = input("Enter new status (Pending/In Progress/Completed): ")
            order.status = new_status
            print("✅ Order status updated!")
        else:
            print("❌ Order not found.")

    def add_service(self, system):
        sid = len(system.services) + 1
        name = input("Enter service name: ")
        price = float(input("Enter price per item: "))
        new_service = LaundryService(sid, name, price)
        system.services.append(new_service)
        print(f"✅ Service '{name}' added successfully!")


class LaundryManagementSystem:
    def __init__(self):
        self.users = []
        self.admins = []
        self.services = []
        self.orders = []

    def seed_data(self):
        # default admin
        self.admins.append(Admin(1, "Admin", "admin@example.com", "admin123"))
        # default services
        self.services.extend([
            LaundryService(1, "Washing", 30),
            LaundryService(2, "Ironing", 20),
            LaundryService(3, "Dry Cleaning", 100),
        ])

    def register_user(self):
        uid = len(self.users) + 1
        name = input("Enter name: ")
        email = input("Enter email: ")
        password = input("Enter password: ")
        user = User(uid, name, email, password)
        self.users.append(user)
        print("✅ Registration successful!")

    def login_user(self):
        email = input("Enter email: ")
        password = input("Enter password: ")
        user = next((u for u in self.users if u.email == email and u.password == password), None)
        if user:
            print(f"\nWelcome {user.name}!")
            self.user_menu(user)
        else:
            print("❌ Invalid credentials.")

    def login_admin(self):
        email = input("Enter admin email: ")
        password = input("Enter admin password: ")
        admin = next((a for a in self.admins if a.email == email and a.password == password), None)
        if admin:
            print(f"\nWelcome Admin {admin.name}!")
            self.admin_menu(admin)
        else:
            print("❌ Invalid admin credentials.")

    def user_menu(self, user):
        while True:
            print("\n--- User Menu ---")
            print("1. Place Order")
            print("2. View My Orders")
            print("3. Logout")
            choice = input("Enter choice: ")
            if choice == '1':
                user.place_order(self)
            elif choice == '2':
                user.view_orders()
            elif choice == '3':
                break
            else:
                print("Invalid choice.")

    def admin_menu(self, admin):
        while True:
            print("\n--- Admin Menu ---")
            print("1. View All Orders")
            print("2. Update Order Status")
            print("3. Add Laundry Service")
            print("4. Logout")
            choice = input("Enter choice: ")
            if choice == '1':
                admin.view_all_orders(self)
            elif choice == '2':
                admin.update_order_status(self)
            elif choice == '3':
                admin.add_service(self)
            elif choice == '4':
                break
            else:
                print("Invalid choice.")

    def main_menu(self):
        while True:
            print("\n===== Laundry Management System =====")
            print("1. Register User")
            print("2. Login User")
            print("3. Login Admin")
            print("4. Exit")
            choice = input("Enter choice: ")

            if choice == '1':
                self.register_user()
            elif choice == '2':
                self.login_user()
            elif choice == '3':
                self.login_admin()
            elif choice == '4':
                print("👋 Exiting... Goodbye!")
                break
            else:
                print("Invalid choice. Try again.")


# Run Program
if __name__ == "__main__":
    system = LaundryManagementSystem()
    system.seed_data()
    system.main_menu()