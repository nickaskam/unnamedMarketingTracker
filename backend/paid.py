# Marketing Analytics Budgeting Application Projections

class PaidMarketingProjection:
    def __init__(self, monthly_spend: dict, channel_mode: dict, roas: dict, cpl: dict, aov: float = 50.0) -> None:
        """
        monthly_spend: {1: {"meta": 2000, "search": 3000}, 2: {...}, ...}
        channel_mode: {"meta": "lead", "search": "direct"}  # channel type
        roas: {"search": 3.0, "pmax": 2.5}   # for direct-revenue channels
        cpl: {"meta": 50}                    # for lead-gen channels
        """
        self.monthly_spend = monthly_spend
        self.channel_mode = channel_mode
        self.roas = roas
        self.cpl = cpl
        self.aov = aov
        self.monthly_data = {m: {} for m in monthly_spend}

    def project(self) -> dict:
        for month, spend in self.monthly_spend.items():
            revenue_by_channel = {}
            leads_by_channel = {}
            customers_by_channel = {}

            for ch, amt in spend.items():
                if self.channel_mode.get(ch) == "direct":
                    revenue = amt * self.roas.get(ch, 3.0)
                    revenue_by_channel[ch] = revenue
                    customers_by_channel[ch] = revenue / self.aov
                elif self.channel_mode.get(ch) == "lead":
                    leads = amt / self.cpl.get(ch, 100)
                    leads_by_channel[ch] = leads
                    revenue_by_channel[ch] = leads * self.aov * .02  # assuming 2% conversion rate
                else:
                    revenue_by_channel[ch] = 0
                    leads_by_channel[ch] = 0

            self.monthly_data[month] = {
                "spend": spend,
                "revenue_by_channel": revenue_by_channel,
                "leads_by_channel": leads_by_channel,
                "total_revenue": sum(revenue_by_channel.values()),
                "customers": sum(customers_by_channel.values())
            }

    def run_projection(self) -> dict:
        self.project()
        total_spend = sum(sum(ch_spend for ch_spend in month_data["spend"].values())
                          for month_data in self.monthly_data.values())
        total_revenue = sum(data["total_revenue"] for data in self.monthly_data.values())
        total_customers = sum(data["customers"] for data in self.monthly_data.values())
        total_leads = sum(sum(data["leads_by_channel"].values()) for data in self.monthly_data.values())

        return {
            "monthly": self.monthly_data,
            "total_spend": total_spend,
            "total_revenue": total_revenue,
            "total_customers": total_customers,
            "total_leads": total_leads
        }
    
if __name__ == "__main__":
    # Example usage
    monthly_spend = {1: {"meta": 2000, "search": 3000, "pmax": 1500}}
    channel_mode = {"meta": "lead", "search": "direct", "pmax": "direct"}  # channel type
    roas = {"search": 3.0, "pmax": 2.5}   # for direct-revenue channels
    cpl = {"meta": 4}                    # for lead-gen channels
    paid_projection = PaidMarketingProjection(monthly_spend, channel_mode, roas, cpl, aov=60.0)
    results = paid_projection.run_projection()
    print("Marketing Analytics Budgeting Application Projections")
    print("==========================================")
    print("Spend by Channel:")
    for month, spend in monthly_spend.items():
        for channel, amount in spend.items():
            print(f"Month {month} - {channel.capitalize()}: ${amount:,.2f}")
    print(f"Total Spend: ${results['total_spend']:,.2f}") 
    print("Projection Results:")
    for month, data in results['monthly'].items():
        for channel, revenue in data['revenue_by_channel'].items():
            print(f"Month {month} - {channel.capitalize()}: ${revenue:,.2f}")
    print(f"Total Revenue: ${results['total_revenue']:,.2f}")
    print(f"Estimated Customers: {results['total_customers']:,.0f}")
