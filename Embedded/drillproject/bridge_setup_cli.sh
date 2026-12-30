#!/bin/sh

## STA
./nrc_pkg/script/start.py 0 0 US 8

if [ ! -e "/usr/sbin/brctl" ]; then
	apt update
	apt install -y hostapd bridge-utils
	echo denyinterfaces wlan0 wlan1 >> /etc/dhcpcd.conf
fi
rmmod br_netfilter
systemctl stop hostapd
brctl addbr br0
brctl addif br0 wlan0
ifconfig br0 up

cat > /etc/hostapd/hostapd.conf << 'EOM'
interface=wlan1
bridge=br0
#driver=nl80211
ssid=drill
hw_mode=g
channel=11
wmm_enabled=0
macaddr_acl=0
auth_algs=1
ignore_broadcast_ssid=0
wpa=2
wpa_passphrase=spzbsbmed
wpa_key_mgmt=WPA-PSK
wpa_pairwise=TKIP
rsn_pairwise=CCMP
EOM

echo 'DAEMON_CONF="/etc/hostapd/hostapd.conf"' >> /etc/default/hostapd
systemctl unmask hostapd
systemctl enable hostapd
systemctl start hostapd
sleep 5
brctl addif br0 wlan1
