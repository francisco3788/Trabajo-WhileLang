#!/usr/bin/env bash
set -euo pipefail

antlr4 -Dlanguage=Python3 -visitor -no-listener grammar/WhileLang.g4
