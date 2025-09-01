from load_data import *
from repair_data import *
from explore_data import *
from explore_cost import *

## pertama-tana, load data
budget_data, all_data = load_data('campaign_budget.csv',
                     'campaign_result.csv',
                     'product_checkout.csv')
## budget data berisi biaya tiap campaign tiap bulan
## all_data berisi data campaign beserta hasil checkoutnya

## perbaiki data campaign
all_data = repair_data(all_data)

## explore data
engage = explore_data(all_data)
print(engage)

## explore campaign cost
cost_data = explore_cost(budget_data, engage)
print(cost_data)