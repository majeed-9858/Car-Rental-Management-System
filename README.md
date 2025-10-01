# Car Rental Management System

A comprehensive console-based Car Rental Management System built in Python with proper encapsulation principles. This project demonstrates object-oriented programming concepts with private attributes and public methods.

## Features

- **Vehicle Management**: Add, edit, remove, and search vehicles
- **Customer Management**: Add, edit, remove, and search customers
- **Booking Management**: Create, close, and cancel bookings
- **Reports**: Revenue reports, booking history, and available vehicles
- **Data Persistence**: JSON-based data storage
- **Input Validation**: Comprehensive validation for all inputs
- **Encapsulation**: All data is hidden behind private attributes with public access methods

## Project Structure

```
Car Rental Management System/
├── vehicle.py          # Vehicle class with encapsulation
├── customer.py        # Customer class with encapsulation
├── booking.py         # Booking class with encapsulation
├── rental_system.py   # Main system management class
├── main.py           # Console application interface
├── README.md         # This file
├── tests.md          # Test cases documentation
├── vehicles.json     # Vehicle data storage
├── customers.json    # Customer data storage
├── bookings.json     # Booking data storage
└── counters.json     # ID counters storage
```

## Installation & Setup

1. **Prerequisites**:
   - Python 3.6 or higher
   - No external dependencies required

2. **Download the Project**:
   ```bash
   # Clone or download the project files
   # Ensure all Python files are in the same directory
   ```

3. **Run the Application**:
   ```bash
   python main.py
   ```

## Usage Guide

### Starting the Application

1. Run `python main.py` in your terminal
2. The system will automatically load any existing data
3. You'll see the main menu with 5 options

### Main Menu Options

#### 1. Manage Vehicles
- **Add Vehicle**: Create new vehicles with make, model, year, registration, and daily rate
- **Edit Vehicle**: Modify existing vehicle details
- **Remove Vehicle**: Delete vehicles (only if no active bookings)
- **List All Vehicles**: View all vehicles in the system
- **List Available Vehicles**: View only available vehicles
- **Search by Registration**: Find vehicles by registration number

#### 2. Manage Customers
- **Add Customer**: Register new customers with name, license, phone, and email
- **Edit Customer**: Update customer information
- **Remove Customer**: Delete customers (only if no active bookings)
- **List All Customers**: View all registered customers
- **Search by Name**: Find customers by name

#### 3. Manage Bookings
- **Create Booking**: Make new reservations for available vehicles
- **Close Booking**: Complete bookings with return date
- **Cancel Booking**: Cancel active bookings
- **List Active Bookings**: View current reservations
- **List All Bookings**: View booking history

#### 4. Reports
- **Revenue Report**: View financial summaries with date filters
- **Booking History**: Search bookings by customer or vehicle
- **Available Vehicles**: Report on current availability

#### 5. Save & Exit
- Automatically saves all data to JSON files
- Exits the application safely

## Data Validation

The system includes comprehensive input validation:

### Vehicle Validation
- **Make/Model**: Non-empty strings
- **Year**: Between 1900 and current year
- **Registration**: Unique, non-empty string
- **Daily Rate**: Positive number

### Customer Validation
- **Name**: Letters and spaces only
- **Driver's License**: At least 6 characters, alphanumeric
- **Phone**: At least 10 digits
- **Email**: Valid email format
- **Uniqueness**: No duplicate driver's licenses

### Booking Validation
- **Dates**: Valid YYYY-MM-DD format, not in the past
- **Availability**: Vehicle must be available
- **Existence**: Customer and vehicle must exist

## Example Workflow

### Adding a Vehicle
1. Select "Manage Vehicles" → "Add Vehicle"
2. Enter: Make: "Toyota", Model: "Corolla", Year: 2020
3. Enter: Registration: "ABC123", Daily Rate: 40.00
4. System validates and adds the vehicle

### Adding a Customer
1. Select "Manage Customers" → "Add Customer"
2. Enter: Name: "Ali Khan", License: "PK123456"
3. Enter: Phone: "03001234567", Email: "ali@example.com"
4. System validates and adds the customer

### Creating a Booking
1. Select "Manage Bookings" → "Create Booking"
2. Choose from available vehicles
3. Enter customer ID, start date, and end date
4. System calculates cost and marks vehicle as unavailable

### Closing a Booking
1. Select "Manage Bookings" → "Close Booking"
2. Enter booking ID and actual return date
3. System recalculates cost and marks vehicle as available

## Data Storage

The system uses JSON files for data persistence:

- **vehicles.json**: Stores all vehicle data
- **customers.json**: Stores all customer data
- **bookings.json**: Stores all booking data
- **counters.json**: Stores ID counters for unique ID generation

Data is automatically saved when you exit the application.

## Error Handling

The system includes robust error handling:

- **Input Validation**: All user inputs are validated
- **Business Logic**: Prevents invalid operations (e.g., removing vehicles with active bookings)
- **Data Integrity**: Ensures unique identifiers and valid relationships
- **File Operations**: Handles file read/write errors gracefully

## Encapsulation Implementation

This project demonstrates proper encapsulation:

### Private Attributes (using __ prefix)
- All data is stored in private attributes
- Direct access to data is prevented
- Data integrity is maintained through controlled access

### Public Methods
- **Getters**: Safe access to private data
- **Setters**: Validated modification of private data
- **Business Methods**: High-level operations that maintain data integrity

### Example from Vehicle Class:
```python
class Vehicle:
    def __init__(self, make, model, year, registration_number, daily_rate):
        self.__id = None  # Private attribute
        self.__make = make  # Private attribute
        # ... other private attributes
    
    def get_make(self):  # Public getter
        return self.__make
    
    def set_make(self, make):  # Public setter with validation
        if isinstance(make, str) and make.strip():
            self.__make = make.strip()
        else:
            raise ValueError("Make must be a non-empty string")
```

## Troubleshooting

### Common Issues

1. **"Vehicle not found"**: Check if the vehicle ID exists
2. **"Customer not found"**: Verify the customer ID is correct
3. **"Vehicle is not available"**: The vehicle may be booked
4. **"Invalid date format"**: Use YYYY-MM-DD format for dates
5. **"Cannot remove vehicle/customer with active bookings"**: Close or cancel bookings first

### Data Recovery

If data files are corrupted:
1. Delete the JSON files (vehicles.json, customers.json, bookings.json, counters.json)
2. Restart the application
3. The system will start with empty data

## Testing

The system includes comprehensive test cases documented in `tests.md`. Run through the test scenarios to verify functionality.

## Future Enhancements

Potential improvements for the system:
- GUI interface using tkinter or PyQt
- Database integration (SQLite, PostgreSQL)
- Advanced reporting with charts
- Email notifications
- Payment processing integration
- Multi-location support

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review the test cases in `tests.md`
3. Ensure all files are in the same directory
4. Verify Python version compatibility

---

**Note**: This project focuses on encapsulation principles and does not use inheritance, polymorphism, or external frameworks as per the requirements.
