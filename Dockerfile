# Builds the Catala rules into the Python engine, then runs the FastAPI demo.
#
#   docker build -t sewp-as-code .
#   docker run --rm -p 8000:8000 sewp-as-code     # open http://localhost:8000

# Stage 1: compile, test, and vendor the engine. Catala publishes its prebuilt .deb for amd64
# only, so this stage runs as amd64 (emulated on Apple Silicon). Override CATALA_DEB_URL to use
# another build (research R1).
FROM --platform=linux/amd64 debian:trixie AS engine
ARG CATALA_DEB_URL=https://github.com/CatalaLang/catala/releases/download/nightly/catala_1.2.0+git20260822r08832f46b_amd64.deb
ADD ${CATALA_DEB_URL} /tmp/catala.deb
RUN apt-get update -qq \
    && apt-get install -y -qq --no-install-recommends /tmp/catala.deb \
    && rm -rf /var/lib/apt/lists/* /tmp/catala.deb
WORKDIR /work
COPY clerk.toml ./
COPY scripts/build_engine.sh scripts/
COPY src/catala src/catala
COPY tests/catala tests/catala
RUN clerk test && CLERK=clerk ./scripts/build_engine.sh

# Stage 2: the demo app. Pure Python, so it runs natively on any architecture.
FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml README.md LICENSE ./
COPY src/sewp_compliance src/sewp_compliance
COPY --from=engine /work/src/sewp_compliance/_engine src/sewp_compliance/_engine
RUN pip install --no-cache-dir ".[demo]"
EXPOSE 8000
USER nobody
CMD ["uvicorn", "sewp_compliance.app:app", "--host", "0.0.0.0", "--port", "8000"]
