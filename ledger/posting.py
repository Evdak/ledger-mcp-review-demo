def post_entry(account, amount_cents):
    """Apply one entry to the account and report whether it was posted."""
    if amount_cents == 0:
        return False

    account.balance_cents += amount_cents
    return True
