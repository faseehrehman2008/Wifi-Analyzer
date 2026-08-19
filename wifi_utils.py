def signal_to_percent(signal):
    """
    Convert Windows Wi-Fi signal text into an integer percentage.
    Example: '85%' -> 85
    """
    try:
        return int(signal.replace("%", "").strip())
    except (ValueError, AttributeError):
        return 0


def signal_level(signal):
    """
    Return a simple signal quality label.
    """
    percent = signal_to_percent(signal)

    if percent >= 80:
        return "Excellent"
    elif percent >= 60:
        return "Good"
    elif percent >= 40:
        return "Fair"
    elif percent > 0:
        return "Weak"
    else:
        return "Unknown"


def get_frequency(channel):
    """
    Estimate Wi-Fi band from the channel number.
    """
    try:
        channel = int(channel)
    except (ValueError, TypeError):
        return "Unknown"

    if 1 <= channel <= 14:
        return "2.4 GHz"

    if 32 <= channel <= 177:
        return "5 GHz"

    return "Unknown"