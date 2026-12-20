# -*- coding: utf-8 -*-
"""
Created on Thu May  1 12:28:40 2025

Assessment 3 Case Study: Transportation Logistics System

@author: 
    
    - Laura Montano -A00***** 
    
"""


import re                              # re module provides support for working with regular expressions
from tabulate import tabulate          # Using the tabulate library to display vehicles in a table
from datetime import datetime, date    # Using the datatime library to work with timestamp

class BoxAroundText:
    def __init__(self, padding=5, border_char="*"):
        ## Initialise padding and border character
        self.__padding = padding
        self.__border_char = border_char

    def print_in_box(self, text):
        ## Print the given text inside a box
        length = len(text)
        border = self.__border_char * (length + self.__padding)
        print(border)
        print(f"{self.__border_char} {text} {self.__border_char}")
        print(border)

class VehicleIDValidator:
    def __init__(self):
        ## Define the RegEx validation pattern
        self.pattern = re.compile(r"^V\d{3}$")

    def validate(self, vehicle_id):
        ## Validate the vehicle ID
        if self.pattern.match(vehicle_id):
            return True
        else:
            return False

# Vehicle Class containing attributes and methods. Parses 3 arguments
class Vehicle:
    def __init__(self, vehicle_id, vehicle_type, vehicle_capacity):
        # Class Attributes
        self.vehicle_id = vehicle_id
        self.vehicle_type = vehicle_type
        self.vehicle_capacity = vehicle_capacity

    # Encapsulation: Get Vehicle ID
    def GetVehicleId(self):
        return self.vehicle_id
    
    # Encapsulation: Set Vehicle ID
    def SetVehicleId(self, vehicle_id):
        self.vehicle_id = vehicle_id

    # Encapsulation: Get Vehicle Type
    def GetVehicleType(self):
        return self.vehicle_type

    # Encapsulation: Set Vehicle Type
    def SetVehicleType(self, vehicle_type):
        self.vehicle_type = vehicle_type

    # Encapsulation: Get Vehicle Capacity
    def GetVehicleCapacity(self):
        return self.vehicle_capacity

    # Encapsulation: Set Vehicle Capacity
    def SetVehicleCapacity(self, vehicle_capacity):
            self.vehicle_capacity = vehicle_capacity

    # Polymorphism method
    def GetDescription(self):
        pass
        ##print(f"{self.vehicle_id} - {self.vehicle_type} - {self.vehicle_capacity}")
    
    def can_handle_weight(self, weight):
        return self.capacity >= weight
    
    def __str__(self):
        return f"{self.vehicle_id}: (Vehicle Type: {self.vehicle_type}) (Capacity: {self.vehicle_capacity} kg)"


# Subclasses of Vehicle - Truck
class Truck(Vehicle):
    def __init__(self, vehicle_id, vehicle_type, vehicle_capacity):
        super().__init__(vehicle_id, vehicle_type, vehicle_capacity)
        self.vehicle_id = vehicle_id
        self.vehicle_type = vehicle_type  
        self.vehicle_capacity = vehicle_capacity
        
# Subclasses of Vehicle - Van
class Van(Vehicle):
    def __init__(self, vehicle_id, vehicle_type, vehicle_capacity):
        super().__init__(vehicle_id, vehicle_type, vehicle_capacity)
        self.vehicle_id = vehicle_id
        self.vehicle_type = vehicle_type  
        self.vehicle_capacity = vehicle_capacity
        
# Subclasses of Vehicle - Car
class Car(Vehicle):
    def __init__(self, vehicle_id, vehicle_type, vehicle_capacity):
        super().__init__(vehicle_id, vehicle_type, vehicle_capacity)
        self.vehicle_id = vehicle_id
        self.vehicle_type = vehicle_type  
        self.vehicle_capacity = vehicle_capacity
        
