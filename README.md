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
## **In both the view and the signal receiver, I printed:

## **```python
threading.get_ident()

view thread id: 1740
receiver thread id: 1740

## **Q3: Do Django signals run in the same database transaction as the caller?**

###  **Answer:**  
Yes — by default, Django signals run inside the **same database transaction** as the code that triggered them.

This means:

- If the caller is inside `transaction.atomic()`,
- And the transaction rolls back,
- Then **all database operations done inside the signal receiver are also rolled back**.

---

###  **Proof (from this project):**

1. I created a `Parent` object inside a `transaction.atomic()` block.
2. The `post_save` signal receiver for `Parent` created a `Child` record.
3. Then I raised an exception intentionally inside the atomic block to force a rollback.
4. After the rollback, the database was checked:
   - The `Child` object **did NOT exist**.

This shows the signal's database actions were rolled back together with the transaction.

---

### ✔ **JSON Output from the `/create-rollback/` endpoint:**

```json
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
