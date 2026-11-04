class ParkingPermit:
    """represent a university parking permit"""

    def __init__(self, owner: str, months: int,
                 fee_schedule: dict[str, float]) -> None:
        """
        initializing a parking permit

        parameters:
            owner: name of the permit owner
            months: number of months purchased
            fee_schedule: dictionary containing permit fees

        preconditions:
            months must be greater than zero
        """
        if months <= 0:
            raise ValueError("Months must be greater than zero")

        self.owner = owner
        self.months = months
        self.fee_schedule = fee_schedule.copy()

    def cost(self) -> float:
        """
        return the permit cost

        subclasses should override this method
        """
        raise NotImplementedError("Subclasses must implement cost()")

    def __str__(self) -> str:
        """return a readable description of the permit"""
        return f"Owner: {self.owner}, Months: {self.months}"

    def __repr__(self) -> str:
        """return a detailed representation of the permit"""
        return (f"ParkingPermit({self.owner!r}, {self.months!r}, "
                f"{self.fee_schedule!r})")


class StudentPermit(ParkingPermit):
    """represent a student parking permit"""

    def __init__(self, owner: str, months: int,
                 fee_schedule: dict[str, float],
                 vehicles: int) -> None:
        """
        initalizing a student parking permit

        parameters:
            owner: name of the student
            months: number of months purchased
            fee_schedule: dictionary containing student fees
            vehicles: number of registered vehicles

        preconditions:
            vehicles must be at least one
        """
        super().__init__(owner, months, fee_schedule)

        if vehicles < 1:
            raise ValueError("Vehicles must be at least one")

        self.vehicles = vehicles

    def cost(self) -> float:
        """
        calculate the total student permit cost

        includes the monthly fee and a one-time fee for each additional vehicle after the first
        """
        monthly_fee = self.fee_schedule["monthly"]
        extra_fee = self.fee_schedule["extra_vehicle"]

        return (self.months * monthly_fee +
                (self.vehicles - 1) * extra_fee)

    def __str__(self) -> str:
        """return a readable student permit description."""
        return (f"Student Permit - {super().__str__()}, "
                f"Vehicles: {self.vehicles}, Cost: ${self.cost():.2f}")

    def __repr__(self) -> str:
        """return a detailed student permit representation."""
        return (f"StudentPermit({self.owner!r}, {self.months!r}, "
                f"{self.fee_schedule!r}, {self.vehicles!r})")


class FacultyPermit(ParkingPermit):
    """represent a faculty parking permit."""

    def __init__(self, owner: str, months: int,
                 fee_schedule: dict[str, float],
                 garage_access: bool) -> None:
        """
        initializing a faculty parking permit

        parameters:
            owner: name of the faculty member
            months: number of months purchased
            fee_schedule: dictionary containing faculty fees
            garage_access: whether garage access is included
        """
        super().__init__(owner, months, fee_schedule)
        self.garage_access = garage_access

    def cost(self) -> float:
        """
        calculate the total faculty permit cost

        includes the monthly fee and an additional monthly charge if garage access is enabled
        """
        monthly_fee = self.fee_schedule["monthly"]
        garage_fee = self.fee_schedule["garage"]

        total = self.months * monthly_fee

        if self.garage_access:
            total += self.months * garage_fee

        return total

    def __str__(self) -> str:
        """return a readable faculty permit description"""
        garage = "Yes" if self.garage_access else "No"

        return (f"Faculty Permit - {super().__str__()}, "
                f"Garage Access: {garage}, Cost: ${self.cost():.2f}")

    def __repr__(self) -> str:
        """return a detailed faculty permit representation"""
        return (f"FacultyPermit({self.owner!r}, {self.months!r}, "
                f"{self.fee_schedule!r}, {self.garage_access!r})")


def summarize_list(permits: list[ParkingPermit]) -> float:
    """
    print each permit owner's name and cost

    parameters:
        permits: a list containing student and faculty permits

    returns:
        total revenue from all permits
    """
    total = 0.0

    print("\nPermit Summary")
    print("------------------------------")

    for permit in permits:
        print(f"{permit.owner}: ${permit.cost():.2f}")
        total += permit.cost()

    print("------------------------------")
    print(f"Total Revenue: ${total:.2f}")

    return total


def main() -> None:
    """create permits and demonstrate their methods"""

    #fee schedules
    student_fees = {
        "monthly": 25.0,
        "extra_vehicle": 10.0
    }

    faculty_fees = {
        "monthly": 40.0,
        "garage": 15.0
    }

    #creating permit objects
    student1 = StudentPermit("Jean", 4, student_fees, 2)
    student2 = StudentPermit("Elio", 3, student_fees, 1)

    faculty1 = FacultyPermit("Dr. Grace", 6, faculty_fees, True)
    faculty2 = FacultyPermit("Dr. Mana", 4, faculty_fees, False)

    #demonstrate __str__
    print("Permit Objects:")
    print(student1)
    print(student2)
    print(faculty1)
    print(faculty2)

    #demonstrate __repr__
    print("\nObject Representations:")
    print(repr(student1))
    print(repr(student2))
    print(repr(faculty1))
    print(repr(faculty2))

    #mixed list of permits
    permits = [student1, student2, faculty1, faculty2]

    #calc total revenue
    total_revenue = summarize_list(permits)


if __name__ == "__main__":
    main()