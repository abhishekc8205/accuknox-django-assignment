
### Q3_Transactions.md

```markdown
# Q3. Do Django signals run in the same database transaction as the caller?

![Q3 Output](screenshots/Q3.png)

Django signals do not automatically create database transactions. However, when the caller uses `transaction.atomic()`, database operations performed by the synchronous receiver participate in the same active transaction when using the same database connection.

In this project, the signal receiver creates a `SignalLog` record whenever an `Item` is created.

Run the demonstration:

```bash
python manage.py demo_signals