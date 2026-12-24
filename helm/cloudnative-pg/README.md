# CloudNativePG

Installs the [CloudNativePG](https://cloudnative-pg.io/) operator, which creates and runs PostgreSQL databases in the cluster. Install it once per cluster.
It brings no database: you create one as a `Cluster` object.

## What must exist first
Nothing for the operator. Your databases need a storage class.

## Delete it
Delete everything that uses it first. Databases that still exist keep running, but nothing repairs them, switches them over or backs them up any more.

**These stay in the cluster:**
- the operator's 11 resource definitions, and with them your databases and backups
