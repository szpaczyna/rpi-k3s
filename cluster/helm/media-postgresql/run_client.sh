#!/bin/bash
POSTGRES_PASSWORD=$(kubectl get secret --namespace media media-postgresql -o jsonpath="{.data.POSTGRES_PASSWORD}" | base64 --decode)
export POSTGRES_PASSWORD
kubectl run media-postgresql-client \
    --rm --tty -i \
    --restart='Never' \
    --namespace media \
    --image docker.io/postgres:17.12 \
    --env="PGPASSWORD=$POSTGRES_PASSWORD" \
    --command -- psql \
    --host media-postgresql \
    --username postgres \
    --port 5432
