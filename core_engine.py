
def calculate_tax(annual_income):
    if annual_income <= 600000:
        return 0
    elif annual_income <= 1200000:
        return 0 + 0.025 * (annual_income - 600000)
    elif annual_income <= 1800000:
        return 15000 + 0.125 * (annual_income - 1200000)
    elif annual_income <= 2500000:
        return 90000 + 0.20 * (annual_income - 1800000)
    elif annual_income <= 3500000:
        return 230000 + 0.25 * (annual_income - 2500000)
    elif annual_income <= 5000000:
        return 480000 + 0.30 * (annual_income - 3500000)
    else:
        return 930000 + 0.35 * (annual_income - 5000000)

def get_tax_summary(annual_income):
    tax = calculate_tax(annual_income)
    net_income = annual_income - tax
    effective_tax_rate = (tax / annual_income * 100) if annual_income > 0 else 0
    return {
        "annual_income": annual_income,
        "tax": round(tax, 2),
        "net_income": round(net_income, 2),
        "effective_tax_rate": round(effective_tax_rate, 2)
    }

def tax_efficiency_score(annual_income, net_income):
    if annual_income == 0: # Avoid division by zero
        return 0.0
    return (net_income / annual_income) * 100

def get_intelligent_insight(income):
    tax = calculate_tax(income)
    net_income = income - tax
    efficiency_score = tax_efficiency_score(income, net_income)

    insights = []

    if income == 0:
        insights.append("Zero income, no tax implications.")
    elif tax == 0:
        insights.append("You are in a zero tax bracket. No tax liability.")
    elif efficiency_score > 90:
        insights.append("Excellent tax efficiency! Your net income is high relative to your gross income.")
    elif efficiency_score > 75:
        insights.append("Good tax efficiency. Consider reviewing for further minor optimizations.")
    else:
        insights.append("Your tax efficiency could be improved. Explore tax-saving investments or deductions.")

    # Check for proximity to next tax slab
    if income < 600000 and (600000 - income) <= 50000: # within 50k of 0% slab limit
        insights.append(f"You are close to the next tax slab (PKR 600,000) where tax will apply. Currently 0%.")
    elif income < 1200000 and (1200000 - income) <= 50000: # within 50k of 2.5% slab limit
        insights.append(f"You are approaching the PKR 1,200,000 threshold. Crossing it will incur a 12.5% tax on the next bracket.")
    elif income < 1800000 and (1800000 - income) <= 50000: # within 50k of 12.5% slab limit
        insights.append(f"You are approaching the PKR 1,800,000 threshold. Crossing it will incur a 20% tax on the next bracket.")

    # General advice based on tax rate
    if tax / income > 0.15: # if effective tax rate is > 15%
        insights.append("Your effective tax rate is becoming significant. Professional tax planning might be beneficial.")

    return {
        "income": round(income, 2),
        "tax": round(tax, 2),
        "net_income": round(net_income, 2),
        "efficiency": round(efficiency_score, 2),
        "insights": insights
    }

def intelligent_compare(income_a, income_b):
    summary_a = get_intelligent_insight(income_a)
    summary_b = get_intelligent_insight(income_b)

    tax_a = summary_a['tax']
    net_income_a = summary_a['net_income']

    tax_b = summary_b['tax']
    net_income_b = summary_b['net_income']

    decision = ""
    if net_income_a > net_income_b:
        decision = "Scenario A yields a higher net income after tax. It is the better option."
    elif net_income_b > net_income_a:
        decision = "Scenario B yields a higher net income after tax. It is the better option."
    else:
        decision = "Both scenarios yield the same net income after tax."

    return {
        "scenario_a": {
            "income": income_a,
            "tax": tax_a,
            "net_income": net_income_a,
            "efficiency_score": summary_a['efficiency'],
            "insights": summary_a['insights']
        },
        "scenario_b": {
            "income": income_b,
            "tax": tax_b,
            "net_income": net_income_b,
            "efficiency_score": summary_b['efficiency'],
            "insights": summary_b['insights']
        },
        "decision": decision
    }
