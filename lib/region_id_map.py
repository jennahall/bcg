import pandas as pd
from pathlib import Path
file_path = Path(__file__).parent.parent / "k_cities_region_id.xlsx"


region_id_df = pd.read_excel(file_path, index_col=0)
region_id_df = region_id_df[['city_state_abb', 'region_id']]
region_id_dict = region_id_df.set_index('city_state_abb')['region_id'].to_dict()


def assign_rid_num(city_state_abb):
    if city_state_abb not in region_id_dict:
        return ''
    else:
        rid_num = region_id_dict[city_state_abb]
        return 'RID:' + str(rid_num)




