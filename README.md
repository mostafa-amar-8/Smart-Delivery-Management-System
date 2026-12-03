Project Description
Smart Delivery Management System

A console application written in Python that manages shipment data for a delivery company. It demonstrates core Object-Oriented Programming (OOP) concepts through three cooperating classes, and it reads shipment details from the user, stores them, displays them, and lets the user search by tracking code.

Features
Reads data for three shipments from the user (tracking code, description, weight, delivery fee, and destination address).
Stores shipments in a delivery center that holds up to 10 shipments.
Calculates the estimated cost of each shipment automatically.
Prints all shipments using an indexer.
Searches for a shipment by its tracking code and reports whether it was found.
Demonstrates the copy behavior of the address class.
Classes

1. DeliveryAddress
Stores a delivery location (city, street, building number) and provides GetFullAddress() to return the full address as a single string.

2. Shipment
Represents a single shipment. It applies encapsulation: private fields, a read-only tracking code, validated description and weight, and a delivery fee that can only be changed through UpdateDeliveryFee(). Its EstimatedCost is a calculated value:

EstimatedCost = DeliveryFee + (Weight × 5)

3. DeliveryCenter
Manages a fixed-size collection of up to 10 shipments. It provides an indexer to get or replace a shipment by position (returning None or doing nothing for an invalid index) and AddShipment(), which adds a shipment to the first free slot and returns True, or False when the center is full.

OOP Concepts Demonstrated
Classes and objects
Encapsulation and validation
Properties / getters and setters
Calculated properties
Composition (a shipment contains an address)
Indexer (__getitem__ / __setitem__)
Copying objects safely
Sample Run
Enter Shipment 1 Data
Tracking Code: SH-101
Description: Laptop
Weight: 3
Delivery Fee: 100
City: Cairo
Street: Tahrir Street
Building Number: 15

Shipment added successfully.

--- All Shipments ---
Tracking Code: SH-101
Description: Laptop
Weight: 3 KG
Delivery Fee: 100 EGP
Destination: 15 Tahrir Street, Cairo
Estimated Cost: 115 EGP

Enter a tracking code to search: SH-101
Shipment found: SH-101 - Laptop
How to Run
python project.py

Requires Python 3.

If you need it shorter (for example, a two-sentence summary for a submission form or a README header), tell me the length and where it will be used.
