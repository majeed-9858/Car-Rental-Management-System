"""
Booking class for Car Rental Management System
Implements encapsulation with private attributes and public methods
"""

from datetime import datetime, timedelta


class Booking:
    """Booking class with private attributes and public methods for encapsulation"""
    
    def __init__(self, vehicle_id, customer_id, start_date, end_date):
        """
        Initialize a new booking
        
        Args:
            vehicle_id (int): ID of the vehicle being booked
            customer_id (int): ID of the customer making the booking
            start_date (str): Start date in YYYY-MM-DD format
            end_date (str): End date in YYYY-MM-DD format
        """
        self.__id = None  # Will be set by the system
        self.__vehicle_id = vehicle_id
        self.__customer_id = customer_id
        self.__start_date = start_date
        self.__end_date = end_date
        self.__total_days = self._calculate_days(start_date, end_date)
        self.__total_cost = 0.0  # Will be calculated when daily rate is provided
        self.__status = "Active"  # Active, Closed, Cancelled
    
    # Getters
    def get_id(self):
        """Get booking ID"""
        return self.__id
    
    def get_vehicle_id(self):
        """Get vehicle ID"""
        return self.__vehicle_id
    
    def get_customer_id(self):
        """Get customer ID"""
        return self.__customer_id
    
    def get_start_date(self):
        """Get start date"""
        return self.__start_date
    
    def get_end_date(self):
        """Get end date"""
        return self.__end_date
    
    def get_total_days(self):
        """Get total days"""
        return self.__total_days
    
    def get_total_cost(self):
        """Get total cost"""
        return self.__total_cost
    
    def get_status(self):
        """Get booking status"""
        return self.__status
    
    # Setters with validation
    def set_id(self, booking_id):
        """Set booking ID"""
        if isinstance(booking_id, int) and booking_id > 0:
            self.__id = booking_id
        else:
            raise ValueError("Booking ID must be a positive integer")
    
    def set_vehicle_id(self, vehicle_id):
        """Set vehicle ID"""
        if isinstance(vehicle_id, int) and vehicle_id > 0:
            self.__vehicle_id = vehicle_id
        else:
            raise ValueError("Vehicle ID must be a positive integer")
    
    def set_customer_id(self, customer_id):
        """Set customer ID"""
        if isinstance(customer_id, int) and customer_id > 0:
            self.__customer_id = customer_id
        else:
            raise ValueError("Customer ID must be a positive integer")
    
    def set_start_date(self, start_date):
        """Set start date with validation"""
        if self._validate_date(start_date):
            self.__start_date = start_date
            self.__total_days = self._calculate_days(start_date, self.__end_date)
        else:
            raise ValueError("Invalid start date format. Use YYYY-MM-DD")
    
    def set_end_date(self, end_date):
        """Set end date with validation"""
        if self._validate_date(end_date):
            self.__end_date = end_date
            self.__total_days = self._calculate_days(self.__start_date, end_date)
        else:
            raise ValueError("Invalid end date format. Use YYYY-MM-DD")
    
    def set_status(self, status):
        """Set booking status"""
        valid_statuses = ["Active", "Closed", "Cancelled"]
        if status in valid_statuses:
            self.__status = status
        else:
            raise ValueError(f"Status must be one of: {', '.join(valid_statuses)}")
    
    # Private helper methods
    def _validate_date(self, date_string):
        """Validate date format and ensure it's not in the past"""
        try:
            date_obj = datetime.strptime(date_string, "%Y-%m-%d")
            return date_obj >= datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        except ValueError:
            return False
    
    def _validate_date_format(self, date_string):
        """Validate date format only (for closing bookings)"""
        try:
            datetime.strptime(date_string, "%Y-%m-%d")
            return True
        except ValueError:
            return False
    
    def _calculate_days(self, start_date, end_date):
        """Calculate number of days between start and end date"""
        try:
            start = datetime.strptime(start_date, "%Y-%m-%d")
            end = datetime.strptime(end_date, "%Y-%m-%d")
            if end >= start:
                return (end - start).days + 1  # Include both start and end days
            else:
                return 0
        except ValueError:
            return 0
    
    # Business methods
    def calculate_cost(self, daily_rate):
        """Calculate total cost based on daily rate"""
        if isinstance(daily_rate, (int, float)) and daily_rate > 0:
            self.__total_cost = self.__total_days * float(daily_rate)
        else:
            raise ValueError("Daily rate must be a positive number")
        return self.__total_cost
    
    def close_booking(self, return_date):
        """Close booking with actual return date and recalculate cost"""
        if self._validate_date_format(return_date):
            # Calculate actual days used
            actual_days = self._calculate_days(self.__start_date, return_date)
            if actual_days > 0:
                self.__total_days = actual_days
                self.__end_date = return_date
                self.__status = "Closed"
                return True
            else:
                raise ValueError("Return date must be on or after start date")
        else:
            raise ValueError("Invalid return date format. Use YYYY-MM-DD")
    
    def cancel_booking(self):
        """Cancel the booking"""
        if self.__status == "Active":
            self.__status = "Cancelled"
            self.__total_cost = 0.0
            return True
        else:
            raise ValueError("Only active bookings can be cancelled")
    
    def to_dict(self):
        """Convert booking to dictionary for serialization"""
        return {
            'id': self.__id,
            'vehicle_id': self.__vehicle_id,
            'customer_id': self.__customer_id,
            'start_date': self.__start_date,
            'end_date': self.__end_date,
            'total_days': self.__total_days,
            'total_cost': self.__total_cost,
            'status': self.__status
        }
    
    def display_details(self):
        """Display booking details in a formatted way"""
        print(f"Booking ID: {self.__id}")
        print(f"Vehicle ID: {self.__vehicle_id}")
        print(f"Customer ID: {self.__customer_id}")
        print(f"Start Date: {self.__start_date}")
        print(f"End Date: {self.__end_date}")
        print(f"Total Days: {self.__total_days}")
        print(f"Total Cost: ${self.__total_cost:.2f}")
        print(f"Status: {self.__status}")
        print("-" * 40)
    
    @classmethod
    def from_dict(cls, data):
        """Create booking instance from dictionary"""
        booking = cls(
            vehicle_id=data['vehicle_id'],
            customer_id=data['customer_id'],
            start_date=data['start_date'],
            end_date=data['end_date']
        )
        booking.__id = data['id']
        booking.__total_days = data['total_days']
        booking.__total_cost = data['total_cost']
        booking.__status = data['status']
        return booking
