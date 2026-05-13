import pandas as pd

print("=== Professional DCF Valuation Model ===\n")

revenue          = float(input("Enter Current Revenue ($M)           : "))
growth_rate      = float(input("Enter Base Growth Rate               : "))
ebitda_margin    = float(input("Enter EBITDA Margin                  : "))
tax_rate         = float(input("Enter Tax Rate                       : "))
capex_percent    = float(input("Enter Capex % of Revenue             : "))
wacc             = float(input("Enter WACC                           : "))
terminal_growth  = float(input("Enter Terminal Growth                : "))
years            = int(input("Enter Projection Years               : "))
net_debt         = float(input("Enter Net Debt ($M)                  : "))
shares           = float(input("Enter Shares Outstanding (M)         : "))

print("\n=== Base Case Projections ===")

rev = revenue
fcf_list = []

for year in range(1, years + 1):
    rev *= (1 + growth_rate)
    ebitda = rev * ebitda_margin
    capex = rev * capex_percent
    fcf = ebitda * (1 - tax_rate) - capex
    fcf_list.append(fcf)
    
    print(f"Year {year}: Revenue ${rev/1000:.1f}B | FCF ${fcf/1000:.1f}B")

terminal_value = fcf_list[-1] * (1 + terminal_growth) / (wacc - terminal_growth)
pv_fcf = sum(fcf / (1 + wacc)**(i+1) for i, fcf in enumerate(fcf_list))
enterprise_value = pv_fcf + terminal_value / (1 + wacc)**years
equity_value = enterprise_value - net_debt
per_share_value = equity_value / shares

print(f"\nEnterprise Value : ${enterprise_value/1000:.1f} Billion")
print(f"Equity Value     : ${equity_value/1000:.1f} Billion")
print(f"Per Share Value  : ${per_share_value:.2f}")

print("\n=== Sensitivity Analysis (Price per Share) ===")

growth_rates = [0.25, 0.30, 0.35, 0.40]
wacc_rates   = [0.09, 0.10, 0.105, 0.11, 0.12]

sensitivity = []
for g in growth_rates:
    row = []
    for w in wacc_rates:
        rev = revenue
        fcfs = []
        for _ in range(years):
            rev *= (1 + g)
            ebitda = rev * ebitda_margin
            capex = rev * capex_percent
            fcfs.append(ebitda * (1 - tax_rate) - capex)
        
        tv = fcfs[-1] * (1 + terminal_growth) / (w - terminal_growth)
        pv = sum(f / (1 + w)**(i+1) for i, f in enumerate(fcfs))
        ev = pv + tv / (1 + w)**years
        per_share = (ev - net_debt) / shares
        row.append(round(per_share, 2))
    sensitivity.append(row)

sens_df = pd.DataFrame(sensitivity,
                       index=[f"Growth {int(g*100)}%" for g in growth_rates],
                       columns=[f"WACC {int(w*100)}%" for w in wacc_rates])

print(sens_df)

with pd.ExcelWriter("DCF_Valuation_Report.xlsx") as writer:
    sens_df.to_excel(writer, sheet_name="Sensitivity")

print("\n✅ Excel Report Saved Successfully!")