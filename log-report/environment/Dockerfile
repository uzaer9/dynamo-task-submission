# NOTE: digest below was the published library/python:3.13-slim-bookworm
# manifest digest at time of writing. Multi-arch base-image digests get
# rotated on every Debian point-release rebuild, so re-verify before you
# build/commit:
#   docker buildx imagetools inspect python:3.13-slim-bookworm
# and update this line if it no longer matches.
FROM python:3.13-slim-bookworm@sha256:04c9b1355fa963b19f1caa66e1209350ec1fee0dbe2f7bc58e1877eb035b96aa

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log