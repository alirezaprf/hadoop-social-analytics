FROM apache/hadoop:3.4.1
USER root
WORKDIR /work
COPY demo.py streaming.sh ./
COPY s1/ s1/
COPY s2/ s2/
COPY s3/ s3/
RUN chown hadoop /work && python3 --version && hadoop version
USER hadoop
ENTRYPOINT ["bash", "streaming.sh"]
