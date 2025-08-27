import pandas as pd

def load_data(budget_iklan, hasil_iklan, cekout):
    df_budget = pd.read_csv(budget_iklan, parse_dates=['date'])
    df_budget = df_budget.rename({'date': 'date_budget'}, axis=1)
    ## df_budget datanya budget harian per campaign

    df_hasil = pd.read_csv(hasil_iklan, parse_dates=['date'])
    df_hasil = df_hasil.rename({'date': 'date_interact'}, axis=1)
    ## df_hasil adalah data interaksi antara campaign dan user: meliputi tanggal, apakah iklan diklik, dan checkout

    df_cekout = pd.read_csv(cekout, parse_dates=['date'])
    df_cekout = df_cekout.rename({'date': 'date_checkout'}, axis=1)
    ## df_cekout berisi data cekout, meliputi tanggal, banyak unit, harga satuan, dan kondisi cekout berhasil

    ## merge
    data = df_hasil.merge(df_cekout, on='checkout_id', how='left')
    # data = data.merge(df_budget, on='campaign_id', how='left')

    return df_budget, data