# Fleet Class to Manage Vehicles
class Fleet:
    def __init__(self):
        self.vehicles = {}  # self.vehicles stores vehicles using their IDs, therefore it is a dictionary

    def AddVehicle(self, vehicle):
        if vehicle.GetVehicleId() in self.vehicles:
            print(f"\nThe Vehicle ID '{vehicle.GetVehicleId()}' entered already exists.")
        else:
            self.vehicles[vehicle.GetVehicleId()] = vehicle
            print(f"\nVehicle '{vehicle.GetVehicleId()}' added successfully.")

    def UpdateVehicle(self, vehicle_id):
        if vehicle_id in self.vehicles:
            vehicle = self.vehicles[vehicle_id]
            
            selector = VehicleSelector()
            selector.display_options()
            updated_type = selector.get_selection()
            while True:
                try:
                    new_capacity = int(input("Enter new Vehicle Capacity (positive integer): "))
                    if new_capacity > 0:
                        break
                    else:
                        print("Capacity must be a positive integer.")
                except ValueError:
                    print("Please enter a valid integer.")
            vehicle.SetVehicleType(updated_type)
            vehicle.SetVehicleCapacity(new_capacity)
            print(f"Vehicle '{vehicle_id}' updated successfully.")
        else:
            print(f"Vehicle ID '{vehicle_id}' not found.")

    def RemoveVehicle(self, vehicle_id):
        if vehicle_id in self.vehicles:
            confirmation = input(f"Are you sure you want to remove vehicle '{vehicle_id}'? (Y/N): ").lower()
            if confirmation == 'y':
                del self.vehicles[vehicle_id]
                print(f"\nVehicle '{vehicle_id}' removed successfully.")
            else:
                print("\nOperation cancelled.")
        else:
            print(f"\nVehicle ID '{vehicle_id}' not found.")

    def ViewVehicles(self):
        if self.vehicles:
            table = [[vid, details.vehicle_type, details.vehicle_capacity] for vid, details in self.vehicles.items()]
            print(tabulate(table, headers=["Vehicle ID", "Vehicle Type", "Vehicle Capacity"], tablefmt="grid"))
        else:
            print("No vehicles in the fleet.")

class VehicleSelector:
    def __init__(self):
        ## Initialised with predefined vehicle options.
        self.options = ["Truck", "Van", "Car"]

    def display_options(self):
        ## Display the three vehicle options.
        print("Please select a Vehicle Type:")
        for i, option in enumerate(self.options, 1):
            print(f"{i}. {option}")

    def get_selection(self):
        ## Prompt the user to select a vehicle.
        while True:
            try:
                choice = int(input("Enter the number of your choice: "))
                if 1 <= choice <= 3:
                    return self.options[choice - 1]
                else:
                    print("Invalid choice. Please select a number between 1 and 3.")
            except ValueError:
                print("Input entered is not a valid integer.")
                break
            except TypeError:
                print("Input entered is not a valid integer.")
                break

class Validator:          ## Handles validation logic for customer attributes
    def __init__(self):
        self.customer_id_pattern = r'^[A-Z0-9]{3,10}$'
        self.name_pattern = r'^[A-Za-z\s]+$'
        self.dob_pattern = r'^\d{2}/\d{2}/\d{4}$'
        self.address_pattern = r"^\d{1,5}(?:\s[A-Za-z0-9#-]+)?\s[A-Za-z0-9\s.,'-]+,\s?[A-Za-z\s]+\s?[A-Z]{2}\s?\d{4}$"
        self.phone_pattern = r'^04\d{8}$'
        self.email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    def validate(self, pattern, value):
        ## Validates input against a regex pattern
        return re.match(pattern, value)

    def validate_age(self, dob_str):
        ## Checks if the customer is 18+
        try:
            dob = datetime.strptime(dob_str, "%d/%m/%Y").date()
            today = date.today()
            age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
            return age >= 18
        except ValueError:
            return False

