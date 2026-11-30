
import threading

from django.db import transaction
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Item, SignalLog


_last_receiver_thread_id = None


@receiver(post_save, sender=Item)
def item_created_receiver(sender, instance, created, **kwargs):
    """
    Synchronous receiver for Item.post_save.
    Captures the actual thread ID inside the receiver.
    """
    global _last_receiver_thread_id

    _last_receiver_thread_id = threading.get_ident()

    if created:
        SignalLog.objects.create(
            item=instance,
            message=f"Receiver ran for item: {instance.name}",
        )


def run_signal_demo():
    """
    Demonstrates synchronous execution, thread identity,
    and database transaction rollback.
    """
    global _last_receiver_thread_id

    # Q1 - Synchronous execution
    print("\nQ1 - Synchronous execution")
    print("Calling Item.objects.create()...")

    item = Item.objects.create(name="Synchronous demo")

    print(
        "Signal receiver has completed. SignalLog count:",
        SignalLog.objects.filter(item=item).count(),
    )

    # Q2 - Same thread as caller
    print("\nQ2 - Same thread as caller")

    _last_receiver_thread_id = None
    caller_thread = threading.get_ident()

    Item.objects.create(name="Thread demonstration")

    receiver_thread = _last_receiver_thread_id

    print(f"Caller thread ID:   {caller_thread}")
    print(f"Receiver thread ID: {receiver_thread}")
    print(f"Same thread:        {caller_thread == receiver_thread}")

    # Q3 - Database transaction
    print("\nQ3 - Database transaction")

    before = Item.objects.count()

    try:
        with transaction.atomic():
            rolled_back_item = Item.objects.create(
                name="This item will roll back"
            )

            print(
                "Inside atomic block - item exists:",
                Item.objects.filter(pk=rolled_back_item.pk).exists(),
            )

            print(
                "Inside atomic block - receiver log exists:",
                SignalLog.objects.filter(item=rolled_back_item).exists(),
            )

            raise RuntimeError("Force rollback for demonstration")

    except RuntimeError:
        print("Forced exception caught; atomic block rolled back.")

    print(
        "After rollback - item count unchanged:",
        Item.objects.count() == before,
    )

    print(
        "After rollback - log for rolled-back item exists:",
        SignalLog.objects.filter(
            message__contains="This item will roll back"
        ).exists(),
    )

    print(
        "\nNote: Signals do not create transactions automatically. "
        "The receiver's database write participates in the caller's "
        "transaction when one is active."
    )
