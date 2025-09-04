# Crete class initialize attributes A2
#A8 Atlete class and attributes
class Athlete:
    def __init__(self, name, sex, age, qualifications, records):
        self.name = name
        self.sex = sex
        self.age = age
        self.qualifications = qualifications
        self.records = records

    # Print method
    def print_attributes(self):
        # print attributes A3
        print("-----Athlete Details Main-----")
        print("Name: ", self.name)
        print("Sex: ", self.sex)
        print("Age: ", self.age)
        print(" Qualifications: ", self.qualifications)
        print("Records: ", self.records)

    # Update methods 1 per attribute A4
    def update_name(self, name):
        self.name = name

    def update_sex(self, sex):
        self.sex = sex

    def update_age(self, age):
        self.age = age

    def update_qualifications(self, qualifications):
        self.qualifications = qualifications

    def update_records(self, records):
        self.records = records


# Child class, Inherits Athlete class A5
# A9 Child class extra attributes
class Runner(Athlete):
    def __init__(self, name, sex, age, qualifications, records, speed, distance):
        super().__init__(name, sex, age, qualifications, records)
        #extra runner specs/attributes
        self.speed = speed
        self.distance = distance

    def print_attributes(self):
        super().print_attributes()
        print("Speed: ", self.speed)
        print("Distance: ", self.distance)

    def update_speed(self, speed):
        self.speed = speed

    def update_distance(self, distance):
        self.distance = distance


#  Methods to print all the attributes A6
# A10 Perform examples
if __name__ == "__main__":
    athlete1 = Athlete("adam", "Male", 22, ["H8 Sports Super"], [{"event: ": "100m", "time": "10.5 seconds"}])
    athlete1.print_attributes()

    # Perform Updates on child class A7
    print("//////////Updating age and qualifications//////////")
    athlete1.update_age(26)
    athlete1.update_qualifications(["H8 Sports Super", "PHD Sports Super"])
    athlete1.print_attributes()

    print("\n ////////// Runners Child Class//////////// ")
    #
    runner1 = Runner("Jade", "Female", 22, ["H8 Sports F DOOM"], [{"event": "Marathon", "time": "2h 30m"}], 8.5, 30000)
    runner1.print_attributes()

    print("\n//// Update runner's speed and distance /////")
    runner1.update_speed(9.0)
    runner1.update_distance(6000)
    runner1.print_attributes()

# end