class Customer:
    def __init__(self, customer_id, name, dob, address, contact, email):
        self.__customer_id = customer_id
        self.__name = name
        self.__dob = dob
        self.__address = address
        self.__contact = contact
        self.__email = email
        self.__shipments = []

    # Getter instance methods 
    def get_id(self):
        return self.__customer_id

    def get_name(self):
        return self.__name

    def get_dob(self):
        return self.__dob

    def get_address(self):
        return self.__address

    def get_contact(self):
        return self.__contact
    
    def get_email(self):
        return self.__email
    
    def get_shipments(self):
        return self.__shipments
    
    def add_shipment(self, shipment):
        self.__shipments.append(shipment)
        
    def set_details(self, name, dob, address, contact, email):
        self.__name = name
        self.__dob = dob
        self.__address = address
        self.__contact = contact
        self.__email = email
    
    def __str__(self):
        return f"{self.customer_id} - {self.name}"
    
class CustomerManager:
    ## Encapsulates customer management
    def __init__(self):
        self.customers = {}
        self.validator = Validator()  # Instantiate a Validator object

    def get_customer_by_id(self, customer_id):
        ## Fetch customer by ID
        return self.customers.get(customer_id, None)
    
    def get_valid_input(self, prompt, pattern, validate_age=False, check_duplicate=False):
        ## Handles input validation with retry attempts
        for attempt in range(3):
            value = input(prompt).strip().upper() if "ID" in prompt else input(prompt).strip()
            if self.validator.validate(pattern, value) and (not validate_age or self.validator.validate_age(value)):
                if check_duplicate and self.get_customer_by_id(value):
                    print("Customer ID already exists. Try again.")
                    continue
                return value
            print(f"Invalid input. Attempts left: {2 - attempt}")
        print("Too many invalid attempts. Returning to menu.")
        raise Exception("Max attempts exceeded")

    def AddCustomer(self, customer=None):   ## Adds a new customer manually or through interactive creation
        if customer:
            # Direct customer addition
            self.customers[customer.get_id()] = customer
            print(f"Customer {customer.get_id()} added successfully!")
            return
        
        print("\n=== Add New Customer ===\n")

        try:
            customer_id = self.get_valid_input("Enter Customer ID (format: ABC123): ", self.validator.customer_id_pattern, check_duplicate=True)
            name = self.get_valid_input("Enter full name: ", self.validator.name_pattern).upper()
            dob = self.get_valid_input("Enter DOB (format: 01/01/2000): ", self.validator.dob_pattern, validate_age=True)
            address = self.get_valid_input("Enter address (e.g., Unit 5 789 Elm Ave, Brisbane QLD 4000): ", self.validator.address_pattern)
            contact = self.get_valid_input("Enter phone (format: 04XXXXXXXX): ", self.validator.phone_pattern)
            email = self.get_valid_input("Enter email (format: example@mail.com): ", self.validator.email_pattern)

            new_customer = Customer(customer_id, name, dob, address, contact, email)
            self.customers[customer_id] = new_customer
            print("\nCustomer added successfully!")

        except Exception as e:
            print(f"Error: {e}")

    def UpdateCustomer(self):  ## Handles updating customer information
        print("\n=== Update Customer ===\n")
        customer_id = input("Enter Customer ID to update: ").strip().upper()
        customer = self.get_customer_by_id(customer_id)

        if not customer:
            print("\nCustomer not found.")
            return
        try:
            name = self.get_valid_input("Enter new full name (format: Jenny Smith): ", self.validator.name_pattern).upper()
            dob = self.get_valid_input("Enter new DOB (format: 01/01/2000): ", self.validator.dob_pattern, validate_age=True)
            address = self.get_valid_input("Enter new address (e.g., 123 Auckland St, Brisbane QLD 2000): ", self.validator.address_pattern)
            contact = self.get_valid_input("Enter new phone (format: 0412345678): ", self.validator.phone_pattern)
            email = self.get_valid_input("Enter new email (format: example@mail.com): ", self.validator.email_pattern)

            customer.set_details(name, dob, address, contact, email)
            print("\nCustomer updated successfully!\n")

        except Exception as e:
            print(f"Error: {e}")

    def RemoveCustomer(self):
        ## Removes a customer
        print("\n=== Remove Customer ===\n")
        try:
            customer_id = input("Enter Customer ID to remove: ").strip().upper()
            if customer_id in self.customers:
                confirm = input("Are you sure? (y/n): ").strip().lower()
                if confirm == "y":
                    del self.customers[customer_id]
                    print("\nCustomer removed\n")
                else:
                    print("\nCancelled.\n")
            else:
                print("\nCustomer not found\n")
        except Exception as e:
            print(f"Error: {e}")

    def ViewCustomers(self):
        ## Displays all customers
        print("\n=== All Customers ===\n")
        try:
            if not self.customers:
                raise LookupError("\nNo customers found\n")
            
            data = [[customer.get_id(), customer.get_name(), customer.get_address(), customer.get_contact(), customer.get_email()] for customer in self.customers.values()]
            headers = ["ID", "Name", "Address", "Contact", "Email"]
            
            print(tabulate(data, headers=headers, tablefmt="grid")) ## Displays all customers in a table

        except Exception as e:
            print(f"Error: {e}")
            
    def view_customer_shipments(self):
        ## Displays shipments for a specific customer
        print("\n=== Customer Shipments ===\n")
        try:
            customer_id = input("Enter Customer ID to view shipments: ")
            customer = next((c for c in self.customers if c.customer_id == customer_id), None)
     
            if customer:
                shipments = customer.get_shipments()
                if not shipments:
                    print("\nNo shipments for this customer.")
                else:
                    data = [[s.shipment_id, s.origin_location, s.destination_location, s.weight,
                         s.vehicle.vehicle_id, s.status, s.delivery_date or "N/A"] for s in shipments]
                    headers = ["Shipment ID", "Origin", "Destination", "Weight", "Vehicle", "Status", "Delivery Date"]
                    print(tabulate(data, headers=headers, tablefmt="pretty"))
            else:
                print("\nCustomer not found.\n")
                return

        except ValueError as e:
            print(f"Error: {e}")

