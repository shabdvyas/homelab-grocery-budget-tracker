"""Homelab Grocery Budget Tracker - category budgets and month-end projection."""
from collections import defaultdict
from dataclasses import dataclass

@dataclass
class Purchase:
    day: int; item: str; category: str; amount: float

BUDGETS = {"Staples":4000,"Vegetables":2500,"Dairy":1800,"Snacks":1200,"Household":1500}

def analyse(purchases, day_of_month=18, days_in_month=30):
    by_cat, by_item = defaultdict(float), defaultdict(float)
    for p in purchases:
        by_cat[p.category]+=p.amount; by_item[p.item]+=p.amount
    total=sum(by_cat.values()); budget=sum(BUDGETS.values())
    projected=total/day_of_month*days_in_month if day_of_month else total
    return by_cat,by_item,total,budget,projected

def main():
    data=[(2,"Atta 10kg","Staples",520),(2,"Rice 5kg","Staples",340),(3,"Milk","Dairy",420),
          (5,"Vegetables","Vegetables",610),(7,"Paneer","Dairy",280),(8,"Snacks","Snacks",450),
          (10,"Dal & spices","Staples",690),(12,"Vegetables","Vegetables",540),
          (14,"Detergent","Household",380),(15,"Milk","Dairy",420),(16,"Fruits","Vegetables",480),
          (17,"Biscuits & chips","Snacks",390),(18,"Oil 2L","Staples",360)]
    purchases=[Purchase(*d) for d in data]
    by_cat,by_item,total,budget,projected=analyse(purchases)
    print("=== Grocery Budget Tracker (day 18 of 30) ===")
    for cat,limit in BUDGETS.items():
        spent=by_cat.get(cat,0); pct=spent/limit*100
        bar="#"*int(pct//5)+"-"*(20-int(pct//5))
        flag="  <-- OVER PACE" if pct>60 else ""
        print(f"{cat:<12} Rs {spent:6,.0f} / Rs {limit:,}  [{bar}] {pct:.0f}%{flag}")
    print(f"\nSpent so far : Rs {total:,.0f} of Rs {budget:,} ({total/budget*100:.1f}%)")
    print(f"Daily average: Rs {total/18:,.0f}")
    print(f"Projected month-end: Rs {projected:,.0f} "
          f"({'within budget' if projected<=budget else 'OVER by Rs {:,.0f}'.format(projected-budget)})")
    print(f"Safe spend for remaining 12 days: Rs {(budget-total)/12:,.0f}/day")
    print("Top items:", ", ".join(f"{k} Rs{v:,.0f}" for k,v in sorted(by_item.items(),key=lambda x:-x[1])[:3]))

if __name__ == "__main__":
    main()
