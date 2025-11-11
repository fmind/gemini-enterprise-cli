# https://just.systems/man/en/

# REQUIRES

gcloud := require("gcloud")
find := require("find")
git := require("git")
rm := require("rm")
uv := require("uv")

# SETTINGS

set dotenv-load := true

# ENVIRONS

export UV_ENV_FILE := ".env"

# VARIABLES

PACKAGE := "gemini_enterprise_cli"
SOURCES := "src"
TESTS := "tests"

# DEFAULTS

# display help information
default:
    @just --list

# IMPORTS

import 'tasks/check.just'
import 'tasks/clean.just'
import 'tasks/cloud.just'
import 'tasks/dist.just'
import 'tasks/doc.just'
import 'tasks/format.just'
import 'tasks/install.just'
