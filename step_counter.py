
import time

class StepCounter:
    def __init__(self):
        self.steps = 0

    def add_steps(self, count):
        if count > 0:
            self.steps += count

    def get_steps(self):
        return self.steps


def main():
    counter = StepCounter()

    print("🚶 Step Counter Started")
    print("Type number of steps walked or 'q' to quit\n")

    while True:
        user_input = input("Enter steps: ")

        if user_input.lower() == 'q':
            break

        if user_input.isdigit():
            counter.add_steps(int(user_input))
            print(f"Total Steps: {counter.get_steps()}\n")
        else:
            print("Invalid input\n")

    print("🏁 Final Step Count:", counter.get_steps())


if __name__ == "__main__":
    main()
