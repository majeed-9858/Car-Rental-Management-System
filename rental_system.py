"""
RentalSystem class for Car Rental Management System
Implements encapsulation with private attributes and public methods
"""

import json
import os
from datetime import datetime
from vehicle import Vehicle
from customer import Customer
from booking import Booking


class RentalSystem:
    """RentalSystem class with private attributes and public methods for encapsulation"""
    
    def __init__(self):
        """Initialize the rental system"""
        self.__vehicles = []
        self.__customers = []
        self.__bookings = []
        self.__vehicle_counter = 0
        self.__customer_counter = 0
        self.__booking_counter = 0
    
    # Getters
    def get_vehicles(self):
        """Get list of vehicles"""
        return self.__vehicles.copy()
    
    def get_customers(self):
        """Get list of customers"""
        return self.__customers.copy()
    
    def get_bookings(self):
        """Get list of bookings"""
        return self.__bookings.copy()
    
    # Vehicle management methods
    def add_vehicle(self, make, model, year, registration_number, daily_rate):
        """Add a new vehicle to the system"""
        try:
            # Check for duplicate registration number
            if self.search_vehicle_by_reg(registration_number):
                raise ValueError("Vehicle with this registration number already exists")
            
            vehicle = Vehicle(make, model, year, registration_number, daily_rate)
            self.__vehicle_counter += 1
            vehicle.set_id(self.__vehicle_counter)
            self.__vehicles.append(vehicle)
            return vehicle
        except Exception as e:
            raise ValueError(f"Error adding vehicle: {str(e)}")
    
    def edit_vehicle(self, vehicle_id, make=None, model=None, year=None, 
                    registration_number=None, daily_rate=None):
        """Edit an existing vehicle"""
        vehicle = self._find_vehicle_by_id(vehicle_id)
        if not vehicle:
            raise ValueError("Vehicle not found")
        
        try:
            if make is not None:
                vehicle.set_make(make)
            if model is not None:
                vehicle.set_model(model)
            if year is not None:
                vehicle.set_year(year)
            if registration_number is not None:
                # Check for duplicate registration number
                existing = self.search_vehicle_by_reg(registration_number)
                if existing and existing.get_id() != vehicle_id:
                    raise ValueError("Vehicle with this registration number already exists")
                vehicle.set_registration_number(registration_number)
            if daily_rate is not None:
                vehicle.set_daily_rate(daily_rate)
            return vehicle
        except Exception as e:
            raise ValueError(f"Error editing vehicle: {str(e)}")
    
    def remove_vehicle(self, vehicle_id):
        """Remove a vehicle from the system"""
        vehicle = self._find_vehicle_by_id(vehicle_id)
        if not vehicle:
            raise ValueError("Vehicle not found")
        
        # Check if vehicle has active bookings
        active_bookings = [b for b in self.__bookings 
                          if b.get_vehicle_id() == vehicle_id and b.get_status() == "Active"]
        if active_bookings:
            raise ValueError("Cannot remove vehicle with active bookings")
        
        self.__vehicles.remove(vehicle)
        return True
    
    def search_vehicle_by_reg(self, registration_number):
        """Search for a vehicle by registration number"""
        for vehicle in self.__vehicles:
            if vehicle.get_registration_number().upper() == registration_number.upper():
                return vehicle
        return None
    
    def list_available_vehicles(self):
        """Get list of available vehicles"""
        return [vehicle for vehicle in self.__vehicles if vehicle.get_is_available()]
    
    def _find_vehicle_by_id(self, vehicle_id):
        """Find vehicle by ID"""
        for vehicle in self.__vehicles:
            if vehicle.get_id() == vehicle_id:
                return vehicle
        return None
    
    def find_vehicle_by_id(self, vehicle_id):
        """Public method to find vehicle by ID"""
        return self._find_vehicle_by_id(vehicle_id)
    
    # Customer management methods
    def add_customer(self, name, driver_license, phone, email):
        """Add a new customer to the system"""
        try:
            # Check for duplicate driver's license
            for customer in self.__customers:
                if customer.get_driver_license() == driver_license.upper():
                    raise ValueError("Customer with this driver's license already exists")
            
            customer = Customer(name, driver_license, phone, email)
            self.__customer_counter += 1
            customer.set_id(self.__customer_counter)
            self.__customers.append(customer)
            return customer
        except Exception as e:
            raise ValueError(f"Error adding customer: {str(e)}")
    
    def edit_customer(self, customer_id, name=None, driver_license=None, phone=None, email=None):
        """Edit an existing customer"""
        customer = self._find_customer_by_id(customer_id)
        if not customer:
            raise ValueError("Customer not found")
        
        try:
            if name is not None:
                customer.set_name(name)
            if driver_license is not None:
                # Check for duplicate driver's license
                for c in self.__customers:
                    if c.get_driver_license() == driver_license.upper() and c.get_id() != customer_id:
                        raise ValueError("Customer with this driver's license already exists")
                customer.set_driver_license(driver_license)
            if phone is not None:
                customer.set_phone(phone)
            if email is not None:
                customer.set_email(email)
            return customer
        except Exception as e:
            raise ValueError(f"Error editing customer: {str(e)}")
    
    def remove_customer(self, customer_id):
        """Remove a customer from the system"""
        customer = self._find_customer_by_id(customer_id)
        if not customer:
            raise ValueError("Customer not found")
        
        # Check if customer has active bookings
        active_bookings = [b for b in self.__bookings 
                          if b.get_customer_id() == customer_id and b.get_status() == "Active"]
        if active_bookings:
            raise ValueError("Cannot remove customer with active bookings")
        
        self.__customers.remove(customer)
        return True
    
    def search_customer_by_name(self, name):
        """Search for customers by name"""
        results = []
        name_lower = name.lower()
        for customer in self.__customers:
            if name_lower in customer.get_name().lower():
                results.append(customer)
        return results
    
    def _find_customer_by_id(self, customer_id):
        """Find customer by ID"""
        for customer in self.__customers:
            if customer.get_id() == customer_id:
                return customer
        return None
    
    def find_customer_by_id(self, customer_id):
        """Public method to find customer by ID"""
        return self._find_customer_by_id(customer_id)
    
    # Booking management methods
    def create_booking(self, vehicle_id, customer_id, start_date, end_date):
        """Create a new booking"""
        try:
            # Validate vehicle exists and is available
            vehicle = self._find_vehicle_by_id(vehicle_id)
            if not vehicle:
                raise ValueError("Vehicle not found")
            if not vehicle.get_is_available():
                raise ValueError("Vehicle is not available")
            
            # Validate customer exists
            customer = self._find_customer_by_id(customer_id)
            if not customer:
                raise ValueError("Customer not found")
            
            # Create booking
            booking = Booking(vehicle_id, customer_id, start_date, end_date)
            self.__booking_counter += 1
            booking.set_id(self.__booking_counter)
            
            # Calculate cost
            daily_rate = vehicle.get_daily_rate()
            booking.calculate_cost(daily_rate)
            
            # Mark vehicle as unavailable
            vehicle.mark_unavailable()
            
            self.__bookings.append(booking)
            return booking
        except Exception as e:
            raise ValueError(f"Error creating booking: {str(e)}")
    
    def close_booking(self, booking_id, return_date):
        """Close a booking with return date"""
        booking = self._find_booking_by_id(booking_id)
        if not booking:
            raise ValueError("Booking not found")
        
        if booking.get_status() != "Active":
            raise ValueError("Only active bookings can be closed")
        
        try:
            booking.close_booking(return_date)
            
            # Mark vehicle as available
            vehicle = self._find_vehicle_by_id(booking.get_vehicle_id())
            if vehicle:
                vehicle.mark_available()
            
            return booking
        except Exception as e:
            raise ValueError(f"Error closing booking: {str(e)}")
    
    def cancel_booking(self, booking_id):
        """Cancel a booking"""
        booking = self._find_booking_by_id(booking_id)
        if not booking:
            raise ValueError("Booking not found")
        
        try:
            booking.cancel_booking()
            
            # Mark vehicle as available
            vehicle = self._find_vehicle_by_id(booking.get_vehicle_id())
            if vehicle:
                vehicle.mark_available()
            
            return booking
        except Exception as e:
            raise ValueError(f"Error cancelling booking: {str(e)}")
    
    def _find_booking_by_id(self, booking_id):
        """Find booking by ID"""
        for booking in self.__bookings:
            if booking.get_id() == booking_id:
                return booking
        return None
    
    def find_booking_by_id(self, booking_id):
        """Public method to find booking by ID"""
        return self._find_booking_by_id(booking_id)
    
    # Data persistence methods
    def save_data(self):
        """Save all data to JSON files"""
        try:
            # Save vehicles
            vehicles_data = [vehicle.to_dict() for vehicle in self.__vehicles]
            with open('vehicles.json', 'w') as f:
                json.dump(vehicles_data, f, indent=2)
            
            # Save customers
            customers_data = [customer.to_dict() for customer in self.__customers]
            with open('customers.json', 'w') as f:
                json.dump(customers_data, f, indent=2)
            
            # Save bookings
            bookings_data = [booking.to_dict() for booking in self.__bookings]
            with open('bookings.json', 'w') as f:
                json.dump(bookings_data, f, indent=2)
            
            # Save counters
            counters_data = {
                'vehicle_counter': self.__vehicle_counter,
                'customer_counter': self.__customer_counter,
                'booking_counter': self.__booking_counter
            }
            with open('counters.json', 'w') as f:
                json.dump(counters_data, f, indent=2)
            
            return True
        except Exception as e:
            print(f"Warning: Could not save data: {str(e)}")
            return False
    
    def load_data(self):
        """Load all data from JSON files"""
        try:
            # Load vehicles
            if os.path.exists('vehicles.json'):
                with open('vehicles.json', 'r') as f:
                    vehicles_data = json.load(f)
                self.__vehicles = [Vehicle.from_dict(data) for data in vehicles_data]
            
            # Load customers
            if os.path.exists('customers.json'):
                with open('customers.json', 'r') as f:
                    customers_data = json.load(f)
                self.__customers = [Customer.from_dict(data) for data in customers_data]
            
            # Load bookings
            if os.path.exists('bookings.json'):
                with open('bookings.json', 'r') as f:
                    bookings_data = json.load(f)
                self.__bookings = [Booking.from_dict(data) for data in bookings_data]
            
            # Load counters
            if os.path.exists('counters.json'):
                with open('counters.json', 'r') as f:
                    counters_data = json.load(f)
                self.__vehicle_counter = counters_data.get('vehicle_counter', 0)
                self.__customer_counter = counters_data.get('customer_counter', 0)
                self.__booking_counter = counters_data.get('booking_counter', 0)
            
            return True
        except Exception as e:
            print(f"Warning: Could not load data: {str(e)}")
            return False
    
    # Report methods
    def get_active_bookings(self):
        """Get all active bookings"""
        return [booking for booking in self.__bookings if booking.get_status() == "Active"]
    
    def get_booking_history(self, customer_id=None, vehicle_id=None):
        """Get booking history with optional filters"""
        bookings = self.__bookings.copy()
        
        if customer_id:
            bookings = [b for b in bookings if b.get_customer_id() == customer_id]
        if vehicle_id:
            bookings = [b for b in bookings if b.get_vehicle_id() == vehicle_id]
        
        return bookings
    
    def get_revenue_report(self, start_date=None, end_date=None):
        """Get revenue report for a date range"""
        bookings = self.__bookings.copy()
        
        if start_date and end_date:
            try:
                start = datetime.strptime(start_date, "%Y-%m-%d")
                end = datetime.strptime(end_date, "%Y-%m-%d")
                bookings = [b for b in bookings 
                           if start <= datetime.strptime(b.get_start_date(), "%Y-%m-%d") <= end]
            except ValueError:
                pass
        
        total_revenue = sum(booking.get_total_cost() for booking in bookings 
                          if booking.get_status() == "Closed")
        return {
            'total_bookings': len(bookings),
            'closed_bookings': len([b for b in bookings if b.get_status() == "Closed"]),
            'total_revenue': total_revenue
        }
