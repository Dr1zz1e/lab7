FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml pdm.lock README.md ./
COPY src/ ./src/
ARG BUILD_CA_B64
RUN set -eu; \
    if [ -n "${BUILD_CA_B64:-}" ]; then \
      cat /etc/ssl/certs/ca-certificates.crt > /tmp/build-ca.pem; \
      printf '%s' "$BUILD_CA_B64" | base64 -d >> /tmp/build-ca.pem; \
      export PIP_CERT=/tmp/build-ca.pem SSL_CERT_FILE=/tmp/build-ca.pem PDM_PYPI_CA_CERTS=/tmp/build-ca.pem; \
    fi; \
    pip install --no-cache-dir pdm; \
    pdm install --prod --frozen-lockfile; \
    rm -f /tmp/build-ca.pem
EXPOSE 8080
ENTRYPOINT ["/app/.venv/bin/python", "-m", "user_backend"]
