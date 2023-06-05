import sys
import csv
from io import StringIO

created_at,tweet_id,tweet,likes,retweet_count,source,user_id,user_name,user_screen_name,user_description,user_join_date,user_followers_count,user_location,lat,long,city,country,continent,state,state_code,collected_at = range(21)

for line in sys.stdin:
    line = line.strip()

    data = csv.reader(StringIO(line))

    data = [i for i in data][0]
    if data[0][0] =='c':continue #First line ignore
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



    if biden and trump:
        print("both" , int(float(data[likes])) , int(float(data[retweet_count])) , *platform )
    elif biden:
        print("biden" , int(float(data[likes])) , int(float(data[retweet_count])) , *platform )

    elif trump:
        print("trump" , int(float(data[likes])) , int(float(data[retweet_count])) , *platform )
