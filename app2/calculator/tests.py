from django.test import TestCase


class CalculatorTests(TestCase):
    def test_add(self):
        response = self.client.get("/calculate", {"operation": "add", "a": 2, "b": 3})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["result"], 5)

    def test_subtract(self):
        response = self.client.get("/calculate", {"operation": "subtract", "a": 5, "b": 3})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["result"], 2)

    def test_multiply(self):
        response = self.client.get("/calculate", {"operation": "multiply", "a": 4, "b": 3})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["result"], 12)

    def test_divide(self):
        response = self.client.get("/calculate", {"operation": "divide", "a": 6, "b": 3})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["result"], 2)

    def test_divide_by_zero(self):
        response = self.client.get("/calculate", {"operation": "divide", "a": 6, "b": 0})
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()["error"], "Cannot divide by zero")

    def test_invalid_operation(self):
        response = self.client.get("/calculate", {"operation": "modulo", "a": 6, "b": 3})
        self.assertEqual(response.status_code, 400)

    def test_non_numeric_input(self):
        response = self.client.get("/calculate", {"operation": "add", "a": "x", "b": 3})
        self.assertEqual(response.status_code, 400)