class CustomerShipmentViewer: ## Handles viewing customer shipments 
    def __init__(self, customer_manager): 
        self.__customer_manager = customer_manager            

class Entity:
    ## Base class for common entity attributes.
    def __init__(self, entity_id):
        self.__entity_id = entity_id  # Encapsulated attribute

    def get_id(self):
        return self.__entity_id

    def __str__(self):
        return f"ID: {self.__entity_id}"

class Vehicle(Entity):
    ## Vehicle class inheriting from Entity.
    def __init__(self, vehicle_id, capacity):
        super().__init__(vehicle_id)
        self.__capacity = capacity  # Encapsulated attribute

    def can_handle_weight(self, weight):
        return self.__capacity >= weight

    def get_capacity(self):
        return self.__capacity

class Shipment(Entity):
    ## Shipment class inheriting from Entity.
    def __init__(self, shipment_id, origin, destination, weight, vehicle, customer):
        super().__init__(shipment_id)
        self.__origin = origin
        self.__destination = destination
        self.__weight = weight
        self.__vehicle = vehicle
        self.__customer = customer
        self.__status = "In transit"
        self.__delivery_date = None

    def mark_delivered(self, delivery_date):
        self.__status = "Delivered"
        self.__delivery_date = delivery_date

    def __str__(self):
        return (
            f"--- Shipment Details ---\n"
            f"Shipment ID: {self.get_id()}\n"
            f"Origin: {self.__origin}\n"
            f"Destination: {self.__destination}\n"
            f"Weight: {self.__weight} kg\n"
            f"Vehicle: {self.__vehicle.get_id()}\n"
            f"Customer ID: {self.__customer.get_id()}\n"
            f"Status: {self.__status}\n"
            f"Delivery Date: {self.__delivery_date or 'N/A'}\n"
        )

class CustomerRegistry:
    ## Class managing customer records.
    def __init__(self):
        self.__customers = {}

    def get_customer(self, customer_id):
        return self.__customers.get(customer_id.upper())

    def display_customers(self):
        print(tabulate([[c.get_id(), c.get_name()] for c in self.__customers.values()], headers=["Customer ID", "Name"], tablefmt="pretty"))

