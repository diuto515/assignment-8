class Race:
    def __init__(self, name, distance, cars):
        self.name = name
        self.distance = distance
        self.cars = cars

    def hour_passes(self):
        for car in self.cars:
            car.drive()

    def print_status(self):
        print("\n--- Race Status ---")
        print("Name\tSpeed\tDistance")
        for car in self.cars:
            print(f"{car.name}\t{car.speed}\t{car.distance}")

    def race_finished(self):
        return any(car.distance >= self.distance for car in self.cars)