# Energy conversion
# 1 US therm = 29.300111 kWh

THERM_TO_KWH = 29.300111

def therms_to_kwh(therms):
    """Convert US therms to kWh."""
    return therms * THERM_TO_KWH


def kwh_to_therms(kwh):
    """Convert kWh to US therms."""
    return kwh / THERM_TO_KWH


# Example usage
print("10 therms =", therms_to_kwh(10), "kWh")
print("100 kWh =", kwh_to_therms(100), "therms")
