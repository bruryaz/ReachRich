from app.models.account import Account

accounts: list[Account] = [
    Account(id="acc1", user_id="user1", name="Checking Account", account_type="checking", opening_balance=1000.00),
    Account(id="acc2", user_id="user1", name="Savings Account", account_type="savings", opening_balance=5000.00)
]
