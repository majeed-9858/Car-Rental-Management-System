"""
Customer class for Car Rental Management System
Implements encapsulation with private attributes and public methods
"""

import re


class Customer:
    """Customer class with private attributes and public methods for encapsulation"""
    
    def __init__(self, name, driver_license, phone, email):
        """
        Initialize a new customer
        
        Args:
            name (str): Customer full name
            driver_license (str): Driver's license number
            phone (str): Phone number
            email (str): Email address
        """
        self.__id = None  # Will be set by the system
        self.__name = name
        self.__driver_license = driver_license
        self.__phone = phone
        self.__email = email
    
    # Getters
    def get_id(self):
        """Get customer ID"""
        return self.__id
    
    def get_name(self):
        """Get customer name"""
        return self.__name
    
    def get_driver_license(self):
        """Get driver's license number"""
        return self.__driver_license
    
    def get_phone(self):
        """Get phone number"""
        return self.__phone
    
    def get_email(self):
        """Get email address"""
        return self.__email
    
    # Setters with validation
    def set_id(self, customer_id):
        """Set customer ID"""
        if isinstance(customer_id, int) and customer_id > 0:
            self.__id = customer_id
        else:
            raise ValueError("Customer ID must be a positive integer")
    
    def set_name(self, name):
        """Set customer name with validation"""
        if isinstance(name, str) and name.strip():
            # Check if name contains only letters and spaces
            if re.match(r"^[a-zA-Z\s]+$", name.strip()):
                self.__name = name.strip().title()
            else:
                raise ValueError("Name must contain only letters and spaces")
        else:
            raise ValueError("Name must be a non-empty string")
    
    def set_driver_license(self, driver_license):
        """Set driver's license with validation"""
        if isinstance(driver_license, str) and driver_license.strip():
            # Basic validation for driver's license format
            license_clean = driver_license.strip().upper()
            if len(license_clean) >= 6 and re.match(r"^[A-Z0-9]+$", license_clean):
                self.__driver_license = license_clean
            else:
                raise ValueError("Driver's license must be at least 6 characters and contain only letters and numbers")
        else:
            raise ValueError("Driver's license must be a non-empty string")
    
    def set_phone(self, phone):
        """Set phone number with validation"""
        if isinstance(phone, str) and phone.strip():
            # Remove all non-digit characters for validation
            phone_digits = re.sub(r'\D', '', phone.strip())
            if len(phone_digits) >= 10:
                self.__phone = phone.strip()
            else:
                raise ValueError("Phone number must contain at least 10 digits")
        else:
            raise ValueError("Phone number must be a non-empty string")
    
    def set_email(self, email):
        """Set email address with validation"""
        if isinstance(email, str) and email.strip():
            email_clean = email.strip().lower()
            # Basic email validation
            email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
            if re.match(email_pattern, email_clean):
                self.__email = email_clean
            else:
                raise ValueError("Invalid email format")
        else:
            raise ValueError("Email must be a non-empty string")
    
    def to_dict(self):
        """Convert customer to dictionary for serialization"""
        return {
            'id': self.__id,
            'name': self.__name,
            'driver_license': self.__driver_license,
            'phone': self.__phone,
            'email': self.__email
        }
    
    def display_details(self):
        """Display customer details in a formatted way"""
        print(f"Customer ID: {self.__id}")
        print(f"Name: {self.__name}")
        print(f"Driver's License: {self.__driver_license}")
        print(f"Phone: {self.__phone}")
        print(f"Email: {self.__email}")
        print("-" * 40)
    
    @classmethod
    def from_dict(cls, data):
        """Create customer instance from dictionary"""
        customer = cls(
            name=data['name'],
            driver_license=data['driver_license'],
            phone=data['phone'],
            email=data['email']
        )
        customer.__id = data['id']
        return customer
