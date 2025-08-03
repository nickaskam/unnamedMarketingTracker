class OrganicProjection:
    def __init__(self, paid_revenue_by_month: dict, organic_lift_pct: float = 0.2):
        """
        paid_revenue_by_month: {1: 50000, 2: 60000, ...}
        organic_lift_pct: e.g., 0.2 = 20% of paid revenue
        """
        self.paid_revenue_by_month = paid_revenue_by_month
        self.organic_lift_pct = organic_lift_pct
        self.monthly_data = {}

    def project(self):
        for month, paid_revenue in self.paid_revenue_by_month.items():
            organic_revenue = paid_revenue * self.organic_lift_pct
            self.monthly_data[month] = {
                "organic_revenue": organic_revenue,
                "total_revenue": paid_revenue + organic_revenue
            }

    def run_projection(self):
        self.project()
        total_organic = sum(data["organic_revenue"] for data in self.monthly_data.values())
        total_combined = sum(data["total_revenue"] for data in self.monthly_data.values())
        return {
            "monthly": self.monthly_data,
            "total_organic": total_organic,
            "total_combined": total_combined
        }
    

if __name__ == "__main__":
    # Example usage
    paid_revenue_by_month = {1: 50000}
    organic_projection = OrganicProjection(paid_revenue_by_month, organic_lift_pct=0.2)
    results = organic_projection.run_projection()
    
    print("Organic Projection Results")
    print("==========================================")
    for month, data in results['monthly'].items():
        print(f"Month {month}: Organic Revenue: ${data['organic_revenue']:,.2f}, Total Revenue: ${data['total_revenue']:,.2f}")
    print(f"Total Organic Revenue: ${results['total_organic']:,.2f}")
  