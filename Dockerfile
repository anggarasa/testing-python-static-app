FROM python:3.13-alpine AS builder
WORKDIR /src
COPY content.json build.py ./
RUN python3 build.py /app/out

FROM alpine:3.21
COPY --from=builder /app/out /app/out
