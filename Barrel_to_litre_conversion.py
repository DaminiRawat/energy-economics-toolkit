# Energy volume conversion
# 1 US petroleum barrel = 158.987294928 liters

BARREL_TO_LITER = 158.987294928

def bbl_to_liters(bbl):
    """Convert petroleum barrels to liters."""
    return bbl * BARREL_TO_LITER


def liters_to_bbl(liters):
    """Convert liters to petroleum barrels."""
    return liters / BARREL_TO_LITER


# Example usage
print("10 barrels =", bbl_to_liters(10), "liters")
print("1000 liters =", liters_to_bbl(1000), "barrels")