class ShipmentManagement:
    ## Class managing shipment operations
    def __init__(self):
        self.__shipments = {}
        self.__delivered_shipments = {}
        self.__fleet = Fleet()
        self.__customers = CustomerRegistry()
        self.__sh_pattern = re.compile(r'^SHIP\d{3}$')

    def validate_shipment_id(self, shipment_id):
        ## Ensures shipment ID follows the correct format and is unique.
        if not self.__sh_pattern.match(shipment_id):
            print("\nShipment ID must follow format: SHIP followed by 3 digits (e.g., SHIP001).")
            return False
        if any(s.get_id() == shipment_id for s in self.__shipments):
            print("Shipment ID already exists.")
            return False
        return True

    def create_shipment(self):
        ## Handles new shipment creation.
        print("\n=== Create New Shipment ===\n")

        while True:
            shipment_id = input("Enter Shipment ID (Format: SHIP001): ").strip().upper()
            if self.validate_shipment_id(shipment_id):
                break

        origin = input("Enter Origin: ").strip()
        destination = input("Enter Destination: ").strip()

        while True:
            weight_input = input("Enter weight (kg): ").strip()
            if weight_input.replace('.', '', 1).isdigit():
                weight = float(weight_input)
                if weight > 0:
                    break
            print("Invalid input. Please enter a valid number.")

        print("\nAvailable Customers:")
        self.__customers.display_customers()

        customer = None
        while not customer:
            customer_id = input("Enter Customer ID: ").strip().upper()
            customer = self.__customers.get_customer(customer_id)
            if not customer:
                print("Invalid Customer ID. Try again.")

        print("\nAvailable Vehicles:")
        self.__fleet.display_fleet()

        vehicle = None
        while not vehicle:
            vehicle_id = input("Enter Vehicle ID: ").strip().upper()
            vehicle = self.__fleet.get_vehicle(vehicle_id)
            if not vehicle or not vehicle.can_handle_weight(weight):
                print("Invalid or insufficient vehicle capacity. Try again.")
                vehicle = None

        new_shipment = Shipment(shipment_id, origin, destination, weight, vehicle, customer)
        self.__shipments.append(new_shipment)
        print("Shipment created successfully!")
        print(new_shipment)

    def track_shipment(self, shipment_id = None):
        ## Displays shipment details based on user input.
        if shipment_id is None:
            print("\n=== Track Shipment ===\n")
            shipment_id = input("Enter the shipment ID to track: ").strip().upper()
        
        shipment = self.__shipments.get(shipment_id, None)
        
        if shipment:
            print(shipment)  # Returns the shipment object for further use if needed
        else:
            print(f"Error: Shipment ID {shipment_id} not found.")
            return None

    def view_shipments(self):
        ## Displays all shipments in a tabulated format.
        print("\n=== View All Shipments ===\n")
        if not self.__shipments:
            print("\nNo shipments found.")
        else:
            shipment_data = [
                [s.get_id(), s._Shipment__origin, s._Shipment__destination, s._Shipment__weight, s._Shipment__vehicle.get_id(),
                 s._Shipment__customer.get_id(), s._Shipment__status, s._Shipment__delivery_date or "N/A"]
                for s in self.__shipments
            ]
            print(tabulate(shipment_data, headers=["Shipment ID", "Origin", "Destination", "Weight (kg)", "Vehicle ID", "Customer ID", "Status", "Delivery Date"], tablefmt="pretty"))

    def manage_shipments(self):
        ## Handles user interactions for shipment management.
        while True:
            shipment_menu = ShipmentManagementMenu()
            shipment_menu.display_menu()

            shipment_choice = input("Select an option: ").strip()
            if shipment_choice == '1':
                self.create_shipment()
            elif shipment_choice == '2':
                self.track_shipment()
            elif shipment_choice == '3':
                self.view_shipments()
            elif shipment_choice == '4':
                break
            else:
                print("Invalid option.")
                
    def add_shipment(self, shipment_id, shipment_details):
        ## Adds a shipment to the system
        self.__shipments[shipment_id] = shipment_details

    def mark_delivered(self, shipment_id):
        ## Marks shipment as delivered
        if shipment_id in self.__shipments and shipment_id not in self.__delivered_shipments:
            delivered_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.__delivered_shipments[shipment_id] = DeliveryRecord(shipment_id, delivered_time)
            return f"Shipment {shipment_id} marked as delivered at {delivered_time}"
        elif shipment_id in self.__delivered_shipments:
            return "This shipment has already been marked as delivered."
        else:
            return "Error: Shipment ID not found."

    def view_delivery_status(self, shipment_id):
        ## Displays delivery status of a shipment 
        if shipment_id in self.__delivered_shipments:
            record = self.__delivered_shipments[shipment_id]
            return f"Shipment ID: {record.get_shipment_id()}\nStatus: Delivered\nDelivered at: {record.get_delivery_time()}"
        return "No delivery record found for this Shipment ID."
    
 
