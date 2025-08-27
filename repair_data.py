import pandas as pd
import numpy as np

def repair_data(data: pd.DataFrame):
    ## drop duplikat
    data = data.drop_duplicates()

    # ## temuan: ada user yang tidak klik iklan, namun data checkout terdeteksi
    # ## tindakan: jika tanggal checkout lebih dulu, maka hapus
    # ##           sebaliknya, jika cekout, maka anggap convert
    anomali_1 = data[(data['is_click']==0.0) & (~pd.isna(data['date_checkout'])) & ((data['date_checkout'] < data['date_interact']))]
    id_anomali = anomali_1.index
    data = data.drop(id_anomali)
    data['is_click'] = data['is_click'].fillna(0.0)
    data['is_click'] = data['is_click'].astype(int)

    # # perbaikan kolom is_checkout
    # ## pengecekan "jika checkout sukses harusnya ada jumlah barang terdetek"
    anomali_2 = data[(data['is_checkout']==1.0) & (data['qty']==0.0)]
    id_anomalo = anomali_2.index
    data = data.drop(id_anomalo)
    data['is_checkout'] = data['is_checkout'].fillna(0.0)
    data['is_checkout'] = data['is_checkout'].astype(int)

    # ## temuan: qty negatif, difilter saja lalu casting
    anomali_3 = data[(data['qty']<0.0)]
    data = data.drop(anomali_3.index)
    data['qty'] = data['qty'].fillna(0)
    data['qty'] = data['qty'].astype(int)

    # ## perbaikan unit price: mengubah format jadi float
    def modif_teks(val):
        if type(val)==str:
            val = val.replace('Rp', '')
            val = val.replace('.', '')
            return val
        else:
            return np.nan
        
    data['unit_price'] = data['unit_price'].apply(modif_teks)
    data['unit_price'] = data['unit_price'].fillna('0')
    data['unit_price'] = data['unit_price'].astype(float)

    ## new column: revenue
    data['revenue'] = data['is_checkout']*data['qty']*data['unit_price']

    return data