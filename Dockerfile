FROM apache/hadoop:3.4.1 AS hadoop
USER root
RUN cp -a "$(cd "$(dirname "$(command -v hadoop)")/.." && pwd -P)" /distribution

FROM eclipse-temurin:11-jre-jammy AS jre
FROM python:3.11-slim-bookworm
ENV JAVA_HOME=/opt/java/openjdk HADOOP_HOME=/opt/hadoop
ENV PATH="/opt/java/openjdk/bin:/opt/hadoop/bin:${PATH}"
COPY --from=jre /opt/java/openjdk /opt/java/openjdk
COPY --from=hadoop /distribution /opt/hadoop
WORKDIR /work
COPY demo.py streaming.sh ./
COPY s1/ s1/
COPY s2/ s2/
COPY s3/ s3/
RUN useradd -m hadoop && chown hadoop /work && hadoop version
USER hadoop
ENTRYPOINT ["bash", "streaming.sh"]
