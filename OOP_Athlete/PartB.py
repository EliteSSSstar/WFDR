import unittest
from PartA import Athlete, Runner   # Import classes to test

# UnitTests
class TestClasses(unittest.TestCase):

    def setUp(self):
        # Create Athlets for testing
        self.athlete = Athlete("Adam", "Male", 22, ["H8 Sports Super"], [{"event": "100m", "time": "10.5s"}])
        self.runner = Runner("Jade", "Female", 22, ["H8 Sports F DOOM"], [{"event": "Marathon", "time": "2h 30m"}], 8.5, 30000)

    # B2 Object is instance of a class
    def test_instance_of_class(self):
        print("\n[B2] Object is instance of a class")
        self.assertIsInstance(self.athlete, Athlete)
        self.assertIsInstance(self.runner, Runner)

    # B3 Object is NOT instance of a class
    def test_not_instance_of_class(self):
        print("\n[B3] Object is NOT instance of a class")
        self.assertNotIsInstance(self.athlete, Runner)
        self.assertNotIsInstance(self.runner, dict)

    # B4 Test if 2 objects are identical
    def test_objects_identical(self):
        print("\n[B4]")
        same_ref = self.athlete
        self.assertIs(self.athlete, same_ref)
        self.assertIsNot(self.athlete, self.runner)

    # B5 Test update for Athlete
    def test_athlete_updates(self):
        print("\n[B5] Test update for Athlete")
        #Name
        self.athlete.update_name("John")
        self.assertEqual(self.athlete.name, "John")

        #Age
        self.athlete.update_age(30)
        self.assertEqual(self.athlete.age, 30)

        #Q
        self.athlete.update_qualifications(["PhD Sports Science"])
        self.assertEqual(self.athlete.qualifications, ["PhD Sports Science"])

        #R
        self.athlete.update_records([{"event": "400m", "time": "50s"}])
        self.assertEqual(self.athlete.records, [{"event": "400m", "time": "50s"}])

    # B5 Test update for Runner
    def test_runner_updates(self):
        print("\n[B5] Test update for Runner")
        self.runner.update_speed(9.5)
        self.assertEqual(self.runner.speed, 9.5)

        self.runner.update_distance(5000)
        self.assertEqual(self.runner.distance, 5000)


# B6 Main Function
if __name__ == "__main__":
    unittest.main(verbosity=2)
