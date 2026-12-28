"""
country_data.py - a class that holds the table and answers questions about it.
"""


class CountryData:
    """Wraps a pandas table so the dashboard can filter and summarise it."""

    def __init__(self, df):
        self.df = df.copy()                     # never change the caller's table

    def count(self):
        return len(self.df)

    def filter(self, category, chosen, value):
        """A new CountryData with only the chosen groups and no empty values."""
        kept = self.df[self.df[category].isin(chosen)].dropna(subset=[value])
        return CountryData(kept)

    def group_means(self, category, value):
        """Average of 'value' for each group in 'category'."""
        return self.df.groupby(category)[value].mean()

    def top_group(self, category, value):
        """The group with the highest average, or None if there are no rows."""
        if self.df.empty:
            return None
        return self.group_means(category, value).idxmax()
