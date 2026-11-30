
### Q2_Threading.md

```markdown
# Q2. Do Django signals run in the same thread as the caller?

![Q2 Output](screenshots/Q2.png)

A synchronous Django signal receiver runs in the same thread as the code that sends the signal.

In this project, Python's `threading.get_ident()` is used to get the thread ID of the caller and the signal receiver.

Run the demonstration:

```bash
python manage.py demo_signals