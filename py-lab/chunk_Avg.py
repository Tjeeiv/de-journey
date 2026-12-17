import pandas as pd

def chunked_average(path, chunk_size):
    total=None

    for chunks in pd.read_csv(path , chunksize= chunk_size):

         grouped = chunks.groupby("test_name")["result_value"].agg(['sum','count'])

         if total is None:
              total = grouped
         else :
              total =total.add(grouped ,fill_value= 0) 

    if total is None:
        return {}

    return (total['sum'] / total['count']).to_dict()     
        