
# Q1. Are Django signals synchronous or asynchronous by default?

![Q1 Output](screenshots/Q1.png)

Django signals called with `send()` execute synchronous receivers synchronously. This means the sender waits for each synchronous receiver to finish before `send()` returns.

In this project, the `post_save` receiver is defined in `signal_demo/signals.py`. When an `Item` is created, the receiver creates a `SignalLog` record.

Run the demonstration:

```bash
python manage.py demo_signals
```

The output shows that the log record already exists after `Item.objects.create()` returns. This proves that the synchronous receiver has completed.

**Conclusion:** A normal synchronous receiver connected to `Signal.send()` runs synchronously. Django also supports asynchronous receivers and `asend()`, but a normal `send()` call executes synchronous receivers synchronously.
