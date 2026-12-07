from services.sales import get_top_categories
from services.orders import get_cancellation_by_fulfilment

print("TOP CATEGORIES")
print(get_top_categories(5).to_string(index=False))
print()
print("CANCELLATIONS")
print(get_cancellation_by_fulfilment().to_string(index=False))