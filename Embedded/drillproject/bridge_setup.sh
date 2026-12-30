#!/bin/sh
### AP
./nrc_pkg/script/start.py 1 0 US 8
if [ ! -e "/usr/sbin/brctl" ]; then
	apt update
	apt install -y bridge-utils
	echo denyinterfaces eth0 wlan0 >> /etc/dhcpcd.conf
fi
rmmod br_netfilter
brctl addbr br0
ifconfig eth0 0.0.0.0
brctl addif br0 eth0 wlan0
ifconfig br0 up
