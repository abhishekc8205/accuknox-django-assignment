
### Q4_Rectangle.md

```markdown
# Q4. Create a custom iterable Rectangle class

![Q4 Output](screenshots/Q4.png)

The Rectangle class is implemented in `rectangle_demo/rectangle.py`.

It accepts two integer values: `length` and `width`. The `__iter__()` method uses `yield` to return two dictionaries in the required order.

Open the Django shell:

```bash
python manage.py shell