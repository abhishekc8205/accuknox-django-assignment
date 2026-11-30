
# AccuKnox Django Trainee Assignment

This repository contains a Django project demonstrating Django signal behaviour and a custom iterable `Rectangle` class.

## Requirements

- Python 3.10 or newer
- Django 5.x

## Setup

### Windows

```powershell
py -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python manage.py migrate
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
```

## Run the demonstrations

### Q1, Q2 and Q3 – Django Signals

Run the following command to demonstrate all three questions:

```bash
python manage.py demo_signals
```

### Q4 – Rectangle

Open Django shell:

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

## Run the tests

Run all tests:

```bash
python manage.py test
```

Run Django Signals tests:

```bash
python manage.py test signal_demo
```

Run Rectangle tests:

```bash
python manage.py test rectangle_demo
```

The tests cover:
- Synchronous receiver execution
- Same-thread execution for a synchronous receiver
- Receiver database writes rolling back with an active `atomic()` transaction
- Rectangle iteration output and order

## Assignment answers

See the `answers/` directory for the written answers to Q1-Q4.

## Project structure

```text
accuknox_django_assignment/
├── answers/
├── config/
├── rectangle_demo/
├── signal_demo/
├── manage.py
├── requirements.txt
└── README.md
```

No virtual environment or local SQLite database is included. Create both locally by following the setup steps above.
