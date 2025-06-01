#!/bin/bash

SAMPLE="Sine30s.VBR.mp3"

./build.sh
./polyglotl.sh "io/$SAMPLE" advpack
./polyglotl.sh "io/$SAMPLE" bash
./polyglotl.sh "io/$SAMPLE" cmd
./polyglotl.sh "io/$SAMPLE" conhost
./polyglotl.sh "io/$SAMPLE" control
./polyglotl.sh "io/$SAMPLE" forfiles
./polyglotl.sh "io/$SAMPLE" installutil
./polyglotl.sh "io/$SAMPLE" mavinject
./polyglotl.sh "io/$SAMPLE" msedge
./polyglotl.sh "io/$SAMPLE" msedge_proxy
./polyglotl.sh "io/$SAMPLE" msedgewebview2
./polyglotl.sh "io/$SAMPLE" mshta
./polyglotl.sh "io/$SAMPLE" mshta appd
./polyglotl.sh "io/$SAMPLE" mshta splt
./polyglotl.sh "io/$SAMPLE" msiexec
./polyglotl.sh "io/$SAMPLE" odbcconf
./polyglotl.sh "io/$SAMPLE" regasm
./polyglotl.sh "io/$SAMPLE" registercimprovider
./polyglotl.sh "io/$SAMPLE" regsvcs
./polyglotl.sh "io/$SAMPLE" regsvr32
./polyglotl.sh "io/$SAMPLE" rundll32
./polyglotl.sh "io/$SAMPLE" schtasks
./polyglotl.sh "io/$SAMPLE" shell32
./polyglotl.sh "io/$SAMPLE" wt
