import pandas as pd

def explore_data(all_data:pd.DataFrame):
    # print(budget_data)

    ## we assume that engagement counted as impressions, the number of times a campaign are seen
    ## so Click thru rate is the number of campaign clicks / campaign are seen
    ## conversion rate is counted by number of chckouts / campaign are seen
    ## revenue is straightforward
    kolom_penting = ['user_id', 'is_click', 'is_checkout', 'revenue']
    aggregasi = {'user_id': 'count', 'is_click':'sum', 'is_checkout':'sum', 'revenue':'sum'}

    ##grouping data
    engage = all_data.groupby('campaign_id')[kolom_penting].agg(aggregasi) ## how many times a campaign are seen
    engage['CTR'] = engage['is_click']/engage['user_id']
    engage['Conv. Rate'] = engage['is_checkout']/engage['user_id']

    ## drop data, rearrange, renaming
    engage = engage.drop(['is_click', 'is_checkout'], axis=1)
    engage = engage[['user_id', 'CTR', 'Conv. Rate', 'revenue']]
    engage = engage.rename({'user_id': 'Engagement', 'revenue':'Revenue'}, axis=1)
    engage = engage.reset_index()

    return engage