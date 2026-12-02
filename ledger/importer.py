from .posting import post_entry


def import_charges(account, amounts_cents):
    return sum(post_entry(account, cents) for cents in amounts_cents)
