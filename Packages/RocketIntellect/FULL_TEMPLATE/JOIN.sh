#!/bin/bash
set -e
cd "$(dirname "$0")"
cat p00.txt p01.txt p02.txt p03.txt p04.txt p05.txt p06.txt > chat_template.jinja
wc -c chat_template.jinja
echo "Expected ~269283 bytes. Copy chat_template.jinja to HF model root."
