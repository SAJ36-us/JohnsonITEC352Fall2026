class Jobs:
    def __init__(self, company_name, city, state, opportunity_amount):
        self._company_name = company_name
        self._city = city
        self._state = state
        self._opportunity_amount = opportunity_amount

    def display_summary(self):
        print(f"Company: {self._company_name}")
        print(f"Location: {self._city}, {self._state}")
        print(f"Pay: ${self._opportunity_amount}")

    def __str__(self):
        return f"{self._company_name} in {self._city}, {self._state}"

class PartTimeJob(Jobs):
    def __init__(self, company_name, city, state, opportunity_amount, hours_per_week):
        super().__init__(company_name, city, state, opportunity_amount)
        self._hours_per_week = hours_per_week

    def display_summary(self):  # Overrides Jobs.display_summary()
        print("Part-Time Job")
        super().display_summary()
        print(f"Hours per week: {self._hours_per_week}")


class Internship(Jobs):
    def __init__(self, company_name, city, state, opportunity_amount, college_credit):
        super().__init__(company_name, city, state, opportunity_amount)
        self._college_credit = college_credit
    def display_summary(self):  # Overrides Jobs.display_summary()
        print("Internship")
        super().display_summary()
        print(f"College credit: {self._college_credit}")
