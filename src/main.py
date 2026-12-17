import csv
from pathlib import Path


class CircularQueue:
    """Circular queue used to maintain beneficiary order."""

    def __init__(self, members):
        self.capacity = len(members)
        self.items = [None] * self.capacity
        self.front = 0
        self.size = 0

        for member in members:
            self.enqueue(member)

    def enqueue(self, member):
        if self.size == self.capacity:
            raise OverflowError("Queue is full")

        rear = (self.front + self.size) % self.capacity
        self.items[rear] = member
        self.size += 1

    def dequeue(self):
        if self.size == 0:
            raise IndexError("Queue is empty")

        member = self.items[self.front]
        self.items[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.size -= 1

        return member

    def peek(self):
        if self.size == 0:
            raise IndexError("Queue is empty")

        return self.items[self.front]

    def rotate(self):
        member = self.dequeue()
        self.enqueue(member)

    def display(self):
        return [
            self.items[(self.front + i) % self.capacity]
            for i in range(self.size)
        ]


class NjangiSystem:
    """Manages members, payments and beneficiary distribution."""

    def __init__(self, members, contribution=5000):
        if not members:
            raise ValueError("At least one member is required")

        self.members = members
        self.contribution = contribution

        # Array containing payment statuses.
        self.payment_status = [False] * len(members)

        # Maps each member ID to its array position.
        self.member_index = {
            member["member_id"]: index
            for index, member in enumerate(members)
        }

        # Circular queue maintains beneficiary order.
        self.beneficiaries = CircularQueue(
            [member["member_id"] for member in members]
        )

        self.paid_count = 0
        self.current_round = 1
        self.total_distributed = 0

    def record_payment(self, member_id, amount):
        if member_id not in self.member_index:
            raise ValueError("Unknown member")

        if amount != self.contribution:
            raise ValueError("Incorrect contribution amount")

        index = self.member_index[member_id]

        if self.payment_status[index]:
            raise ValueError("Duplicate payment")

        self.payment_status[index] = True
        self.paid_count += 1

        return True

    def all_members_paid(self):
        return self.paid_count == len(self.members)

    def distribute(self):
        if not self.all_members_paid():
            raise ValueError("Cannot distribute: payments are incomplete")

        beneficiary = self.beneficiaries.peek()
        amount = self.paid_count * self.contribution

        self.total_distributed += amount

        # Move current beneficiary to the back.
        self.beneficiaries.rotate()

        # Reset payment array for the next round.
        self.payment_status = [False] * len(self.members)
        self.paid_count = 0
        self.current_round += 1

        return beneficiary, amount


def load_members(filename):
    with open(filename, newline="", encoding="utf-8") as file:
        return [
            {
                "member_id": int(row["member_id"]),
                "member_name": row["member_name"],
                "position": int(row["position"]),
                "status": row["status"]
            }
            for row in csv.DictReader(file)
            if row["status"] == "active"
        ]


def run_system():
    project_root = Path(__file__).resolve().parent.parent

    members_file = project_root / "data" / "members.csv"
    payments_file = project_root / "data" / "payments.csv"

    members = load_members(members_file)
    system = NjangiSystem(members)

    print("NJANGI MANAGEMENT SYSTEM")
    print("------------------------")

    with open(payments_file, newline="", encoding="utf-8") as file:
        payments = csv.DictReader(file)

        for payment in payments:
            round_number = int(payment["round_number"])

            if round_number != system.current_round:
                print(
                    f"Round {system.current_round}: "
                    f"{system.paid_count} payments recorded. "
                    "Waiting for remaining payments."
                )

                if round_number > system.current_round:
                    print("Warning: incomplete round detected.")
                    break

            if payment["status"] != "paid":
                continue

            try:
                system.record_payment(
                    int(payment["member_id"]),
                    int(payment["amount"])
                )

                if system.all_members_paid():
                    beneficiary, amount = system.distribute()

                    print(
                        f"Round {round_number}: "
                        f"Member {beneficiary} receives "
                        f"{amount:,} FCFA"
                    )

            except ValueError as error:
                print(f"Payment error: {error}")

    print("\nFinal beneficiary order:")
    print(system.beneficiaries.display())

    print("Total distributed:", system.total_distributed, "FCFA")


if __name__ == "__main__":
    run_system()