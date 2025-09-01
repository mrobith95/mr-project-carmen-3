import pandas as pd

def explore_cost(budget_data: pd.DataFrame, engage: pd.DataFrame):

    ## compute total budget spent
    total_budget = budget_data.groupby('campaign_id')['budget'].agg('sum')

    ## merge with engagement data
    engage = engage.merge(total_budget, on='campaign_id', how='left')

    ## compute CPL: budget per leads, leads here is engagement
    engage['CPL'] = engage['budget']/engage['Engagement']

    ## compute CAC: budget / customer. where customer is Engagement * Conversion rate
    engage['CAC'] = engage['budget']/(engage['Engagement']*engage['Conv. Rate'])

    ## drop unused columns
    engage = engage.drop(['Engagement', 'CTR', 'Conv. Rate', 'Revenue'], axis=1)

    return engage