#!/bin/bash
docker run --rm --volume $(pwd)/io:/home/polyglotl/io polyglotl $@
exit $?
