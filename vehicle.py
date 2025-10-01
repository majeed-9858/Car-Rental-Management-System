"""
Vehicle class for Car Rental Management System
Implements encapsulation with private attributes and public methods
"""

from datetime import datetime


class Vehicle:
    """Vehicle class with private attributes and public methods for encapsulation"""
    
    def __init__(self, make, model, year, registration_number, daily_rate):
        """
        Initialize a new vehicle
        
        Args:
            make (str): Vehicle manufacturer
            model (str): Vehicle model
            year (int): Manufacturing year
            registration_number (str): Vehicle registration number
            daily_rate (float): Daily rental rate
        """
        self.__id = None  # Will be set by the system
        self.__make = make
        self.__model = model
        self.__year = year
        self.__registration_number = registration_number
        self.__daily_rate = daily_rate
        self.__is_available = True
    
    # Getters
    def get_id(self):
        """Get vehicle ID"""
        return self.__id
    
    def get_make(self):
        """Get vehicle make"""
        return self.__make
    
    def get_model(self):
        """Get vehicle model"""
        return self.__model
    
    def get_year(self):
        """Get vehicle year"""
        return self.__year
    
    def get_registration_number(self):
        """Get vehicle registration number"""
        return self.__registration_number
    
    def get_daily_rate(self):
        """Get daily rental rate"""
        return self.__daily_rate
    
    def get_is_available(self):
        """Get availability status"""
        return self.__is_available
    
    # Setters with validation
    def set_id(self, vehicle_id):
        """Set vehicle ID"""
        if isinstance(vehicle_id, int) and vehicle_id > 0:
            self.__id = vehicle_id
        else:
            raise ValueError("Vehicle ID must be a positive integer")
    
    def set_make(self, make):
        """Set vehicle make"""
        if isinstance(make, str) and make.strip():
            self.__make = make.strip()
        else:
            raise ValueError("Make must be a non-empty string")
    
    def set_model(self, model):
        """Set vehicle model"""
        if isinstance(model, str) and model.strip():
            self.__model = model.strip()
        else:
            raise ValueError("Model must be a non-empty string")
    
    def set_year(self, year):
        """Set vehicle year"""
        current_year = datetime.now().year
        if isinstance(year, int) and 1900 <= year <= current_year:
            self.__year = year
        else:
            raise ValueError(f"Year must be between 1900 and {current_year}")
    
    def set_registration_number(self, registration_number):
        """Set vehicle registration number"""
        if isinstance(registration_number, str) and registration_number.strip():
            self.__registration_number = registration_number.strip().upper()
        else:
            raise ValueError("Registration number must be a non-empty string")
    
    def set_daily_rate(self, daily_rate):
        """Set daily rental rate"""
        if isinstance(daily_rate, (int, float)) and daily_rate > 0:
            self.__daily_rate = float(daily_rate)
        else:
            raise ValueError("Daily rate must be a positive number")
    
    def set_is_available(self, is_available):
        """Set availability status"""
        if isinstance(is_available, bool):
            self.__is_available = is_available
        else:
            raise ValueError("Availability must be a boolean value")
    
    # Business methods
    def mark_available(self):
        """Mark vehicle as available"""
        self.__is_available = True
    
    def mark_unavailable(self):
        """Mark vehicle as unavailable"""
        self.__is_available = False
    
    def to_dict(self):
        """Convert vehicle to dictionary for serialization"""
        return {
            'id': self.__id,
            'make': self.__make,
            'model': self.__model,
            'year': self.__year,
            'registration_number': self.__registration_number,
            'daily_rate': self.__daily_rate,
            'is_available': self.__is_available
        }
    
    def display_details(self):
        """Display vehicle details in a formatted way"""
        status = "Available" if self.__is_available else "Unavailable"
        print(f"Vehicle ID: {self.__id}")
        print(f"Make: {self.__make}")
        print(f"Model: {self.__model}")
        print(f"Year: {self.__year}")
        print(f"Registration: {self.__registration_number}")
        print(f"Daily Rate: ${self.__daily_rate:.2f}")
        print(f"Status: {status}")
        print("-" * 40)
    
    @classmethod
    def from_dict(cls, data):
        """Create vehicle instance from dictionary"""
        vehicle = cls(
            make=data['make'],
            model=data['model'],
            year=data['year'],
            registration_number=data['registration_number'],
            daily_rate=data['daily_rate']
        )
        vehicle.__id = data['id']
        vehicle.__is_available = data['is_available']
        return vehicle