## Class representing a delivery record         
class DeliveryRecord:
    def __init__(self, shipment_id, delivered_time):
        self.__shipment_id = shipment_id
        self.__delivered_time = delivered_time

    def get_shipment_id(self):
        return self.__shipment_id

    def get_delivery_time(self):
        return self.__delivered_time

class DeliveryManager(ShipmentManagement):
    ## Class managing the delivery operations
    def __init__(self):
        super().__init__()

        while True:
            delivery_menu = DeliveryManagementMenu()
            delivery_menu.display_menu()
            
            delivery_choice = input("Select an option: ").strip()

            if delivery_choice == '1':
                shipment_id = input("Enter the Shipment ID to mark as delivered: ").strip().upper()
                result = self.mark_delivered(shipment_id)
                print(result)

            elif delivery_choice == '2':
                shipment_id = input("Enter the Shipment ID to view delivery status: ").strip().upper()
                result = self.view_delivery_status(shipment_id)
                print(result)

            elif delivery_choice == '3':
                print("Exiting Delivery Management.")
                break
            else:
                print("Invalid option.")

## Superclass Menu
class Menu:
    def display_menu(self):
        pass
    
## Main Menu subclass displayed to user - Inherits from superclass Menu
class MainMenu(Menu):
    def display_menu(self):
        printer.print_in_box("MAIN MENU")
        print("Please select one of the following options:\n")  
        print("1. Fleet Management")
        print("2. Customer Management")
        print("3. Shipment Management")
        print("4. Delivery Management")
        print("0. Quit\n")

## Fleet Management Menu subclass displayed to user - Inherits from superclass Menu
class FleetManagementMenu(Menu):
    def display_menu(self):
        printer.print_in_box("FLEET MANAGEMENT MENU")
        print("1. Add a vehicle")
        print("2. Update vehicle information")
        print("3. Remove a vehicle")
        print("4. View all vehicles")
        print("5. Quit Fleet Management\n")

## Customer Management Menu subclass displayed to user - Inherits from superclass Menu
class CustomerManagementMenu:
    
    def __init__(self, customer_manager):  ## Initialize with a reference to the CustomerManager instance
        self.__customer_manager = customer_manager
    
    def display_menu(self):
        while True:
            printer.print_in_box("CUSTOMER MANAGEMENT MENU")
            print("1. Add a customer")
            print("2. Update customer information")
            print("3. Remove a customer")
            print("4. View all customers")
            print("5. View a customer's shipments")
            print("6. Quit Customer Management\n")
            
            choice = input("Select an option: ").strip()
            try:
                if choice == '1':
                    self.__customer_manager.AddCustomer()
                elif choice == '2':
                    self.__customer_manager.UpdateCustomer()
                elif choice == '3':
                    self.__customer_manager.RemoveCustomer()
                elif choice == '4':
                    self.__customer_manager.ViewCustomers()
                elif choice == '5':
                    self.__customer_manager.view_customer_shipments()
                elif choice == '6':
                    print("Returning to Main Menu.")
                    break
                else:
                    print("Invalid option. Please select a number between 1 and 6.")

            except Exception as e:
                print(f"Error: {e}")
                
