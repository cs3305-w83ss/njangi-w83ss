import sys
import unittest
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent / "src")
)

from main import NjangiSystem, CircularQueue


def create_members(number=12):
    return [
        {
            "member_id": i,
            "member_name": f"Member {i}",
            "position": i,
            "status": "active"
        }
        for i in range(1, number + 1)
    ]


class TestCircularQueue(unittest.TestCase):

    def test_initial_order(self):
        queue = CircularQueue([1, 2, 3])
        self.assertEqual(queue.display(), [1, 2, 3])

    def test_rotation(self):
        queue = CircularQueue([1, 2, 3])
        queue.rotate()
        self.assertEqual(queue.display(), [2, 3, 1])

    def test_empty_queue(self):
        queue = CircularQueue([])

        with self.assertRaises(IndexError):
            queue.dequeue()


class TestNjangiSystem(unittest.TestCase):

    def setUp(self):
        self.system = NjangiSystem(create_members())

    def test_initial_payment_status(self):
        self.assertFalse(self.system.all_members_paid())

    def test_record_payment(self):
        self.system.record_payment(1, 5000)
        self.assertEqual(self.system.paid_count, 1)

    def test_duplicate_payment(self):
        self.system.record_payment(1, 5000)

        with self.assertRaises(ValueError):
            self.system.record_payment(1, 5000)

    def test_incorrect_amount(self):
        with self.assertRaises(ValueError):
            self.system.record_payment(1, 3000)

    def test_unknown_member(self):
        with self.assertRaises(ValueError):
            self.system.record_payment(99, 5000)

    def test_no_distribution_before_full_payment(self):
        with self.assertRaises(ValueError):
            self.system.distribute()

    def test_successful_distribution(self):
        for member_id in range(1, 13):
            self.system.record_payment(member_id, 5000)

        beneficiary, amount = self.system.distribute()

        self.assertEqual(beneficiary, 1)
        self.assertEqual(amount, 60000)

    def test_next_beneficiary(self):
        for member_id in range(1, 13):
            self.system.record_payment(member_id, 5000)

        self.system.distribute()

        self.assertEqual(self.system.beneficiaries.peek(), 2)

    def test_payment_reset(self):
        for member_id in range(1, 13):
            self.system.record_payment(member_id, 5000)

        self.system.distribute()

        self.assertEqual(self.system.paid_count, 0)
        self.assertFalse(self.system.all_members_paid())


if __name__ == "__main__":
    unittest.main()