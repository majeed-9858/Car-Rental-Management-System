# Test Cases for Car Rental Management System

This document contains comprehensive test cases to verify the functionality of the Car Rental Management System. Each test case includes the steps to perform and the expected results.

## Test Environment Setup

1. Ensure all Python files are in the same directory
2. Run `python main.py` to start the application
3. The system should load sample data from JSON files
4. Follow the test cases in order for best results

## Test Case 1: Vehicle Management

### Test Case 1.1: Add Vehicle
**Objective**: Verify that a new vehicle can be added to the system

**Steps**:
1. Start the application
2. Select "1. Manage Vehicles"
3. Select "1. Add Vehicle"
4. Enter the following data:
   - Make: "Tesla"
   - Model: "Model 3"
   - Year: 2023
   - Registration: "TES001"
   - Daily Rate: 100.00

**Expected Result**:
- Vehicle should be added successfully
- Vehicle ID should be assigned automatically
- Vehicle should be marked as available
- Vehicle details should be displayed

### Test Case 1.2: Edit Vehicle
**Objective**: Verify that vehicle details can be modified

**Steps**:
1. From Vehicle Management menu, select "2. Edit Vehicle"
2. Enter vehicle ID: 1 (Toyota Corolla)
3. Modify the daily rate to: 45.00
4. Keep other fields unchanged

**Expected Result**:
- Vehicle should be updated successfully
- Daily rate should change to $45.00
- Other details should remain unchanged

### Test Case 1.3: Search Vehicle by Registration
**Objective**: Verify vehicle search functionality

**Steps**:
1. From Vehicle Management menu, select "6. Search Vehicle by Registration"
2. Enter registration: "ABC123"

**Expected Result**:
- Toyota Corolla (ID: 1) should be found
- Vehicle details should be displayed

### Test Case 1.4: List Available Vehicles
**Objective**: Verify that only available vehicles are shown

**Steps**:
1. From Vehicle Management menu, select "5. List Available Vehicles"

