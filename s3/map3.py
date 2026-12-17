import sys
import csv
from io import StringIO
from datetime import datetime as dt

created_at,tweet_id,tweet,likes,retweet_count,source,user_id,user_name,user_screen_name,user_description,user_join_date,user_followers_count,user_location,lat,long,city,country,continent,state,state_code,collected_at = range(21)

for line in sys.stdin:
    try:
        data = next(csv.reader(StringIO(line), strict=True))
    except (csv.Error, StopIteration):
        continue
    if len(data) != 21 or data[created_at] == 'created_at':
        continue

    try:
        time = dt.strptime(data[created_at], '%Y-%m-%d %H:%M:%S')
    except ValueError:
        continue

    if not (9 <= time.hour <= 17):
        continue

    tweet_txt = data[tweet].lower()
    biden = "biden" in tweet_txt
    trump = "trump" in tweet_txt

    counts = [0,0,0]

    if biden and trump:
        counts[0] += 1
    elif biden:
        counts[1] += 1
    elif trump:
        counts[2] += 1
    else:
        continue

    lati = data[lat]
    longi = (data[long])

    try:
        lati=float(lati)
    except ValueError:
        continue

    try:
        longi=float(longi)
    except ValueError:
        continue

    if (-79.7624 < longi < -71.7517) and ( 40.4772 < lati < 45.0153):
        print("New York" , *counts ,sep='\t')

    if ( -124.6509 < longi < -114.1315 ) and ( 32.5121 < lati < 42.0126):
        print("California" , *counts , sep='\t')
