# core/signals.py
import threading
import time
from django.db import transaction
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Parent, Child

@receiver(post_save, sender=Parent)
def create_child_sync(sender, instance, created, **kwargs):
    # Only run on creation
    if not created:
        return
    print(">>> receiver create_child_sync started")
    print("    receiver thread id:", threading.get_ident())
    # in_atomic_block indicates whether we are currently in a transaction
    in_atomic = transaction.get_connection().in_atomic_block
    print("    receiver in_atomic_block:", in_atomic)
    # Sleep to show the caller is blocked until this finishes (synchronous)
    time.sleep(2)
    Child.objects.create(parent=instance, created_by="create_child_sync", note="created by sync receiver")
    print(">>> receiver create_child_sync finished")

@receiver(post_save, sender=Parent)
def create_child_on_commit(sender, instance, created, **kwargs):
    if not created:
        return
    print(">>> receiver create_child_on_commit started")
    print("    receiver thread id:", threading.get_ident())
    in_atomic = transaction.get_connection().in_atomic_block
    print("    receiver in_atomic_block:", in_atomic)

    def _create_after_commit():
        print("    on_commit callback running in thread:", threading.get_ident())
        Child.objects.create(parent=instance, created_by="on_commit", note="created in on_commit")

    transaction.on_commit(_create_after_commit)
    print(">>> receiver create_child_on_commit finished (scheduled on_commit)")
