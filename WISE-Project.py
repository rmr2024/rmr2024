import tkinter as tk
from tkinter import ttk, messagebox # themed widgets and pop up alerts
from datetime import datetime, date

class RestaurantManagementApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🍽️ Restaurant Management System")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')

        # Sample data
        self.employees = [
            {"id": 1, "name": "Samyuktha", "position": "Chef", "department": "Kitchen"},
            {"id": 2, "name": "Savitri", "position": "Waitress", "department": "Service"},
            {"id": 3, "name": "Sarayu", "position": "Waitress", "department": "Service"},
        ]

        self.attendance = [
            {"id": 1, "emp_id": 1, "date": "06-06-2025", "check_in": "08:00", "check_out": "16:00",
             "status": "Present"},
            {"id": 2, "emp_id": 2, "date": "06-06-2025", "check_in": "09:00", "check_out": "17:00",
             "status": "Present"},
            {"id": 3, "emp_id": 3, "date": "06-06-2025", "check_in": "10:00", "check_out": "18:00",
             "status": "Present"},
            {"id": 4, "emp_id": 4, "date": "06-06-2025", "check_in": "11:00", "check_out": "19:00",
             "status": "Present"},
        ]

        self.tables = [
            {"id": 1, "number": "T01", "capacity": 4, "location": "Main Hall", "status": "Available"},
            {"id": 2, "number": "T02", "capacity": 2, "location": "Window", "status": "Occupied"},
            {"id": 3, "number": "T03", "capacity": 4, "location": "Main Hall", "status": "Available"},
            {"id": 4, "number": "T04", "capacity": 2, "location": "Window", "status": "Available"},
        ]

        self.reservations = [
            {"id": 1, "table_id": 1, "customer": "Kausalya", "phone": "9876543210", "date": "06-06-2025",
             "time": "19:00"},
        ]

        self.inventory = [
            {"id": 1, "name": "Tomatoes", "category": "Vegetables", "quantity": 50, "unit": "kg", "cost": 3.50},
            {"id": 2, "name": "Chicken", "category": "Meat", "quantity": 25, "unit": "kg", "cost": 8.99},
        ]

        # Food ordering system data
        self.menu_items = {
            "Pizza": 250,
            "Burger": 120,
            "Pasta": 180,
            "Fries": 90,
            "Cold Drink": 60,
            "Chicken Tikka": 300,
            "Palak Paneer": 150,
            "Naan": 40,
            "Paneer Butter masala": 180,
            "Ice Cream": 100,
            "Choco Eclair": 80,
            "Shawarma":90
        }

        self.current_order = []  # Holds the items in the current order
        self.order_history = []  # Stores all past orders
        self.bills = []  # Stores generated bills

        self.next_ids = {"att": 3, "table": 3, "res": 2, "inv": 3, "order": 1, "bill": 1}
        self.current_module = None

        self.setup_styles()
        self.show_home()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')  # Modern and clean theme
        style.configure('Title.TLabel', font=('Segoe UI', 24, 'bold'))  # For big titles
        style.configure('Card.TFrame', background='white', relief='flat')  # For white cards
        style.configure('Modern.Treeview', rowheight=25, fieldbackground='white')  # For tables

    def clear_frame(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_home(self):
        self.clear_frame()
        self.current_module = "home"

        # Header
        header = tk.Frame(self.root, bg='#2E7D32', height=100)
        header.pack(fill='x')
        header.pack_propagate(False)

        #Green bar
        tk.Label(header, text="🍽️ Restaurant Management System",
                 font=('Segoe UI', 28, 'bold'), fg='white', bg='#2E7D32').pack(pady=30)

        # Main content
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill='both', expand=True, padx=50, pady=50)

        # Module cards - Updated to include new modules
        modules = [
            ("👥 Employee Attendance", "Manage employee check-in/out", self.show_attendance, '#1976D2'),
            ("🍽️ Table Management", "Handle table reservations", self.show_tables, '#D84315'),
            ("📦 Inventory Management", "Track restaurant inventory", self.show_inventory, '#2E7D32'),
            ("🍕 Food Ordering", "Take customer orders", self.show_food_ordering, '#FF9800'),
            ("💳 Billing System", "Generate bills & payments", self.show_billing, '#9C27B0'),
        ]
        # Iterate over each module along with its index.
        # Each item in 'modules' is a tuple: (title, description, command_function, color)
        for i, (title, desc, command, color) in enumerate(modules):
            # Calculate the position for a 2-column grid layout
            row = i // 2  # Integer division gives the current row
            col = i % 2  # Modulo alternates columns between 0 and 1

            # Create a card frame to group the module's title, description, and button
            card = tk.Frame(
                main_frame,  # Place this card inside the main_frame
                bg='white',  # Background color of the card
                relief='raised',  # Gives the frame a subtle 3D effect
                bd=2  # Border width
            )

            # Place the card at the calculated grid position with padding and expansion
            card.grid(
                row=row,
                column=col,
                padx=20, pady=20,  # Space around each card
                sticky='nsew',  # Card will expand to fill its grid cell
                ipadx=20, ipady=20  # Internal padding for better spacing
            )

            # Add a bold title label with custom font and color
            tk.Label(
                card,
                text=title,  # Module title (e.g., "Inventory Management")
                font=('Segoe UI', 18, 'bold'),
                bg='white', fg=color  # Text in theme color
            ).pack(pady=(10, 5))  # Padding above and below the title

            # Add a smaller description label below the title
            tk.Label(
                card,
                text=desc,  # Short description of the module
                font=('Segoe UI', 12),
                bg='white', fg='#666'  # Lighter text color for subtlety
            ).pack(pady=(0, 15))  # Space below the description

            # Add a flat-style button to trigger the module's function
            btn = tk.Button(
                card,
                text="Open Module",  # Button text
                command=command,  # Function to execute on click
                font=('Segoe UI', 12, 'bold'),
                bg=color, fg='white',  # Theme-colored button with white text
                relief='flat',  # Flat button style (no border)
                padx=30, pady=10,  # Padding inside the button
                cursor='hand2'  # Changes mouse to hand pointer on hover
            )
            btn.pack()  # Pack the button inside the card

        # Exit button
        exit_frame = tk.Frame(main_frame, bg='#f0f0f0')
        exit_frame.grid(row=3, column=0, columnspan=2, pady=30)

        tk.Button(exit_frame, text="🚪 Exit Application", command=self.root.quit,
                  font=('Segoe UI', 14, 'bold'), bg='#f44336', fg='white',
                  relief='flat', padx=40, pady=15, cursor='hand2').pack()

        # Configure grid weights
        for i in range(2):
            main_frame.columnconfigure(i, weight=1)
        for i in range(4):  # Updated to 4 rows
            main_frame.rowconfigure(i, weight=1)

    def create_module_header(self, title, color):
        # Creates a header bar with the module title and a Home button
        header = tk.Frame(self.root, bg=color, height=80)
        header.pack(fill='x')
        header.pack_propagate(False)

        header_content = tk.Frame(header, bg=color)
        header_content.pack(fill='both', expand=True)

        tk.Label(header_content, text=title, font=('Segoe UI', 20, 'bold'),
                 fg='white', bg=color).pack(side='left', padx=20, pady=20)

        tk.Button(header_content, text="🏠 Home", command=self.show_home,
                  font=('Segoe UI', 12, 'bold'), bg='white', fg=color,
                  relief='flat', padx=20, pady=8, cursor='hand2').pack(side='right', padx=20, pady=20)

    def show_attendance(self):
        # Clears previous UI and sets up the Employee Attendance module
        self.clear_frame()
        self.current_module = "attendance"
        self.create_module_header("👥 Employee Attendance", '#1976D2')

        main = tk.Frame(self.root, bg='#f0f0f0')
        main.pack(fill='both', expand=True, padx=20, pady=20)

        # Left panel - form to mark attendance
        left = ttk.Frame(main, style='Card.TFrame', padding=20)
        left.pack(side='left', fill='y', padx=(0, 10))

        tk.Label(left, text="Mark Attendance", font=('Segoe UI', 14, 'bold'), bg='white').pack(pady=(0, 15))

        # Employee dropdown
        tk.Label(left, text="Employee:", bg='white').pack(anchor='w')
        self.emp_var = tk.StringVar()
        emp_combo = ttk.Combobox(left, textvariable=self.emp_var, width=25)
        emp_combo['values'] = [f"{emp['name']}" for emp in self.employees]
        emp_combo.pack(pady=(5, 10), fill='x')

        # Check-in time
        tk.Label(left, text="Check In (HH:MM):", bg='white').pack(anchor='w')
        self.checkin_entry = tk.Entry(left, width=25)
        self.checkin_entry.pack(pady=(5, 10), fill='x')

        # Check-out time
        tk.Label(left, text="Check Out (HH:MM):", bg='white').pack(anchor='w')
        self.checkout_entry = tk.Entry(left, width=25)
        self.checkout_entry.pack(pady=(5, 10), fill='x')

        # Status dropdown
        tk.Label(left, text="Status:", bg='white').pack(anchor='w')
        self.status_var = tk.StringVar(value="Present")
        status_combo = ttk.Combobox(left, textvariable=self.status_var, width=25)
        status_combo['values'] = ["Present", "Absent", "Late"]
        status_combo.pack(pady=(5, 15), fill='x')

        # Mark and refresh buttons
        tk.Button(left, text="✓ Mark Attendance", command=self.mark_attendance,
                  font=('Segoe UI', 11, 'bold'), bg='#1976D2', fg='white',
                  relief='flat', padx=20, pady=8).pack(fill='x', pady=5)

        tk.Button(left, text="🔄 Refresh", command=self.refresh_attendance,
                  font=('Segoe UI', 11, 'bold'), bg='#4CAF50', fg='white',
                  relief='flat', padx=20, pady=8).pack(fill='x', pady=5)

        # Right panel - shows attendance table
        right = ttk.Frame(main, style='Card.TFrame', padding=20)
        right.pack(side='right', fill='both', expand=True)

        tk.Label(right, text="Today's Attendance", font=('Segoe UI', 14, 'bold'), bg='white').pack(pady=(0, 15))

        # Treeview to display records
        columns = ('Employee', 'Check In', 'Check Out', 'Status')
        self.att_tree = ttk.Treeview(right, columns=columns, show='headings', height=15)

        for col in columns:
            self.att_tree.heading(col, text=col)
            self.att_tree.column(col, width=120, anchor='center')

        self.att_tree.pack(fill='both', expand=True)
        self.refresh_attendance()

    def mark_attendance(self):
        try:
            # Show error if no employee is selected
            if not self.emp_var.get():
                messagebox.showerror("Error", "Please select an employee!")
                return

            # Get selected employee's name and ID
            emp_name = self.emp_var.get()
            emp_id = next(emp['id'] for emp in self.employees if emp['name'] == emp_name)

            # Create new attendance record
            new_record = {
                "id": self.next_ids["att"],
                "emp_id": emp_id,
                "date": date.today().strftime('%d-%m-%Y'),
                "check_in": self.checkin_entry.get(),
                "check_out": self.checkout_entry.get(),
                "status": self.status_var.get()
            }

            self.attendance.append(new_record)  # Add to attendance list
            self.next_ids["att"] += 1  # Increment next attendance ID

            # Clear entry fields after marking
            self.checkin_entry.delete(0, tk.END)
            self.checkout_entry.delete(0, tk.END)

            self.refresh_attendance()  # Refresh table
            messagebox.showinfo("Success", f"Attendance marked for {emp_name}")

        except Exception as e:
            messagebox.showerror("Error", str(e))  # Show error if something goes wrong

    def refresh_attendance(self):
        # Clear existing rows
        for item in self.att_tree.get_children():
            self.att_tree.delete(item)

        today = date.today().strftime('%d-%m-%Y')  # Get today's date
        for att in self.attendance:
            if att['date'] == today:
                emp = next(emp for emp in self.employees if emp['id'] == att['emp_id'])
                self.att_tree.insert('', 'end', values=(
                    emp['name'], att['check_in'], att['check_out'], att['status']))

    def show_tables(self):
        self.clear_frame()  # Clear previous module
        self.current_module = "tables"
        self.create_module_header("🍽️ Table Management", '#D84315')

        main = tk.Frame(self.root, bg='#f0f0f0')
        main.pack(fill='both', expand=True, padx=20, pady=20)

        # Left panel - Reservation form
        left = ttk.Frame(main, style='Card.TFrame', padding=20)
        left.pack(side='left', fill='y', padx=(0, 10))

        tk.Label(left, text="New Reservation", font=('Segoe UI', 14, 'bold'),
                 bg='white').pack(pady=(0, 15))

        # Input fields
        fields = [("Customer Name:", "customer"), ("Phone:", "phone"),
                  ("Date (DD-MM-YYYY):", "date"), ("Time (HH:MM):", "time")]

        self.res_entries = {}
        for label, field in fields:
            tk.Label(left, text=label, bg='white').pack(anchor='w')
            entry = tk.Entry(left, width=25)
            entry.pack(pady=(5, 10), fill='x')
            self.res_entries[field] = entry

        # Table selection dropdown
        tk.Label(left, text="Table:", bg='white').pack(anchor='w')
        self.table_var = tk.StringVar()
        self.table_combo = ttk.Combobox(left, textvariable=self.table_var, width=25)
        self.table_combo['values'] = [f"{t['number']} (Cap: {t['capacity']})" for t in self.tables if t['status'] == 'Available']
        self.table_combo.pack(pady=(5, 15), fill='x')

        # Reservation action buttons
        tk.Button(left, text="📝 Add Reservation", command=self.add_reservation,
                  font=('Segoe UI', 11, 'bold'), bg='#D84315', fg='white',
                  relief='flat', padx=20, pady=8).pack(fill='x', pady=5)

        tk.Button(left, text="🔄 Refresh", command=self.refresh_tables,
                  font=('Segoe UI', 11, 'bold'), bg='#4CAF50', fg='white',
                  relief='flat', padx=20, pady=8).pack(fill='x', pady=5)

        # Right panel - Table and reservation view
        right = ttk.Frame(main, style='Card.TFrame', padding=20)
        right.pack(side='right', fill='both', expand=True)

        tk.Label(right, text="Tables & Reservations", font=('Segoe UI', 14, 'bold'),
                 bg='white').pack(pady=(0, 15))

        # Show table availability
        tk.Label(right, text="Tables:", font=('Segoe UI', 12, 'bold'), bg='white').pack(anchor='w')

        table_frame = tk.Frame(right, bg='white')
        table_frame.pack(fill='x', pady=(5, 15))

        for table in self.tables:
            color = '#4CAF50' if table['status'] == 'Available' else '#f44336'
            tk.Label(table_frame, text=f"{table['number']} ({table['status']})",
                     bg=color, fg='white', font=('Segoe UI', 10, 'bold'),
                     padx=10, pady=5).pack(side='left', padx=5)

        # Reservation list using Treeview
        tk.Label(right, text="Reservations:", font=('Segoe UI', 12, 'bold'),
                 bg='white').pack(anchor='w', pady=(15, 5))

        res_columns = ('Customer', 'Phone', 'Table', 'Date', 'Time')
        self.res_tree = ttk.Treeview(right, columns=res_columns, show='headings', height=10)

        for col in res_columns:
            self.res_tree.heading(col, text=col)
            self.res_tree.column(col, width=100, anchor='center')

        self.res_tree.pack(fill='both', expand=True)
        self.refresh_tables()

    def add_reservation(self):
    try:
        # Ensure all fields are filled
        if not all(entry.get().strip() for entry in self.res_entries.values()) or not self.table_var.get():
            messagebox.showerror("Error", "Please fill all fields!")
            return

        # Extract table number and ID
        table_num = self.table_var.get().split()[0]
        table_id = next(t['id'] for t in self.tables if t['number'] == table_num)

        # Set the table's status to "Occupied"
        for t in self.tables:
            if t['id'] == table_id:
                t['status'] = "Occupied"

        # Create a new reservation record
        new_res = {
            "id": self.next_ids["res"],
            "table_id": table_id,
            "customer": self.res_entries["customer"].get(),
            "phone": self.res_entries["phone"].get(),
            "date": self.res_entries["date"].get(),
            "time": self.res_entries["time"].get()
        }

        self.reservations.append(new_res)  # Add to reservation list
        self.next_ids["res"] += 1  # Update reservation ID

        # Clear form inputs
        for entry in self.res_entries.values():
            entry.delete(0, tk.END)
        self.table_var.set("")  # Clear table selection

        self.refresh_tables()  # Refresh view (updates table colors and reservation list)

        # --- Refresh the table ComboBox to only show available tables ---
        self.table_combo['values'] = [f"{t['number']} (Cap: {t['capacity']})" for t in self.tables if t['status'] == 'Available']

        messagebox.showinfo("Success", "Reservation added successfully!")

    except Exception as e:
        messagebox.showerror("Error", str(e))

    def refresh_tables(self):
        if hasattr(self, 'res_tree'):
            for item in self.res_tree.get_children():
                self.res_tree.delete(item)

            # Reload all reservations into the table
            for res in self.reservations:
                table = next(t for t in self.tables if t['id'] == res['table_id'])
                self.res_tree.insert('', 'end', values=(
                    res['customer'], res['phone'], table['number'], res['date'], res['time']))

    def show_inventory(self):
        self.clear_frame()  # Clear previous screen
        self.current_module = "inventory"
        self.create_module_header("📦 Inventory Management", '#2E7D32')

        main = tk.Frame(self.root, bg='#f0f0f0')
        main.pack(fill='both', expand=True, padx=20, pady=20)

        # Left panel - Add inventory item
        left = ttk.Frame(main, style='Card.TFrame', padding=20)
        left.pack(side='left', fill='y', padx=(0, 10))

        tk.Label(left, text="Add New Item", font=('Segoe UI', 14, 'bold'),
                 bg='white').pack(pady=(0, 15))

        # Inventory form fields
        fields = [("Item Name:", "name"), ("Category:", "category"),
                  ("Quantity:", "quantity"), ("Unit:", "unit"), ("Cost (₹):", "cost")]

        self.inv_entries = {}
        for label, field in fields:
            tk.Label(left, text=label, bg='white').pack(anchor='w')
            entry = tk.Entry(left, width=25)
            entry.pack(pady=(5, 10), fill='x')
            self.inv_entries[field] = entry

        # Inventory buttons
        tk.Button(left, text="➕ Add Item", command=self.add_inventory_item,
                  font=('Segoe UI', 11, 'bold'), bg='#2E7D32', fg='white',
                  relief='flat', padx=20, pady=8).pack(fill='x', pady=5)

        tk.Button(left, text="🔄 Refresh", command=self.refresh_inventory,
                  font=('Segoe UI', 11, 'bold'), bg='#4CAF50', fg='white',
                  relief='flat', padx=20, pady=8).pack(fill='x', pady=5)

        tk.Button(left, text="📊 Report", command=self.inventory_report,
                  font=('Segoe UI', 11, 'bold'), bg='#2196F3', fg='white',
                  relief='flat', padx=20, pady=8).pack(fill='x', pady=5)

        # Right panel - Inventory display
        right = ttk.Frame(main, style='Card.TFrame', padding=20)
        right.pack(side='right', fill='both', expand=True)

        tk.Label(right, text="Current Inventory", font=('Segoe UI', 14, 'bold'),
                 bg='white').pack(pady=(0, 15))

        # Inventory search bar
        search_frame = tk.Frame(right, bg='white')
        search_frame.pack(fill='x', pady=(0, 10))

        tk.Label(search_frame, text="🔍 Search:", bg='white').pack(side='left')
        self.search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, width=30)
        search_entry.pack(side='left', padx=(10, 0))
        search_entry.bind('<KeyRelease>', self.filter_inventory)

        # Inventory table setup
        inv_columns = ('Name', 'Category', 'Quantity', 'Unit', 'Cost', 'Total')
        self.inv_tree = ttk.Treeview(right, columns=inv_columns, show='headings', height=15)

        for col in inv_columns:
            self.inv_tree.heading(col, text=col)
            self.inv_tree.column(col, width=100, anchor='center')

        self.inv_tree.pack(fill='both', expand=True)
        self.refresh_inventory()

    def add_inventory_item(self):
        try:
            # Read input values
            name = self.inv_entries["name"].get().strip()
            category = self.inv_entries["category"].get().strip()
            quantity = float(self.inv_entries["quantity"].get())
            unit = self.inv_entries["unit"].get().strip()
            cost = float(self.inv_entries["cost"].get())

            # Ensure required fields are filled
            if not all([name, category, unit]):
                messagebox.showerror("Error", "Please fill all fields!")
                return

            # Create inventory item
            new_item = {
                "id": self.next_ids["inv"],
                "name": name, "category": category,
                "quantity": quantity, "unit": unit, "cost": cost
            }

            self.inventory.append(new_item)  # Add item to list
            self.next_ids["inv"] += 1  # Increment item ID

            # Clear input fields
            for entry in self.inv_entries.values():
                entry.delete(0, tk.END)

            self.refresh_inventory()  # Update display
            messagebox.showinfo("Success", f"Added {name} to inventory!")

        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers!")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def refresh_inventory(self):
        # Clear existing items
        for item in self.inv_tree.get_children():
            self.inv_tree.delete(item)

        # Reload inventory into the table
        for item in self.inventory:
            total = item['quantity'] * item['cost']
            self.inv_tree.insert('', 'end', values=(
                item['name'], item['category'], f"{item['quantity']:.1f}",
                item['unit'], f"₹{item['cost']:.2f}", f"₹{total:.2f}"))

    def filter_inventory(self, event=None):
        search_term = self.search_var.get().lower()

        # Clear tree before applying search filter
        for item in self.inv_tree.get_children():
            self.inv_tree.delete(item)

        # Show only matching results
        for item in self.inventory:
            if search_term in item['name'].lower() or search_term in item['category'].lower():
                total = item['quantity'] * item['cost']
                self.inv_tree.insert('', 'end', values=(
                    item['name'], item['category'], f"{item['quantity']:.1f}",
                    item['unit'], f"₹{item['cost']:.2f}", f"₹{total:.2f}"))

    def inventory_report(self):
        total_items = len(self.inventory)
        total_value = sum(item['quantity'] * item['cost'] for item in self.inventory)
        categories = set(item['category'] for item in self.inventory)

        report = f"""📊 INVENTORY REPORT

Total Items: {total_items}
Total Value: ₹{total_value:.2f}
Categories: {len(categories)}

Category Breakdown:
{chr(10).join(f"• {cat}" for cat in sorted(categories))}"""

        messagebox.showinfo("Inventory Report", report)

    # Food Ordering System
    def show_food_ordering(self):
        self.clear_frame()
        self.current_module = "food_ordering"
        self.create_module_header("🍕 Food Ordering System", '#FF9800')

        main = tk.Frame(self.root, bg='#f0f0f0')
        main.pack(fill='both', expand=True, padx=20, pady=20)

        # Left panel - Menu
        left = ttk.Frame(main, style='Card.TFrame', padding=20)
        left.pack(side='left', fill='y', padx=(0, 10))

        tk.Label(left, text="Menu Items", font=('Segoe UI', 14, 'bold'),
                 bg='white').pack(pady=(0, 15))

        # Customer info
        tk.Label(left, text="Customer Name:", bg='white').pack(anchor='w')
        self.customer_name_entry = tk.Entry(left, width=25)
        self.customer_name_entry.pack(pady=(5, 10), fill='x')

        tk.Label(left, text="Table Number:", bg='white').pack(anchor='w')
        self.order_table_var = tk.StringVar()
        table_combo = ttk.Combobox(left, textvariable=self.order_table_var, width=25)
        table_combo['values'] = [t['number'] for t in self.tables if t['status'] == 'Available']
        table_combo.pack(pady=(5, 15), fill='x')

        # Menu items
        menu_frame = tk.Frame(left, bg='white')
        menu_frame.pack(fill='both', expand=True, pady=(0, 15))

        # Create scrollable frame for menu
        canvas = tk.Canvas(menu_frame, bg='white', height=300)
        scrollbar = ttk.Scrollbar(menu_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # Add menu items
        for item, price in self.menu_items.items():
            item_frame = tk.Frame(scrollable_frame, bg='white', relief='ridge', bd=1)
            item_frame.pack(fill='x', pady=2, padx=5)

            tk.Label(item_frame, text=f"{item} - ₹{price}", bg='white',
                     font=('Segoe UI', 11)).pack(side='left', padx=10, pady=5)

            tk.Button(item_frame, text="Add",
                      command=lambda i=item: self.add_to_order(i),
                      bg='#FF9800', fg='white', relief='flat',
                      font=('Segoe UI', 9, 'bold')).pack(side='right', padx=10, pady=2)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Control buttons
        tk.Button(left, text="🛒 Complete Order", command=self.complete_order,
                  font=('Segoe UI', 11, 'bold'), bg='#4CAF50', fg='white',
                  relief='flat', padx=20, pady=8).pack(fill='x', pady=5)

        tk.Button(left, text="🗑️ Clear Order", command=self.clear_order,
                  font=('Segoe UI', 11, 'bold'), bg='#f44336', fg='white',
                  relief='flat', padx=20, pady=8).pack(fill='x', pady=5)

        # Right panel - Current order
        right = ttk.Frame(main, style='Card.TFrame', padding=20)
        right.pack(side='right', fill='both', expand=True)

        tk.Label(right, text="Current Order", font=('Segoe UI', 14, 'bold'),
                 bg='white').pack(pady=(0, 15))

        # Order display
        self.order_listbox = tk.Listbox(right, font=('Segoe UI', 11), height=15)
        self.order_listbox.pack(fill='both', expand=True, pady=(0, 10))

        # Total display
        self.total_label = tk.Label(right, text="Total: ₹0", font=('Segoe UI', 16, 'bold'),
                                    bg='white', fg='#FF9800')
        self.total_label.pack(pady=10)

        self.refresh_order_display()

    def add_to_order(self, item):
        if not self.customer_name_entry.get().strip():
            messagebox.showerror("Error", "Please enter customer name!")
            return

        self.current_order.append(item)
        self.refresh_order_display()
        messagebox.showinfo("Added", f"{item} added to order!")

    def refresh_order_display(self):
        self.order_listbox.delete(0, tk.END)
        total = 0

        for item in self.current_order:
            price = self.menu_items[item]
            total += price
            self.order_listbox.insert(tk.END, f"{item} - ₹{price}")

        self.total_label.config(text=f"Total: ₹{total}")

    def clear_order(self):
        self.current_order.clear()
        self.refresh_order_display()
        messagebox.showinfo("Cleared", "Order cleared!")

    def complete_order(self):
        if not self.current_order:
            messagebox.showerror("Error", "No items in order!")
            return

        if not self.customer_name_entry.get().strip():
            messagebox.showerror("Error", "Please enter customer name!")
            return

        total = sum(self.menu_items[item] for item in self.current_order)

        order_data = {
            "id": self.next_ids["order"],
            "customer": self.customer_name_entry.get().strip(),
            "table": self.order_table_var.get(),
            "items": self.current_order.copy(),
            "total": total,
            "date": date.today().strftime('%d-%m-%Y'),
            "time": datetime.now().strftime('%H:%M'),
            "status": "Completed"
        }

        self.order_history.append(order_data)
        self.next_ids["order"] += 1

        # Clear current order
        self.current_order.clear()
        self.customer_name_entry.delete(0, tk.END)
        self.order_table_var.set("")
        self.refresh_order_display()

        messagebox.showinfo("Success", f"Order completed! Total: ₹{total}")

    # Billing System
    def show_billing(self):
        self.clear_frame()
        self.current_module = "billing"
        self.create_module_header("💳 Billing System", '#9C27B0')

        main = tk.Frame(self.root, bg='#f0f0f0')
        main.pack(fill='both', expand=True, padx=20, pady=20)

        # Left panel - Generate bill
        left = ttk.Frame(main, style='Card.TFrame', padding=20)
        left.pack(side='left', fill='y', padx=(0, 10))

        tk.Label(left, text="Generate Bill", font=('Segoe UI', 14, 'bold'),
                 bg='white').pack(pady=(0, 15))

        # Bill form
        tk.Label(left, text="Select Order:", bg='white').pack(anchor='w')
        self.bill_order_var = tk.StringVar()
        self.bill_order_combo = ttk.Combobox(left, textvariable=self.bill_order_var, width=25)
        self.refresh_order_combo()
        self.bill_order_combo.pack(pady=(5, 10), fill='x')
        self.bill_order_combo.bind('<<ComboboxSelected>>', self.on_order_select)

        # Customer details
        tk.Label(left, text="Customer Name:", bg='white').pack(anchor='w')
        self.bill_customer_entry = tk.Entry(left, width=25)
        self.bill_customer_entry.pack(pady=(5, 10), fill='x')

        tk.Label(left, text="Table Number:", bg='white').pack(anchor='w')
        self.bill_table_entry = tk.Entry(left, width=25)
        self.bill_table_entry.pack(pady=(5, 10), fill='x')

        # Payment details
        tk.Label(left, text="Payment Method:", bg='white').pack(anchor='w')
        self.payment_method_var = tk.StringVar(value="Cash")
        payment_combo = ttk.Combobox(left, textvariable=self.payment_method_var, width=25)
        payment_combo['values'] = ["Cash", "Card", "UPI", "Online"]
        payment_combo.pack(pady=(5, 10), fill='x')

        tk.Label(left, text="Discount (%):", bg='white').pack(anchor='w')
        self.discount_entry = tk.Entry(left, width=25)
        self.discount_entry.insert(0, "0")
        self.discount_entry.pack(pady=(5, 10), fill='x')

        tk.Label(left, text="Tax (%):", bg='white').pack(anchor='w')
        self.tax_entry = tk.Entry(left, width=25)
        self.tax_entry.insert(0, "18")
        self.tax_entry.pack(pady=(5, 15), fill='x')

        # Buttons
        tk.Button(left, text="🧾 Generate Bill", command=self.generate_bill,
                  font=('Segoe UI', 11, 'bold'), bg='#9C27B0', fg='white',
                  relief='flat', padx=20, pady=8).pack(fill='x', pady=5)

        tk.Button(left, text="💰 Process Payment", command=self.process_payment,
                  font=('Segoe UI', 11, 'bold'), bg='#4CAF50', fg='white',
                  relief='flat', padx=20, pady=8).pack(fill='x', pady=5)

        tk.Button(left, text="🔄 Refresh", command=self.refresh_billing,
                  font=('Segoe UI', 11, 'bold'), bg='#2196F3', fg='white',
                  relief='flat', padx=20, pady=8).pack(fill='x', pady=5)

        # Right panel - Bill display and history
        right = ttk.Frame(main, style='Card.TFrame', padding=20)
        right.pack(side='right', fill='both', expand=True)

        # Notebook for tabs
        notebook = ttk.Notebook(right)
        notebook.pack(fill='both', expand=True)

        # Bill preview tab
        bill_frame = ttk.Frame(notebook)
        notebook.add(bill_frame, text="Bill Preview")

        tk.Label(bill_frame, text="Bill Preview", font=('Segoe UI', 14, 'bold'),
                 bg='white').pack(pady=(0, 15))

        self.bill_text = tk.Text(bill_frame, font=('Courier', 10), height=20, width=50)
        self.bill_text.pack(fill='both', expand=True)

        # Bill history tab
        history_frame = ttk.Frame(notebook)
        notebook.add(history_frame, text="Bill History")

        tk.Label(history_frame, text="Bill History", font=('Segoe UI', 14, 'bold'),
                 bg='white').pack(pady=(0, 15))

        # Search bills
        search_frame = tk.Frame(history_frame, bg='white')
        search_frame.pack(fill='x', pady=(0, 10))

        tk.Label(search_frame, text="🔍 Search:", bg='white').pack(side='left')
        self.bill_search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, textvariable=self.bill_search_var, width=30)
        search_entry.pack(side='left', padx=(10, 0))
        search_entry.bind('<KeyRelease>', self.filter_bills)

        # Bills treeview
        bill_columns = ('Bill ID', 'Customer', 'Table', 'Amount', 'Date', 'Status')
        self.bill_tree = ttk.Treeview(history_frame, columns=bill_columns, show='headings', height=15)

        for col in bill_columns:
            self.bill_tree.heading(col, text=col)
            self.bill_tree.column(col, width=100, anchor='center')

        self.bill_tree.pack(fill='both', expand=True)

        self.refresh_billing()

    def refresh_order_combo(self):
        completed_orders = [f"Order #{order['id']} - {order['customer']} (₹{order['total']})"
                            for order in self.order_history if order['status'] == 'Completed']
        self.bill_order_combo['values'] = completed_orders

    def on_order_select(self, event=None):
        selection = self.bill_order_var.get()
        if selection:
            order_id = int(selection.split('#')[1].split(' -')[0])
            order = next(order for order in self.order_history if order['id'] == order_id)

            self.bill_customer_entry.delete(0, tk.END)
            self.bill_customer_entry.insert(0, order['customer'])

            self.bill_table_entry.delete(0, tk.END)
            self.bill_table_entry.insert(0, order['table'])

    def generate_bill(self):
        try:
            if not self.bill_order_var.get():
                messagebox.showerror("Error", "Please select an order!")
                return

            order_id = int(self.bill_order_var.get().split('#')[1].split(' -')[0])
            order = next(order for order in self.order_history if order['id'] == order_id)

            discount = float(self.discount_entry.get() or 0) / 100
            tax = float(self.tax_entry.get() or 0) / 100

            subtotal = order['total']
            discount_amount = subtotal * discount
            taxable_amount = subtotal - discount_amount
            tax_amount = taxable_amount * tax
            final_total = taxable_amount + tax_amount

            # Generate bill text
            bill_text = f"""
{'=' * 50}
           RESTAURANT BILL
{'=' * 50}

Bill ID: B{self.next_ids['bill']:04d}
Date: {date.today().strftime('%d-%m-%Y')}
Time: {datetime.now().strftime('%H:%M:%S')}

Customer: {order['customer']}
Table: {order['table']}

{'=' * 50}
ITEMS ORDERED:
{'=' * 50}
"""

            for item in order['items']:
                price = self.menu_items[item]
                bill_text += f"{item:<30} ₹{price:>8.2f}\n"

            bill_text += f"""
{'=' * 50}
Subtotal:        ₹{subtotal:>8.2f}
Discount ({discount * 100:.1f}%): -₹{discount_amount:>8.2f}
Taxable Amount:  ₹{taxable_amount:>8.2f}
Tax ({tax * 100:.1f}%):       ₹{tax_amount:>8.2f}
{'=' * 50}
TOTAL:           ₹{final_total:>8.2f}
{'=' * 50}

Payment Method: {self.payment_method_var.get()}

Thank you for dining with us!
{'=' * 50}
"""

            self.bill_text.delete(1.0, tk.END)
            self.bill_text.insert(1.0, bill_text)

            # Store bill data
            self.current_bill_data = {
                "id": self.next_ids["bill"],
                "order_id": order_id,
                "customer": order['customer'],
                "table": order['table'],
                "items": order['items'],
                "subtotal": subtotal,
                "discount": discount_amount,
                "tax": tax_amount,
                "total": final_total,
                "payment_method": self.payment_method_var.get(),
                "date": date.today().strftime('%d-%m-%Y'),
                "time": datetime.now().strftime('%H:%M:%S'),
                "status": "Generated"
            }

        except Exception as e:
            messagebox.showerror("Error", f"Error generating bill: {str(e)}")

    def process_payment(self):
        try:
            if not hasattr(self, 'current_bill_data'):
                messagebox.showerror("Error", "Please generate a bill first!")
                return

            # Add bill to history
            self.current_bill_data["status"] = "Paid"
            self.bills.append(self.current_bill_data.copy())
            self.next_ids["bill"] += 1

            # Clear form
            self.bill_order_var.set("")
            self.bill_customer_entry.delete(0, tk.END)
            self.bill_table_entry.delete(0, tk.END)
            self.bill_text.delete(1.0, tk.END)

            self.refresh_billing()
            messagebox.showinfo("Success",
                                f"Payment processed successfully!\nTotal: ₹{self.current_bill_data['total']:.2f}")

            delattr(self, 'current_bill_data')

        except Exception as e:
            messagebox.showerror("Error", f"Error processing payment: {str(e)}")

    def refresh_billing(self):
        # Refresh order combo
        self.refresh_order_combo()

        # Refresh bill history
        if hasattr(self, 'bill_tree'):
            for item in self.bill_tree.get_children():
                self.bill_tree.delete(item)

            for bill in self.bills:
                self.bill_tree.insert('', 'end', values=(
                    f"B{bill['id']:04d}", bill['customer'], bill['table'],
                    f"₹{bill['total']:.2f}", bill['date'], bill['status']))

    def filter_bills(self, event=None):
        search_term = self.bill_search_var.get().lower()

        for item in self.bill_tree.get_children():
            self.bill_tree.delete(item)

        for bill in self.bills:
            if (search_term in bill['customer'].lower() or
                    search_term in bill['table'].lower() or
                    search_term in f"B{bill['id']:04d}".lower()):
                self.bill_tree.insert('', 'end', values=(
                    f"B{bill['id']:04d}", bill['customer'], bill['table'],
                    f"₹{bill['total']:.2f}", bill['date'], bill['status']))

def main():
    root = tk.Tk()
    app = RestaurantManagementApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
