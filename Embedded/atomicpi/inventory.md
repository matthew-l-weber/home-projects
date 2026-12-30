# Old-box inventory

Run these on the failing ~2012 machine and paste the outputs back. Assumes Linux + Docker; say so if it's something else (Podman, LXC, bare processes).

## 1. OS and hardware

```sh
cat /etc/os-release
uname -m
nproc
free -h
lsblk
df -h /
```

## 2. Containers

```sh
docker ps -a --format 'table {{.Names}}\t{{.Image}}\t{{.Status}}'
docker system df -v
docker stats --no-stream
```

Note the UniFi image tag and the controller version from its UI (Settings > About), plus roughly how many devices and clients it manages.

## 3. Volume and bind-mount sizes

```sh
for c in $(docker ps -aq); do docker inspect --format '{{.Name}} {{range .Mounts}}{{.Source}}:{{.Destination}} {{end}}' $c; done
sudo du -sh <each Source path from above>
```

## 4. Memory pressure

One snapshot can't show historical peak, so combine these with how the box has behaved (slowdowns, restarts, dead containers).

```sh
uptime
free -h
swapon -s
dmesg | grep -i -E 'oom|killed process' | tail -20
```

If the box has any monitoring history (netdata, cockpit, glances), note the peak RAM seen.

## 5. Network identity (for UniFi IP continuity)

```sh
ip -brief link
ip -brief addr
ip route show default
cat /etc/netplan/*.yaml
```

Also note: static IP or DHCP reservation? Where is the DHCP server / reservation configured? Do devices reach the controller by IP or hostname?

## Results

Paste outputs below, one block per section.

### 1. OS and hardware

(none yet)

### 2. Containers

(none yet)

### 3. Volume sizes

(none yet)

### 4. Memory pressure

(none yet)

### 5. Network identity

(none yet)
