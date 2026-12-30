#!/bin/sh

# In format of "/dev/<block device>", i.e., /dev/sdb
DISK=$1
IMG_NAME=$2

#Black        0;30     Dark Gray     1;30
#Red          0;31     Light Red     1;31
#Green        0;32     Light Green   1;32
#Brown/Orange 0;33     Yellow        1;33
#Blue         0;34     Light Blue    1;34
#Purple       0;35     Light Purple  1;35
#Cyan         0;36     Light Cyan    1;36
#Light Gray   0;37     White         1;37
function status ()
{
   COLOR='\033[0;32m'
   NC='\033[0m' # No Color
   printf "${COLOR}  ######### $1 #########${NC}\n"
}
function error ()
{
   COLOR='\033[0;31m'
   NC='\033[0m' # No Color
   printf "${COLOR}      ######### $1 #########${NC}\n"
}

if [ ! -e "pishrink" ]; then
   git clone git@github.com:matthew-l-weber/PiShrink.git pishrink
else
   cd pishrink
   git pull
   cd ..
fi

status "### Capturing RAW disk ###"
if [ ! -e "${DISK}" ]; then
   error "Disk doesn't exists, exiting..."
   exit 1
fi
if [ ! -e "${IMG_NAME}" ]; then
   sudo dd if=${DISK} of=${IMG_NAME} bs=4M status=progress
   sudo chmod 777 ${IMG_NAME}
else
   error "Image file exists, skilling capture..."
   #exit 1
fi

status "Shrinking disk and compressing with xz"
cd pishrink
#  -s         Don't expand filesystem when image is booted the first time
#  -v         Be verbose
#  -r         Use advanced filesystem repair option if the normal one fails
#  -z         Compress image after shrinking with gzip
#  -Z         Compress image after shrinking with xz
#  -a         Compress image in parallel using multiple cores
#  -p         Remove logs, apt archives, dhcp leases and ssh hostkeys
#  -d         Write debug messages in a debug log file
sudo ./pishrink.sh -Zrpa ${IMG_NAME}

status "COMPLETE"
