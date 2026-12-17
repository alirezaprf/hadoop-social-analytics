#!/usr/bin/env bash
# A real Hadoop Streaming shuffle with two reducers in local mode.
set -euo pipefail
tmp=$(mktemp -d)
jar=$(find "$HADOOP_HOME/share/hadoop/tools/lib" -name 'hadoop-streaming-*.jar' -print -quit)
test -n "$jar"
python3 demo.py --input > "$tmp/input.csv"
for i in 1 2 3; do
  hadoop jar "$jar" \
    -D mapreduce.framework.name=local -D fs.defaultFS=file:/// \
    -D mapreduce.job.reduces=2 \
    -files "$PWD/s$i/map$i.py,$PWD/s$i/red$i.py" \
    -input "$tmp/input.csv" -output "$tmp/result$i" \
    -mapper "python3 map$i.py" -reducer "python3 red$i.py"
  LC_ALL=C sort "$tmp/result$i"/part-* > "$tmp/actual"
  python3 -c "from demo import run, sample; print(run($i, sample()), end='')" > "$tmp/expected"
  diff -u "$tmp/expected" "$tmp/actual"
  echo "Job $i matched the Python runner"
  cat "$tmp/actual"
done
