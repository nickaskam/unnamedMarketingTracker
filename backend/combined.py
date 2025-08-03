from paid import PaidMarketingProjection
from organic import OrganicProjection

class CombinedProjection:
    def __init__(self, paid_proj, organic_proj):
        self.paid = paid_proj
        self.organic = organic_proj
    
    def run(self):
        paid_results = self.paid.run_projection()
        organic_results = self.organic.run_projection()

        total_revenue = paid_results["total_revenue"] + organic_results["total_organic"]
        total_customers = paid_results["total_customers"] + organic_results["total_combined"]
        blended_cac = paid_results["total_spend"] / total_customers  # organic spend = 0 or content cost
        
        return {
            "paid": paid_results,
            "organic": organic_results,
            "total_revenue": total_revenue,
            "total_customers": total_customers,
            "blended_cac": blended_cac
        }
    

if __name__ == "__main__":
    # Example usage
    monthly_spend = {1: {"meta": 2000, "search": 3000, "pmax": 1500}}
    channel_mode = {"meta": "lead", "search": "direct", "pmax": "direct"}  # channel type
    roas = {"search": 3.0, "pmax": 2.5}   # for direct-revenue channels
    cpl = {"meta": 4}                    # for lead-gen channels
    paid_projection = PaidMarketingProjection(monthly_spend, channel_mode, roas, cpl, aov=60.0)

    paid_revenue_by_month = {1: sum(monthly_spend[1].values())}
    organic_projection = OrganicProjection(paid_revenue_by_month, organic_lift_pct=0.2)
    
    combined_projection = CombinedProjection(paid_projection, organic_projection)
    results = combined_projection.run()

    print("Combined Projection Results")
    print("==========================================")
    print("Paid Marketing Results:")
    for month, data in results['paid']['monthly'].items():
        print(f"Month {month}: Total Revenue: ${data['total_revenue']:,.2f}, Customers: {data['customers']}")
            
    print("Organic Projection Results:")
    for month, data in results['organic']['monthly'].items():
        print(f"Month {month}: Organic Revenue: ${data['organic_revenue']:,.2f}, Total Revenue: ${data['total_revenue']:,.2f}")
            
    print(f"Total Revenue: ${results['total_revenue']:,.2f}")
    print(f"Total Customers: {results['total_customers']}")
    print(f"Blended CAC: ${results['blended_cac']:,.2f}")
