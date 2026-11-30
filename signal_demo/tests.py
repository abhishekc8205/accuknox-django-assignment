import threading

from django.db import transaction
from django.test import TransactionTestCase

from .models import Item, SignalLog


class SignalBehaviourTests(TransactionTestCase):
    reset_sequences = True

    def test_receiver_runs_before_save_returns(self):
        item = Item.objects.create(name="sync test")
        # post_save receiver has run before create() returns.
        self.assertTrue(SignalLog.objects.filter(item=item).exists())

    def test_receiver_runs_in_caller_thread(self):
        caller_thread_id = threading.get_ident()
        captured = {}

        # Connect a temporary receiver to record the executing thread.
        from django.db.models.signals import post_save

        def record_thread(sender, instance, created, **kwargs):
            if created and instance.name == "thread test":
                captured["receiver_thread_id"] = threading.get_ident()

        post_save.connect(record_thread, sender=Item, weak=False)
        try:
            Item.objects.create(name="thread test")
        finally:
            post_save.disconnect(record_thread, sender=Item)

        self.assertEqual(captured["receiver_thread_id"], caller_thread_id)

    def test_receiver_database_write_rolls_back_with_atomic_block(self):
        item_id = None
        with self.assertRaises(RuntimeError):
            with transaction.atomic():
                item = Item.objects.create(name="rollback test")
                item_id = item.pk
                self.assertTrue(SignalLog.objects.filter(item=item).exists())
                raise RuntimeError("force rollback")

        self.assertFalse(Item.objects.filter(pk=item_id).exists())
        self.assertFalse(SignalLog.objects.filter(item_id=item_id).exists())
