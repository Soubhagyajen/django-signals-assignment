# core/views.py
import time
import threading
from django.http import JsonResponse
from django.db import transaction
from .models import Parent, Child

def create_with_sync_signal(request):
    """
    Create Parent normally and measure elapsed time.
    Receiver create_child_sync sleeps 2s: if synchronous the request will take >=2s.
    """
    start = time.time()
    print(">>> view thread id:", threading.get_ident())
    parent = Parent.objects.create(name="sync-test")
    elapsed = time.time() - start
    child_count = Child.objects.filter(parent=parent).count()
    return JsonResponse({
        "elapsed_seconds": round(elapsed, 3),
        "child_count": child_count,
        "note": "Receiver sleeps 2s; elapsed should be >=2 if synchronous."
    })

def create_with_rollback(request):
    """
    Demonstrate that signal-created DB rows are rolled back if the parent transaction is rolled back.
    """
    try:
        with transaction.atomic():
            parent = Parent.objects.create(name="rollback-test")
            print(">>> view (inside atomic) thread id:", threading.get_ident())
            # Receivers are synchronous and already ran; now we force a rollback.
            raise RuntimeError("Forcing rollback of the transaction")
    except Exception as e:
        # After rollback, check whether any Child for that parent exists
        exists = Child.objects.filter(parent__name="rollback-test").exists()
        return JsonResponse({
            "exception": str(e),
            "child_exists_after_rollback": exists,
            "note": "Expect False if receiver runs inside the same DB transaction."
        })

def create_with_on_commit(request):
    """
    Demonstrate transaction.on_commit behavior.
    """
    # Case 1: commit normally
    with transaction.atomic():
        parent1 = Parent.objects.create(name="oncommit-commit")
    # after leaving atomic block, commit happened and on_commit callbacks should have run
    exists_commit = Child.objects.filter(parent__name="oncommit-commit").exists()

    # Case 2: rollback (schedule on_commit but rollback the transaction)
    try:
        with transaction.atomic():
            parent2 = Parent.objects.create(name="oncommit-rollback")
            # on_commit scheduled by receiver
            raise RuntimeError("force rollback for on_commit test")
    except RuntimeError:
        pass

    exists_rollback = Child.objects.filter(parent__name="oncommit-rollback").exists()

    return JsonResponse({
        "exists_after_commit": exists_commit,
        "exists_after_rollback": exists_rollback,
        "note": "on_commit callbacks run only if the transaction commits."
    })
