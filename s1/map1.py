import sys
import csv
from io import StringIO

created_at,tweet_id,tweet,likes,retweet_count,source,user_id,user_name,user_screen_name,user_description,user_join_date,user_followers_count,user_location,lat,long,city,country,continent,state,state_code,collected_at = range(21)

for line in sys.stdin:
    try:
        data = next(csv.reader(StringIO(line), strict=True))
    except (csv.Error, StopIteration):
        continue
    if len(data) != 21 or data[created_at] == 'created_at':
        continue
    tweet_txt = data[tweet].lower()
    biden = "biden" in tweet_txt
    trump = "trump" in tweet_txt

    platform = [0,0,0]

    if data[source] == "Twitter Web App":
        platform[0] +=1
    elif data[source] == "Twitter for iPhone":
        platform[1] +=1
    elif data[source] == "Twitter for Android":
        platform[2] +=1
    else:
        continue

    try:
        engagement = [int(float(data[likes])), int(float(data[retweet_count]))]
    except (ValueError, OverflowError):
        continue
    if biden and trump:
        print("both", *engagement, *platform, sep='\t')
    elif biden:
        print("biden", *engagement, *platform, sep='\t')

    elif trump:
        print("trump", *engagement, *platform, sep='\t')
