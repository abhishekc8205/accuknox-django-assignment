from django.test import SimpleTestCase

from .rectangle import Rectangle


class RectangleTests(SimpleTestCase):
    def test_rectangle_is_iterable_in_required_order(self):
        rectangle = Rectangle(10, 5)
        self.assertEqual(
            list(rectangle),
            [{"length": 10}, {"width": 5}],
        )
