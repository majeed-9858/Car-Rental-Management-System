"""
Main application for Car Rental Management System
Console-based menu-driven interface
"""

from rental_system import RentalSystem
from datetime import datetime


class CarRentalApp:
    """Main application class for the Car Rental Management System"""
    
    def __init__(self):
        """Initialize the application"""
        self.rental_system = RentalSystem()
        # Try to load data, but don't fail if it doesn't exist
        try:
            self.rental_system.load_data()
        except:
            pass  # Start with empty system if no data files
    
    def display_main_menu(self):
        """Display the main menu"""
        print("\n" + "="*50)
        print("    Car Rental Management System")
        print("="*50)
        print("1. Manage Vehicles")
        print("2. Manage Customers")
        print("3. Manage Bookings")
        print("4. Reports")
        print("5. Save & Exit")
        print("="*50)
    
    def display_vehicle_menu(self):
        """Display vehicle management menu"""
        print("\n" + "-"*30)
        print("    Vehicle Management")
        print("-"*30)
        print("1. Add Vehicle")
        print("2. Edit Vehicle")
        print("3. Remove Vehicle")
        print("4. List All Vehicles")
        print("5. List Available Vehicles")
        print("6. Search Vehicle by Registration")
        print("7. Back to Main Menu")
        print("-"*30)
    
    def display_customer_menu(self):
        """Display customer management menu"""
        print("\n" + "-"*30)
        print("    Customer Management")
        print("-"*30)
        print("1. Add Customer")
        print("2. Edit Customer")
        print("3. Remove Customer")
        print("4. List All Customers")
        print("5. Search Customer by Name")
        print("6. Back to Main Menu")
        print("-"*30)
    
    def display_booking_menu(self):
        """Display booking management menu"""
        print("\n" + "-"*30)
        print("    Booking Management")
        print("-"*30)
        print("1. Create Booking")
        print("2. Close Booking")
        print("3. Cancel Booking")
        print("4. List Active Bookings")
        print("5. List All Bookings")
        print("6. Back to Main Menu")
        print("-"*30)
    
    def display_reports_menu(self):
        """Display reports menu"""
        print("\n" + "-"*30)
        print("    Reports")
        print("-"*30)
        print("1. Revenue Report")
        print("2. Booking History")
        print("3. Available Vehicles Report")
        print("4. Back to Main Menu")
        print("-"*30)
    
    def get_user_input(self, prompt, input_type=str):
        """Get user input with type validation"""
        while True:
            try:
                value = input(prompt)
                if input_type == int:
                    return int(value)
                elif input_type == float:
                    return float(value)
                else:
                    return value.strip()
            except ValueError:
                print("Invalid input. Please try again.")
    
    def get_date_input(self, prompt):
        """Get date input in YYYY-MM-DD format"""
        while True:
            date_str = input(f"{prompt} (YYYY-MM-DD): ").strip()
            try:
                datetime.strptime(date_str, "%Y-%m-%d")
                return date_str
            except ValueError:
                print("Invalid date format. Please use YYYY-MM-DD.")
    
    def handle_vehicle_management(self):
        """Handle vehicle management operations"""
        while True:
            self.display_vehicle_menu()
            choice = self.get_user_input("Enter your choice (1-7): ", int)
            
            if choice == 1:
                self.add_vehicle()
            elif choice == 2:
                self.edit_vehicle()
            elif choice == 3:
                self.remove_vehicle()
            elif choice == 4:
                self.list_all_vehicles()
            elif choice == 5:
                self.list_available_vehicles()
            elif choice == 6:
                self.search_vehicle_by_reg()
            elif choice == 7:
                break
            else:
                print("Invalid choice. Please try again.")
    
    def add_vehicle(self):
        """Add a new vehicle"""
        print("\n--- Add New Vehicle ---")
        try:
            make = self.get_user_input("Enter vehicle make: ")
            model = self.get_user_input("Enter vehicle model: ")
            year = self.get_user_input("Enter vehicle year: ", int)
            reg_number = self.get_user_input("Enter registration number: ")
            daily_rate = self.get_user_input("Enter daily rate: ", float)
            
            vehicle = self.rental_system.add_vehicle(make, model, year, reg_number, daily_rate)
            print(f"\nVehicle added successfully!")
            vehicle.display_details()
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def edit_vehicle(self):
        """Edit an existing vehicle"""
        print("\n--- Edit Vehicle ---")
        try:
            vehicle_id = self.get_user_input("Enter vehicle ID to edit: ", int)
            vehicle = self.rental_system.find_vehicle_by_id(vehicle_id)
            if not vehicle:
                print("Vehicle not found.")
                return
            
            print("Enter new values (press Enter to keep current value):")
            make = self.get_user_input(f"Make [{vehicle.get_make()}]: ") or None
            model = self.get_user_input(f"Model [{vehicle.get_model()}]: ") or None
            year_input = self.get_user_input(f"Year [{vehicle.get_year()}]: ")
            year = int(year_input) if year_input else None
            reg_number = self.get_user_input(f"Registration [{vehicle.get_registration_number()}]: ") or None
            rate_input = self.get_user_input(f"Daily Rate [{vehicle.get_daily_rate()}]: ")
            daily_rate = float(rate_input) if rate_input else None
            
            self.rental_system.edit_vehicle(vehicle_id, make, model, year, reg_number, daily_rate)
            print("Vehicle updated successfully!")
            vehicle.display_details()
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def remove_vehicle(self):
        """Remove a vehicle"""
        print("\n--- Remove Vehicle ---")
        try:
            vehicle_id = self.get_user_input("Enter vehicle ID to remove: ", int)
            confirm = input("Are you sure you want to remove this vehicle? (y/N): ").lower()
            if confirm == 'y':
                self.rental_system.remove_vehicle(vehicle_id)
                print("Vehicle removed successfully!")
            else:
                print("Operation cancelled.")
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def list_all_vehicles(self):
        """List all vehicles"""
        print("\n--- All Vehicles ---")
        vehicles = self.rental_system.get_vehicles()
        if vehicles:
            for vehicle in vehicles:
                vehicle.display_details()
        else:
            print("No vehicles found.")
    
    def list_available_vehicles(self):
        """List available vehicles"""
        print("\n--- Available Vehicles ---")
        vehicles = self.rental_system.list_available_vehicles()
        if vehicles:
            for vehicle in vehicles:
                vehicle.display_details()
        else:
            print("No available vehicles found.")
    
    def search_vehicle_by_reg(self):
        """Search vehicle by registration number"""
        print("\n--- Search Vehicle by Registration ---")
        reg_number = self.get_user_input("Enter registration number: ")
        vehicle = self.rental_system.search_vehicle_by_reg(reg_number)
        if vehicle:
            vehicle.display_details()
        else:
            print("Vehicle not found.")
    
    def handle_customer_management(self):
        """Handle customer management operations"""
        while True:
            self.display_customer_menu()
            choice = self.get_user_input("Enter your choice (1-6): ", int)
            
            if choice == 1:
                self.add_customer()
            elif choice == 2:
                self.edit_customer()
            elif choice == 3:
                self.remove_customer()
            elif choice == 4:
                self.list_all_customers()
            elif choice == 5:
                self.search_customer_by_name()
            elif choice == 6:
                break
            else:
                print("Invalid choice. Please try again.")
    
    def add_customer(self):
        """Add a new customer"""
        print("\n--- Add New Customer ---")
        try:
            name = self.get_user_input("Enter customer name: ")
            driver_license = self.get_user_input("Enter driver's license number: ")
            phone = self.get_user_input("Enter phone number: ")
            email = self.get_user_input("Enter email address: ")
            
            customer = self.rental_system.add_customer(name, driver_license, phone, email)
            print(f"\nCustomer added successfully!")
            customer.display_details()
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def edit_customer(self):
        """Edit an existing customer"""
        print("\n--- Edit Customer ---")
        try:
            customer_id = self.get_user_input("Enter customer ID to edit: ", int)
            customer = self.rental_system.find_customer_by_id(customer_id)
            if not customer:
                print("Customer not found.")
                return
            
            print("Enter new values (press Enter to keep current value):")
            name = self.get_user_input(f"Name [{customer.get_name()}]: ") or None
            driver_license = self.get_user_input(f"Driver's License [{customer.get_driver_license()}]: ") or None
            phone = self.get_user_input(f"Phone [{customer.get_phone()}]: ") or None
            email = self.get_user_input(f"Email [{customer.get_email()}]: ") or None
            
            self.rental_system.edit_customer(customer_id, name, driver_license, phone, email)
            print("Customer updated successfully!")
            customer.display_details()
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def remove_customer(self):
        """Remove a customer"""
        print("\n--- Remove Customer ---")
        try:
            customer_id = self.get_user_input("Enter customer ID to remove: ", int)
            confirm = input("Are you sure you want to remove this customer? (y/N): ").lower()
            if confirm == 'y':
                self.rental_system.remove_customer(customer_id)
                print("Customer removed successfully!")
            else:
                print("Operation cancelled.")
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def list_all_customers(self):
        """List all customers"""
        print("\n--- All Customers ---")
        customers = self.rental_system.get_customers()
        if customers:
            for customer in customers:
                customer.display_details()
        else:
            print("No customers found.")
    
    def search_customer_by_name(self):
        """Search customers by name"""
        print("\n--- Search Customer by Name ---")
        name = self.get_user_input("Enter customer name to search: ")
        customers = self.rental_system.search_customer_by_name(name)
        if customers:
            for customer in customers:
                customer.display_details()
        else:
            print("No customers found.")
    
    def handle_booking_management(self):
        """Handle booking management operations"""
        while True:
            self.display_booking_menu()
            choice = self.get_user_input("Enter your choice (1-6): ", int)
            
            if choice == 1:
                self.create_booking()
            elif choice == 2:
                self.close_booking()
            elif choice == 3:
                self.cancel_booking()
            elif choice == 4:
                self.list_active_bookings()
            elif choice == 5:
                self.list_all_bookings()
            elif choice == 6:
                break
            else:
                print("Invalid choice. Please try again.")
    
    def create_booking(self):
        """Create a new booking"""
        print("\n--- Create New Booking ---")
        try:
            # Show available vehicles
            available_vehicles = self.rental_system.list_available_vehicles()
            if not available_vehicles:
                print("No available vehicles.")
                return
            
            print("Available vehicles:")
            for vehicle in available_vehicles:
                print(f"ID: {vehicle.get_id()}, {vehicle.get_make()} {vehicle.get_model()} - ${vehicle.get_daily_rate()}/day")
            
            vehicle_id = self.get_user_input("Enter vehicle ID: ", int)
            customer_id = self.get_user_input("Enter customer ID: ", int)
            start_date = self.get_date_input("Enter start date")
            end_date = self.get_date_input("Enter end date")
            
            booking = self.rental_system.create_booking(vehicle_id, customer_id, start_date, end_date)
            print(f"\nBooking created successfully!")
            booking.display_details()
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def close_booking(self):
        """Close a booking"""
        print("\n--- Close Booking ---")
        try:
            booking_id = self.get_user_input("Enter booking ID to close: ", int)
            return_date = self.get_date_input("Enter return date")
            
            booking = self.rental_system.close_booking(booking_id, return_date)
            print("Booking closed successfully!")
            booking.display_details()
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def cancel_booking(self):
        """Cancel a booking"""
        print("\n--- Cancel Booking ---")
        try:
            booking_id = self.get_user_input("Enter booking ID to cancel: ", int)
            confirm = input("Are you sure you want to cancel this booking? (y/N): ").lower()
            if confirm == 'y':
                booking = self.rental_system.cancel_booking(booking_id)
                print("Booking cancelled successfully!")
                booking.display_details()
            else:
                print("Operation cancelled.")
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def list_active_bookings(self):
        """List active bookings"""
        print("\n--- Active Bookings ---")
        bookings = self.rental_system.get_active_bookings()
        if bookings:
            for booking in bookings:
                booking.display_details()
        else:
            print("No active bookings found.")
    
    def list_all_bookings(self):
        """List all bookings"""
        print("\n--- All Bookings ---")
        bookings = self.rental_system.get_bookings()
        if bookings:
            for booking in bookings:
                booking.display_details()
        else:
            print("No bookings found.")
    
    def handle_reports(self):
        """Handle reports operations"""
        while True:
            self.display_reports_menu()
            choice = self.get_user_input("Enter your choice (1-4): ", int)
            
            if choice == 1:
                self.revenue_report()
            elif choice == 2:
                self.booking_history()
            elif choice == 3:
                self.available_vehicles_report()
            elif choice == 4:
                break
            else:
                print("Invalid choice. Please try again.")
    
    def revenue_report(self):
        """Display revenue report"""
        print("\n--- Revenue Report ---")
        try:
            start_date = self.get_user_input("Enter start date (YYYY-MM-DD) or press Enter for all time: ") or None
            end_date = None
            if start_date:
                end_date = self.get_date_input("Enter end date")
            
            report = self.rental_system.get_revenue_report(start_date, end_date)
            print(f"Total Bookings: {report['total_bookings']}")
            print(f"Closed Bookings: {report['closed_bookings']}")
            print(f"Total Revenue: ${report['total_revenue']:.2f}")
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def booking_history(self):
        """Display booking history"""
        print("\n--- Booking History ---")
        try:
            customer_id = self.get_user_input("Enter customer ID (or press Enter for all): ") or None
            if customer_id:
                customer_id = int(customer_id)
            
            vehicle_id = self.get_user_input("Enter vehicle ID (or press Enter for all): ") or None
            if vehicle_id:
                vehicle_id = int(vehicle_id)
            
            bookings = self.rental_system.get_booking_history(customer_id, vehicle_id)
            if bookings:
                for booking in bookings:
                    booking.display_details()
            else:
                print("No bookings found.")
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def available_vehicles_report(self):
        """Display available vehicles report"""
        print("\n--- Available Vehicles Report ---")
        vehicles = self.rental_system.list_available_vehicles()
        if vehicles:
            print(f"Total Available Vehicles: {len(vehicles)}")
            for vehicle in vehicles:
                vehicle.display_details()
        else:
            print("No available vehicles found.")
    
    def run(self):
        """Run the main application loop"""
        print("Welcome to Car Rental Management System!")
        print("Loading data...")
        
        while True:
            self.display_main_menu()
            choice = self.get_user_input("Enter your choice (1-5): ", int)
            
            if choice == 1:
                self.handle_vehicle_management()
            elif choice == 2:
                self.handle_customer_management()
            elif choice == 3:
                self.handle_booking_management()
            elif choice == 4:
                self.handle_reports()
            elif choice == 5:
                try:
                    if self.rental_system.save_data():
                        print("Data saved successfully!")
                    else:
                        print("Warning: Data could not be saved, but you can still exit.")
                    print("Thank you for using Car Rental Management System!")
                    break
                except Exception as e:
                    print(f"Error saving data: {str(e)}")
                    print("Thank you for using Car Rental Management System!")
                    break
            else:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    app = CarRentalApp()
    app.run()
