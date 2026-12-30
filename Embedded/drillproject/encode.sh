#!/bin/bash

filename=$(basename $1 .mkv)

ffmpeg -y -i $1 -c:v mpeg4 -vtag xvid -qscale:v 5 -c:a libmp3lame -qscale:a 6 -vf scale=480:-1 ${filename}.avi