## Shipment Management Menu subclass displayed to user - Inherits from superclass Menu
class ShipmentManagementMenu(Menu):
    def display_menu(self):
        printer.print_in_box("SHIPMENT MANAGEMENT MENU")
        print("1. Create a new shipment")
        print("2. Track a shipment")
        print("3. View all shipments")
        print("4. Quit shipment management\n")

class DeliveryManagementMenu(Menu):
    def display_menu(self):
        printer.print_in_box("DELIVERY MANAGEMENT")
        print("1. Record delivery for a shipment")
        print("2. View delivery status for a shipment")
        print("3. Quit delivery management\n")

printer = BoxAroundText()

# Main program
def main():
    fleet = Fleet()
    while True:
        main_menu = MainMenu()
        main_menu.display_menu()

        main_choice = input("Select an option: ")
        
        ## Main Menu option 1 - Fleet Management
        if main_choice == '1':  
            while True:
                ## Initialisation of Fleet Menu
                fleet_menu = FleetManagementMenu()
                fleet_menu.display_menu()
                
                fleet_choice = input("Select an option: ")
                if fleet_choice == '1':
                    while True:
                        try:
                            validator = VehicleIDValidator()    ## Validate the Vehicle ID against RegEx expression format: V000
                            vehicle_id = input("Enter a vehicle ID (format: V001): ").upper()
                            if validator.validate(vehicle_id) == False:
                                print("\nERROR: Vehicle ID format is incorrect.\n")
                                break
                            else:
                                break
                        except ValueError:
                            print("Invalid input entered.")
                            break
                        except TypeError:
                            print("Invalid input entered.")
                            break
                        
                    ## Selecting the Vehicle Type
                    selector = VehicleSelector()
                    selector.display_options()
                    vehicle_type = selector.get_selection()

                    while True:
                        try:
                            vehicle_capacity = int(input("\nEnter Vehicle Capacity in kilograms: "))
                            if vehicle_capacity > 0:
                                break
                            else:
                                print("Capacity must be a positive integer.")
                                break
                        except ValueError:
                            print("Input entered is not a valid integer.")
                            break
                        except TypeError:
                            print("Input entered is not a valid integer.")
                            break
                    
                    if vehicle_type == "Truck":
                        vehicle = Truck(vehicle_id, vehicle_type, vehicle_capacity)
                    elif vehicle_type == "Van":
                        vehicle = Van(vehicle_id, vehicle_type, vehicle_capacity)
                    else:
                        vehicle = Car(vehicle_id, vehicle_type, vehicle_capacity)

                    fleet.AddVehicle(vehicle)
                   
                elif fleet_choice == '2':
                    vehicle_id = input("Enter Vehicle ID to update: ").upper()
                    fleet.UpdateVehicle(vehicle_id)
                elif fleet_choice == '3':
                    vehicle_id = input("Enter Vehicle ID to remove: ").upper()
                    fleet.RemoveVehicle(vehicle_id)
                elif fleet_choice == '4':
                    fleet.ViewVehicles()
                elif fleet_choice == '5':
                    print("Returning to Main Menu...")
                    break
                else:
                    print("Invalid option.")
                    
        ## Main Menu option 2 - Customer Management
        elif main_choice == '2':  
            customer_manager = CustomerManager()  # Assuming CustomerManager exists
            customer_menu = CustomerManagementMenu(customer_manager)
            customer_menu.display_menu()
        
        ## Main Menu option 3 - Shipment Management
        elif main_choice == '3':  
            manager = ShipmentManagement()
            manager.manage_shipments()
        
        ## Main Menu option 4 - Delivery Management
        elif main_choice == '4':  
            manager = DeliveryManager()
        
        ## Quit Program
        elif main_choice == '0':  
            print("\nExiting. Thank You for using the application.")
            break
        
        ## Catches all invalid selections
        else:
            print("\nInput not recognised. Please try again.")


if __name__ == "__main__":
    main()