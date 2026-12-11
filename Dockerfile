FROM debian:bookworm-slim

ENV PATH="/usr/games:${PATH}"

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    bash \
    fortune-mod \
    fortunes-min \
    cowsay \
    netcat-openbsd \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --system --uid 10001 --create-home --home-dir /app --shell /usr/sbin/nologin wisecow

WORKDIR /app

COPY --chown=10001:10001 app/wisecow.sh /app/wisecow.sh

RUN chmod 0755 /app/wisecow.sh && chown 10001:10001 /app

USER 10001:10001

EXPOSE 4499

CMD ["/app/wisecow.sh"]
