
# Q2. Do Django signals run in the same thread as the caller?

![Q2 Output](screenshots/Q2.png)

A synchronous Django signal receiver runs in the same thread as the code that sends the signal.

In this project, Python's `threading.get_ident()` is used to capture the thread ID inside the caller and inside the signal receiver.

Run the demonstration:

```bash
python manage.py demo_signals
```

The output displays the caller's thread ID and the receiver's thread ID. Both IDs are the same.

This proves that the synchronous signal receiver executes in the caller's thread.

**Conclusion:** A synchronous Django signal receiver runs in the same thread as the caller.
