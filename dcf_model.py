import pandas as pd

def main():
    print("=== Professional DCF Valuation Model ===\n")
    
    # Inputs
    revenue = float(input("Enter Current Revenue ($M): ") or 1000)
    growth_rate = float(input("Enter Growth Rate: ") or 0.08)
    ebitda_margin = float(input("Enter EBITDA Margin: ") or 0.25)
    tax_rate = float(input("Enter Tax Rate: ") or 0.25)
    capex_percent = float(input("Enter Capex % of Revenue: ") or 0.05)
    wacc = float(input("Enter WACC: ") or 0.10)
    terminal_growth = float(input("Enter Terminal Growth: ") or 0.03)
    years = int(input("Enter Projection Years: ") or 5)
    net_debt = float(input("Enter Net Debt ($M): ") or 200)
    shares = float(input("Enter Shares Outstanding (M): ") or 50)

    fcf_list = []
    data = []

    print("\n=== DCF Projections ===")
    
    for year in range(1, years + 1):
        revenue *= (1 + growth_rate)
        ebitda = revenue * ebitda_margin
        capex = revenue * capex_percent
        fcf = ebitda * (1 - tax_rate) - capex
        fcf_list.append(fcf)
        
        data.append([year, round(revenue,1), round(ebitda,1), round(capex,1), round(fcf,1)])
        print(f"Year {year}: Revenue ${revenue:.1f}M | FCF ${fcf:.1f}M")

    # Valuation
    terminal_value = fcf_list[-1] * (1 + terminal_growth) / (wacc - terminal_growth)
    pv_fcf = sum(fcf / (1 + wacc)**(i+1) for i, fcf in enumerate(fcf_list))
    pv_terminal = terminal_value / (1 + wacc)**years
    
    enterprise_value = pv_fcf + pv_terminal
    equity_value = enterprise_value - net_debt
    per_share = equity_value / shares

    print(f"\nEnterprise Value       : ${enterprise_value:.1f}M")
    print(f"Equity Value           : ${equity_value:.1f}M")
    print(f"Intrinsic Value/Share  : ${per_share:.2f}")

    # Export to Excel
    df = pd.DataFrame(data, columns=["Year", "Revenue", "EBITDA", "Capex", "FCF"])
    summary = pd.DataFrame({
        "Metric": ["Enterprise Value ($M)", "Equity Value ($M)", "Per Share Value ($)"],
        "Value": [round(enterprise_value,1), round(equity_value,1), round(per_share,2)]
    })

    with pd.ExcelWriter("DCF_Valuation_Report.xlsx") as writer:
        df.to_excel(writer, sheet_name="Projections", index=False)
        summary.to_excel(writer, sheet_name="Summary", index=False)

    print("\n✅ DCF_Valuation_Report.xlsx saved successfully!")

if __name__ == "__main__":
    main()