
# Q4. Create a custom iterable Rectangle class

![Q4 Output](screenshots/Q4.png)

The `Rectangle` class is implemented in `rectangle_demo/rectangle.py`.

It accepts two integer values: `length` and `width`. The `__iter__()` method uses `yield` to return two dictionaries in the required order.

Open the Django shell:

```bash
python manage.py shell
```

Run the following Python code:

```python
from rectangle_demo.rectangle import Rectangle

rectangle = Rectangle(10, 5)
print(list(rectangle))
```

Expected output:

```text
[{'length': 10}, {'width': 5}]
```

**Conclusion:** The Rectangle class is iterable and returns the length dictionary first, followed by the width dictionary.
