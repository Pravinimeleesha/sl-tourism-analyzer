from src.loader import load_data

class TourismDataset:
    
    def __init__(self, data):
        self.data = data
        
    def filter(self, country=None , year=None, month=None):
        """Rows matchind any combination of country, year and month."""
        result = self.data
        if country is not None:
            result = result[result["country"] == country]
        if year is not None:
            result = result[result["year"] == year]
        if month is not None:
            result = result[result["month"] == month]
        if result.empty:
            print("No data found for that selection.")
        return result
        
    def yearly_totals(self):
        """Total arrivals for each year."""
        return self.data.groupby("year")["arrivals"].sum()
    
    def monthly_totals(self, year):
        """Total arrivals per month for a given year"""
        return self.filter(year=year).groupby("month")["arrivals"].sum()
    
    def top_countries(self, n=10, year=None):
        """The n countries with most arrivals (optionally for one year)."""
        return self.filter(year=year).groupby("country")["arrivals"].sum().nlargest(n) 
    
    def country_trend(self, country):
        """Monthly arrivals for one country."""
        return self.filter(country=country)[["year", "month", "arrivals"]]
    
    def growth_rate(self, year1, year2):
        """percentage change in arrivals between two years."""
        totals = self.yearly_totals()
        total1 = totals[year1]
        total2 = totals[year2]
        return round((total2 - total1) / total1 * 100,1)
    
if __name__ == "__main__":                 
    data = TourismDataset(load_data())
    print(data.yearly_totals())
    print(data.monthly_totals(2025))
    print(data.top_countries(n=5))
    print(data.top_countries(n=5, year=2025))
    print(data.country_trend("India").head())
    print(data.growth_rate(2024, 2025))
    print(data.filter(country="India", year=2025, month=12))

