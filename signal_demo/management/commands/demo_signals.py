from django.core.management.base import BaseCommand

from signal_demo.signals import run_signal_demo


class Command(BaseCommand):
    help = "Demonstrate Django signal execution and transaction behaviour."

    def handle(self, *args, **options):
        run_signal_demo()