**Expected Result**:
- Should show Toyota Corolla, Honda Civic, Nissan Altima, and BMW 3 Series
- Ford Focus should NOT be listed (it's unavailable due to active booking)

## Test Case 2: Customer Management

### Test Case 2.1: Add Customer
**Objective**: Verify that a new customer can be registered

**Steps**:
1. Select "2. Manage Customers"
2. Select "1. Add Customer"
3. Enter the following data:
   - Name: "John Smith"
   - Driver's License: "US123456"
   - Phone: "03001112222"
   - Email: "john.smith@example.com"

**Expected Result**:
- Customer should be added successfully
- Customer ID should be assigned automatically
- Customer details should be displayed

### Test Case 2.2: Edit Customer
**Objective**: Verify that customer information can be updated

**Steps**:
1. From Customer Management menu, select "2. Edit Customer"
2. Enter customer ID: 1 (Ali Khan)
3. Update phone number to: "03009998888"
4. Keep other fields unchanged

**Expected Result**:
- Customer should be updated successfully
- Phone number should change to 03009998888
- Other details should remain unchanged

### Test Case 2.3: Search Customer by Name
**Objective**: Verify customer search functionality

**Steps**:
1. From Customer Management menu, select "5. Search Customer by Name"
2. Enter name: "Ali"

**Expected Result**:
- Ali Khan should be found
- Customer details should be displayed

### Test Case 2.4: Validation Test - Duplicate Driver's License
**Objective**: Verify that duplicate driver's licenses are rejected

**Steps**:
1. From Customer Management menu, select "1. Add Customer"
2. Enter the following data:
   - Name: "Test User"
   - Driver's License: "PK123456" (already exists)
   - Phone: "03000000000"
   - Email: "test@example.com"

**Expected Result**:
- Error message: "Customer with this driver's license already exists"
- Customer should NOT be added

## Test Case 3: Booking Management

### Test Case 3.1: Create Booking
**Objective**: Verify that a new booking can be created

**Steps**:
1. Select "3. Manage Bookings"
2. Select "1. Create Booking"
3. Note the available vehicles displayed
4. Enter the following data:
   - Vehicle ID: 1 (Toyota Corolla)
   - Customer ID: 1 (Ali Khan)
   - Start Date: 2024-02-01
   - End Date: 2024-02-03

**Expected Result**:
- Booking should be created successfully
- Total cost should be calculated: $40 × 3 days = $120
- Vehicle should be marked as unavailable
- Booking status should be "Active"

### Test Case 3.2: Close Booking
**Objective**: Verify that a booking can be closed with return date

**Steps**:
1. From Booking Management menu, select "2. Close Booking"
2. Enter booking ID: 1 (the booking created in Test Case 3.1)
3. Enter return date: 2024-02-02 (early return)

**Expected Result**:
- Booking should be closed successfully
- Total cost should be recalculated: $40 × 2 days = $80
- Vehicle should be marked as available again
- Booking status should be "Closed"

### Test Case 3.3: Cancel Booking
**Objective**: Verify that a booking can be cancelled

**Steps**:
1. Create a new booking first (Vehicle ID: 2, Customer ID: 2, dates: 2024-02-05 to 2024-02-07)
2. From Booking Management menu, select "3. Cancel Booking"
3. Enter the booking ID of the newly created booking
4. Confirm cancellation

**Expected Result**:
- Booking should be cancelled successfully
- Total cost should be set to $0
- Vehicle should be marked as available
- Booking status should be "Cancelled"

### Test Case 3.4: List Active Bookings
**Objective**: Verify that active bookings are displayed correctly

**Steps**:
1. From Booking Management menu, select "4. List Active Bookings"

**Expected Result**:
- Should show bookings with status "Active"
- Should include the booking created in Test Case 3.1 (if not closed)
- Should NOT show closed or cancelled bookings

## Test Case 4: Data Validation

### Test Case 4.1: Invalid Date Format
**Objective**: Verify that invalid dates are rejected

**Steps**:
1. Try to create a booking with start date: "2024/01/01" (wrong format)
2. Try to create a booking with start date: "01-01-2024" (wrong format)

**Expected Result**:
- Error message: "Invalid date format. Please use YYYY-MM-DD."
- Booking should NOT be created

### Test Case 4.2: Past Date Validation
**Objective**: Verify that past dates are rejected

**Steps**:
1. Try to create a booking with start date: "2023-01-01" (past date)

**Expected Result**:
- Error message about invalid date
- Booking should NOT be created

### Test Case 4.3: Invalid Email Format
**Objective**: Verify that invalid emails are rejected

**Steps**:
1. Try to add a customer with email: "invalid-email" (no @ symbol)

**Expected Result**:
- Error message: "Invalid email format"
- Customer should NOT be added

### Test Case 4.4: Negative Daily Rate
**Objective**: Verify that negative rates are rejected

**Steps**:
1. Try to add a vehicle with daily rate: -10.00

**Expected Result**:
- Error message: "Daily rate must be a positive number"
- Vehicle should NOT be added

## Test Case 5: Business Logic

### Test Case 5.1: Remove Vehicle with Active Booking
**Objective**: Verify that vehicles with active bookings cannot be removed

**Steps**:
1. Ensure there's an active booking for a vehicle
2. Try to remove that vehicle

**Expected Result**:
- Error message: "Cannot remove vehicle with active bookings"
- Vehicle should NOT be removed

### Test Case 5.2: Remove Customer with Active Booking
**Objective**: Verify that customers with active bookings cannot be removed

**Steps**:
1. Ensure there's an active booking for a customer
2. Try to remove that customer

**Expected Result**:
- Error message: "Cannot remove customer with active bookings"
- Customer should NOT be removed

### Test Case 5.3: Book Unavailable Vehicle
**Objective**: Verify that unavailable vehicles cannot be booked

**Steps**:
1. Try to create a booking for a vehicle that's already booked

**Expected Result**:
- Error message: "Vehicle is not available"
- Booking should NOT be created

## Test Case 6: Data Persistence

### Test Case 6.1: Save and Load Data
**Objective**: Verify that data persists between sessions

**Steps**:
1. Add a new vehicle and customer
2. Create a booking
3. Exit the application (select "5. Save & Exit")
4. Restart the application
5. Check if the data is still there

**Expected Result**:
- All data should be preserved
- Vehicle, customer, and booking should still exist
- Counters should be maintained

### Test Case 6.2: JSON File Structure
**Objective**: Verify that JSON files are created correctly

**Steps**:
1. After running the application and adding data
2. Check that the following files exist:
   - vehicles.json
   - customers.json
   - bookings.json
   - counters.json

**Expected Result**:
- All JSON files should exist
- Files should contain valid JSON data
- Data should match what was entered in the application

## Test Case 7: Reports

### Test Case 7.1: Revenue Report
**Objective**: Verify that revenue reports work correctly

**Steps**:
1. Select "4. Reports"
2. Select "1. Revenue Report"
3. Enter date range or press Enter for all time

**Expected Result**:
- Should show total bookings, closed bookings, and total revenue
- Revenue should match the sum of closed booking costs

### Test Case 7.2: Booking History
**Objective**: Verify that booking history is displayed correctly

**Steps**:
1. From Reports menu, select "2. Booking History"
2. Enter a customer ID or press Enter for all

**Expected Result**:
- Should display all bookings for the specified customer
- Should show booking details including status and cost

### Test Case 7.3: Available Vehicles Report
**Objective**: Verify that available vehicles report works

**Steps**:
1. From Reports menu, select "3. Available Vehicles Report"

**Expected Result**:
- Should show count of available vehicles
- Should display details of all available vehicles
- Should NOT show unavailable vehicles

## Test Case 8: Edge Cases

### Test Case 8.1: Empty System
**Objective**: Verify behavior with no data

**Steps**:
1. Delete all JSON files
2. Start the application
3. Try to list vehicles, customers, and bookings

**Expected Result**:
- Should show "No vehicles found", "No customers found", etc.
- Application should not crash

### Test Case 8.2: Invalid IDs
**Objective**: Verify behavior with non-existent IDs

**Steps**:
1. Try to edit vehicle with ID: 999
2. Try to edit customer with ID: 999
3. Try to close booking with ID: 999

**Expected Result**:
- Should show "Vehicle not found", "Customer not found", "Booking not found"
- Application should not crash

### Test Case 8.3: Large Data Sets
**Objective**: Verify performance with multiple records

**Steps**:
1. Add 10 vehicles
2. Add 10 customers
3. Create 5 bookings
4. Test all functionality

**Expected Result**:
- All operations should work correctly
- Performance should be acceptable
- Data should be saved and loaded correctly

## Test Case 9: Encapsulation Verification

### Test Case 9.1: Private Attribute Access
**Objective**: Verify that private attributes cannot be accessed directly

**Steps**:
1. In a Python shell, try to access private attributes:
   ```python
   from vehicle import Vehicle
   v = Vehicle("Toyota", "Corolla", 2020, "ABC123", 40.0)
   print(v.__make)  # This should fail
   ```

**Expected Result**:
- Should raise AttributeError
- Private attributes should not be accessible

### Test Case 9.2: Public Method Access
**Objective**: Verify that public methods work correctly

**Steps**:
1. Test getter and setter methods:
   ```python
   from vehicle import Vehicle
   v = Vehicle("Toyota", "Corolla", 2020, "ABC123", 40.0)
   print(v.get_make())  # Should work
   v.set_make("Honda")  # Should work
   ```

**Expected Result**:
- Getter should return the value
- Setter should update the value
- Validation should work in setters

## Test Results Summary

After running all test cases, verify that:

1. ✅ All CRUD operations work correctly
2. ✅ Data validation prevents invalid inputs
3. ✅ Business logic is enforced
4. ✅ Data persists between sessions
5. ✅ Reports generate correctly
6. ✅ Error handling works properly
7. ✅ Encapsulation is maintained
8. ✅ Edge cases are handled gracefully

## Notes

- Run tests in the order specified for best results
- Some tests depend on data from previous tests
- If a test fails, check the error message and verify the input data
- The system should handle all error conditions gracefully
- All data should be properly encapsulated with private attributes
