from .posting import post_entry


def issue_refund(account, original_charge_cents):
    """Reverse a settled charge and return the amount refunded."""
    if original_charge_cents <= 0:
        raise ValueError("Expected a positive charge")

    if post_entry(account, -original_charge_cents):
        return original_charge_cents
    return 0
