from load_data import *
from repair_data import *

## pertama-tana, load data
budget_data, all_data = load_data('campaign_budget.csv',
                     'campaign_result.csv',
                     'product_checkout.csv')
## budget data berisi biaya tiap campaign tiap bulan
## all_data berisi data campaign beserta hasil checkoutnya

## perbaiki data campaign
all_data = repair_data(all_data)

print(all_data)