def fire_alarm(self):
    print("🔥 Fire alarm! Moving all elevators to bottom floor.")
    for elevator in self.elevators:
        elevator.go_to_floor(elevator.bottom)