from shlex import join
from wsgiref.util import request_uri

import pandas as pd
pd.set_option('display.max_columns', None)
pd.set_option('display.expand_frame_repr', False)

url = pd.read_json("https://jsonplaceholder.typicode.com/users")
url_normalizado =pd.json_normalize(url["address"])
print(url_normalizado)
url_normalizado2 = pd.json_normalize(url["company"])
print(url_normalizado2)

## ambas colunas normalizadas


