#CALSS 1 >>>>>>>>>>DILEVERY ADDRESS

class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def GetFullAddress(self):
        return f"{self.building_number} {self.street}, {self.city}"


#CLASS 2>>>>>>>>>>>>>> SHIPMMENT ##############################################################

class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self._tracking_code = tracking_code
        self._description = ""
        self._weight = 1
        self._delivery_fee = delivery_fee
        self.destination = destination
        self.set_description(description)
        self.set_weight(weight)

    # TrackingCode METHOD : 
    def get_tracking_code(self):
        return self._tracking_code

    # Description METHODD :
    def get_description(self):
        return self._description

    def set_description(self, value):
        if not value or not value.strip():
            print("Description cannot be empty")
        self._description = value

    # Weight METHOD :
    def get_weight(self):
        return self._weight

    def set_weight(self, value):
        if value <= 0:
            print("Weight must be greater than 0")
        self._weight = value

    # DeliveryFee METHOD  :
    def get_delivery_fee(self):
        return self._delivery_fee

    # EstimatedCost METHOD :
    def get_estimated_cost(self):
        return self._delivery_fee + (self._weight * 5)

    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self._delivery_fee = new_fee

    def print_shipment(self):
        print(f"Tracking Code: {self.get_tracking_code()}")
        print(f"Description: {self.get_description()}")
        print(f"Weight: {self.get_weight()} KG")
        print(f"Delivery Fee: {self.get_delivery_fee()} EGP")
        print(f"Destination: {self.destination.GetFullAddress()}")
        print(f"Estimated Cost: {self.get_estimated_cost()} EGP")

#first class test ###############$%################################################

a1 = DeliveryAddress("Cairo", "MOSTAFA AMAR STREET <:", 15)

# نسخة يدوية: كائن جديد بنفس القيم
a2 = DeliveryAddress(a1.city, a1.street, a1.building_number)

a2.city = "Giza"            # نعدّل النسخة فقط
a2.building_number = 99

print("original :", a1.GetFullAddress())
print("modified :", a2.GetFullAddress())

#SECOND CLASS TEST ############################################################

print("\n===== SHIPMENT TEST =====")
s = Shipment("SH-101", "Laptop", 3, 100, a1)         #OBJECT 1
s.print_shipment()

print("\n-- Update fee --")
s.update_delivery_fee(200) 
print("After 200 :", s.get_delivery_fee(), "| Cost:", s.get_estimated_cost())
s.update_delivery_fee(-5)
print("After -5  :", s.get_delivery_fee(), "| (rejected)")

print("\n-- Change weight --")
s.set_weight(10)
print("Weight:", s.get_weight(), "| Cost:", s.get_estimated_cost())
#-----------------------------------------------------------------------------
 

class DeliveryCenter:
    def __init__(self):
        self._shipments = [None] * 10          
    def __getitem__(self, index):           
        if 0 <= index < 10:
            return self._shipments[index]
        return None                            

    def __setitem__(self, index, shipment):   
        if 0 <= index < 10:
            self._shipments[index] = shipment
        #

    def add_shipment(self, shipment):
        for i in range(10):
            if self._shipments[i] is None:     
                self._shipments[i] = shipment
                return True
        return False                           

#TEST ###########################################

center_1 = DeliveryCenter()

print(center_1.add_shipment(Shipment("SH-1", "Laptop", 3, 100, a1)))
print(center_1.add_shipment(Shipment("SH-2", "Phone", 1, 50, a1)))

print(center_1[0].get_tracking_code())
print(center_1[1].get_tracking_code())
print(center_1[2])
print(center_1[50])

center_1[1] = Shipment("SH-9", "Book", 2, 30, a1)
print(center_1[1].get_tracking_code())

############################################

def main():
    # a. إنشاء المركز
    center = DeliveryCenter()

    # b + c. قراءة 3 شحنات وإضافتها
    for n in range(1, 4):
        print(f"Enter Shipment {n} Data")
        code = input("Tracking Code: ")
        desc = input("Description: ")
        weight = int(input("Weight: "))
        fee = int(input("Delivery Fee: "))
        city = input("City: ")
        street = input("Street: ")
        building = int(input("Building Number: "))

        address = DeliveryAddress(city, street, building)
        shipment = Shipment(code, desc, weight, fee, address)

        if center.add_shipment(shipment):
            print("\nShipment added successfully.\n")

    # d. طباعة الشحنات بالـ indexer
    print("--- All Shipments ---")
    for i in range(3):
        center[i].print_shipment()
        print()

    # e. طلب رمز للبحث
    search_code = input("Enter a tracking code to search: ")

    # f. البحث
    found = None
    for i in range(10):
        s = center[i]
        if s is not None and s.get_tracking_code() == search_code:
            found = s
            break

    if found is not None:
        print(f"Shipment found: {found.get_tracking_code()} - {found.get_description()}")
    else:
        print("Shipment not found.")

    # g. نسخ العنوان

    print("\n--- DeliveryAddress copy demo ---")
    a1 = center[0].destination
    a2 = DeliveryAddress(a1.city, a1.street, a1.building_number)
    a2.city = "Giza"
    a2.building_number = a1.building_number + 1
    print("Original:", a1.GetFullAddress())
    print("Modified:", a2.GetFullAddress())


main()
