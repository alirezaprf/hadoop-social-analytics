# Hadoop Social Analytics

**Why does New York have three matching records in one report and two in another?** These three Python MapReduce jobs analyze the same eight fictional posts using different fields. One New York row has a state label but no coordinates.

<p>
  <img src="docs/icons/python.svg" width="19" height="19" alt=""> Python &nbsp;&nbsp;
  <img src="docs/icons/apachehadoop.svg" width="19" height="19" alt=""> Hadoop Streaming &nbsp;&nbsp;
  <img src="docs/icons/docker.svg" width="19" height="19" alt=""> Docker &nbsp;&nbsp;
  <img src="docs/icons/githubactions.svg" width="19" height="19" alt=""> GitHub Actions
</p>

![Daytime records in the sample. California has two matches in both reports and New York has three by label and two by coordinates.](docs/counts.svg)

[Design notes](docs/design.md) · [Test cases](test_jobs.py) · [Hadoop verification](https://github.com/alirezaprf/hadoop-social-analytics/actions/workflows/checks.yml)

## Run the sample

Python 3.11 and its standard library are enough for the local runner.

```sh
python demo.py
python -m unittest -v
python chart.py
```

The [runner](demo.py) generates CSV records in memory, sends them through each mapper, sorts the emitted rows by key and pipes them to the reducer. [The chart](chart.py) uses the reducer totals directly.

To exercise the same Python files with **Apache Hadoop 3.4.1** and two reduce tasks per job, run the container.

```sh
docker build -t social-analytics .
docker run --rm social-analytics
```

[The Streaming check](streaming.sh) runs Hadoop in local mode, merges each job's output partitions and compares them with the Python output. A difference fails the check. No external dataset, HDFS service or cloud account is required.

## What the jobs measure

| Job | Grouping key | Output |
| --- | --- | --- |
| [1 · Engagement](s1/map1.py) | Both names, Biden only or Trump only | Likes, retweets and counts by web, iPhone and Android client |
| [2 · State labels](s2/map2.py) | State field for New York, California, Texas or Florida | Shares of the three mention groups and the number of matching rows |
| [3 · Coordinates](s3/map3.py) | New York or California coordinate box | The same shares for rows inside the box |

Jobs 2 and 3 include timestamps from 09:00 through 17:59, using the hour as supplied. The geographic boxes approximate regions. Texas appears only in the label report because Job 3 has no Texas box.

```mermaid
flowchart LR
    A["8 generated rows"] --> B["Platform filter"]
    A --> C["Daytime mentions"]
    B --> D["Job 1 · 7 rows"]
    C --> E["Job 2 · 6 rows by label"]
    C --> F["Job 3 · 4 rows by coordinates"]
    classDef output fill:#e0f4ee,stroke:#278579,color:#11473e
    class D,E,F output
```

The New York state report contains one post mentioning both names and two mentioning Biden alone. The coordinate report loses one of those two, changing the shares from one-third and two-thirds to one-half each. These counts describe the synthetic fixture only. Keyword matches say nothing about political support.

## Project history

I wrote the three mapper and reducer pairs for the **Cloud Computing course at Amirkabir University of Technology**. The first commit reconstructs the six Python files using their **June 6, 2023** archive timestamps.

The December 2026 edition adds explicit tab-separated keys, malformed-row handling, empty-input checks, synthetic fixtures, a chart and Docker verification. The original course dataset, reports and other students' work are excluded.

[MIT license](LICENSE) · [Icon credits](docs/icons/README.md)
