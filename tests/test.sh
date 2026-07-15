#!/bin/bash
set -e

mkdir -p /logs/verifier

if pytest -q /tests/test_outputs.py; then
    echo 1 > /logs/verifier/reward.txt

    cat > /logs/verifier/ctrf.json <<EOF
{
  "results": [
    {
      "name": "log-report verification",
      "status": "passed"
    }
  ]
}
EOF

else
    echo 0 > /logs/verifier/reward.txt

    cat > /logs/verifier/ctrf.json <<EOF
{
  "results": [
    {
      "name": "log-report verification",
      "status": "failed"
    }
  ]
}
EOF
fi