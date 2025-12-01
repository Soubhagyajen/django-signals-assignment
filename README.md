# Django Signals Assignment  
This repository contains a Django project that demonstrates the behavior of Django Signals, along with unit tests and a custom Python class implementation.

---

#  Part 1 — Assignment Answers (Theory)

## **Q1: Are Django signals executed synchronously or asynchronously by default?**

### **Answer:**  
Django signals are **synchronous by default**.

This means when a signal is triggered (`post_save`, `pre_save`, etc.), Django **waits** for all signal receivers to finish before returning from the original function/view.

###  **Proof from project:**
- In `create_child_sync` receiver, I added `time.sleep(2)`.
- When the endpoint `/create-sync/` is called, the response is delayed by ~2 seconds.
- This proves the view waits for the signal receiver → **synchronous behavior**.

---

## **Q2: Do Django signals run in the same thread as the caller?**

###  **Answer:**  
Yes — Django signals run in the **same thread** as the sender.

###  **Proof from project:**
In both the view and the signal receiver, I printed:

```python
threading.get_ident()

view thread id: 1740
receiver thread id: 1740

Q3: Do Django signals run in the same database transaction as the caller?

Answer:

Yes — by default, Django signals run in the same database transaction as the code that triggered them.

 Proof from project:

Inside transaction.atomic() I created a Parent.

post_save receiver created a Child object.

Then I raised an exception to force rollback.

After rollback → the Child did NOT exist.

output
{
  "exception": "Forcing rollback of the transaction",
  "child_exists_after_rollback": false
}


class Rectangle:
    def __init__(self, length: int, width: int):
        if not isinstance(length, int) or not isinstance(width, int):
            raise TypeError("length and width must be integers")
        self.length = length
        self.width = width

    def __iter__(self):
        yield {"length": self.length}
        yield {"width": self.width}

    def __repr__(self):
        return f"Rectangle(length={self.length}, width={self.width})"
