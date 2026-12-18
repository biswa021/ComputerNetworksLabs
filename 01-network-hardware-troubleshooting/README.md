# Experiment 1 – Identification of Network Hardware and Network Troubleshooting

## Aim
Identify NICs, switches, routers and Ethernet cables, and use network configuration
and diagnostic commands to troubleshoot connectivity in a small office network.

## Hardware
- NIC (Network Interface Card): provides a wired or wireless network interface.
- Switch: connects devices within the same LAN.
- Router: connects different networks and commonly provides Internet access.
- Ethernet cable (Cat5e/Cat6): carries data between network devices.

## Windows procedure
1. Identify the network adapter in **Device Manager → Network adapters**.
2. Open Command Prompt (`Win + R`, type `cmd`, press Enter).
3. Run the commands below and record the output in your lab record.

| Command | Purpose |
|---|---|
| `ipconfig` | Displays basic IP configuration |
| `ipconfig /all` | Displays adapter details, MAC, DHCP and DNS information |
| `ping 127.0.0.1` | Tests the local TCP/IP stack |
| `ping <default-gateway>` | Tests connectivity to the router |
| `ping 8.8.8.8` | Tests reachability to an external IP |
| `nslookup google.com` | Tests DNS name resolution |
| `tracert google.com` | Displays the route to a destination |
| `getmac` | Displays MAC addresses of network interfaces |

To find the default gateway, run `ipconfig` and look for **Default Gateway** under
the active adapter. Then replace `<default-gateway>` with that address.

## Output screenshots

**Commands and their purpose** – table of diagnostic commands used in this experiment

![Network commands and purpose](screenshots/01-commands-table.png)

**`ipconfig`** – basic IP configuration (IPv4 address, subnet mask, default gateway)

![ipconfig output](screenshots/02-ipconfig.png)

**`ipconfig /all`** – detailed adapter configuration (MAC address, DHCP and DNS server)

![ipconfig /all output](screenshots/03-ipconfig-all.png)

**`ping 127.0.0.1`** – local TCP/IP stack test (0% loss)

![ping 127.0.0.1 output](screenshots/04-ping-loopback.png)

**`ping 172.19.0.1`** – connectivity to the default gateway (0% loss)

![ping default gateway output](screenshots/05-ping-gateway.png)

**`ping 8.8.8.8`** – reachability of an external IP address (0% loss)

![ping 8.8.8.8 output](screenshots/06-ping-8.8.8.8.png)

**`nslookup google.com`** – DNS name resolution

![nslookup google.com output](screenshots/07-nslookup-google.png)

**`tracert google.com`** – route to the destination

![tracert google.com output](screenshots/08-tracert-google.png)

**`getmac`** – MAC address of the network interface

![getmac output](screenshots/09-getmac.png)

## Basic troubleshooting
- If `ping 127.0.0.1` fails, investigate the local TCP/IP stack.
- If the gateway ping fails, check Wi-Fi/Ethernet connection, cable, adapter and router.
- If `ping 8.8.8.8` works but `nslookup google.com` fails, investigate DNS configuration.
- Some networks block ping; a failed ping alone does not always prove that a host is down.

## Result
Network hardware components were identified and Windows network diagnostic commands
were executed to examine connectivity.
