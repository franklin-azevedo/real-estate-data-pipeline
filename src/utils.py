# src/utils.py

import pandas as pd

def format_currency_eur(amount: float) -> str:
    """Formats a numeric float to a standard EUR currency string (€X,XXX)."""
    if amount is None or pd.isna(amount):
        return "€0"
    return f"€{amount:,.0f}"

def format_thousands_eur(value, tick_number):
    """
    Helper function for Matplotlib Y-axis.
    Formats values like 2500 to '€2.5K' or 1000 to '€1K'.
    Prevents scientific notation (e.g. 1e3 / 1e6) on charts.
    """
    if value >= 1e3:
        val_k = value / 1e3
        return f'€{val_k:.1f}K'.replace('.0K', 'K')
    return f'€{value:.0f}'