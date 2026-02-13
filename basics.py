def calculate_discount(price, is_member):

    if price < 0:
        raise ValueError("Price cannot be negative")
    
    """
    Returns the discounted price.
    Members receive a 10% discount.
    """
    if is_member:
        return price * 0.9
    return price
