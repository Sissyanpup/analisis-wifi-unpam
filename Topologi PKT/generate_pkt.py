#!/usr/bin/env python3
"""
Generator Topologi Cisco Packet Tracer — UNPAM Wi-Fi 4 Kampus
Menghasilkan file TOPOLOGI_UNPAM.pkt (XML format PT 7.x/8.x)

Topologi mencakup:
  - 1 ISP, 1 Core Router 4321, Server Farm (RADIUS x2 + DNS)
  - 4 kampus: Pusat, Witana, Viktor (multi-VLAN), Serang
  - WPA2-Enterprise via RADIUS terpusat
  - QoS Gold/Silver/Premium
  - OSPF routing, NAT/PAT
"""

import os
import xml.etree.ElementTree as ET
from xml.dom import minidom

OUTPUT_PATH = os.path.join(os.path.dirname(__file__), "TOPOLOGI_UNPAM.pkt")

# =============================================================================
# STARTUP CONFIGS
# =============================================================================

CFG_ISP = """\
hostname ISP-Router
no ip domain-lookup
!
interface GigabitEthernet0/0
 description TO-INTERNET-CLOUD
 ip address 203.0.113.1 255.255.255.252
 no shutdown
!
interface GigabitEthernet0/1
 description TO-CORE-ROUTER-UNPAM
 ip address 203.0.113.1 255.255.255.252
 no shutdown
!
ip route 0.0.0.0 0.0.0.0 203.0.113.2
!
end"""

CFG_CORE = """\
hostname Core-Router-UNPAM
no ip domain-lookup
!
aaa new-model
aaa authentication dot1x default group radius
aaa authorization network default group radius
!
radius-server host 10.0.1.100 auth-port 1812 acct-port 1813 key unpam@radius2024
radius-server host 10.0.1.101 auth-port 1812 acct-port 1813 key unpam@radius2024
radius-server retransmit 3
radius-server timeout 5
!
interface GigabitEthernet0/0
 description UPLINK-TO-ISP
 ip address 203.0.113.2 255.255.255.252
 ip nat outside
 no shutdown
!
interface GigabitEthernet0/1
 description LAN-SERVER-FARM
 ip address 10.0.1.1 255.255.255.0
 ip nat inside
 no shutdown
!
interface Serial0/3/0
 description WAN-TO-UNPAM-PUSAT
 ip address 10.10.1.1 255.255.255.252
 ip nat inside
 clock rate 2000000
 no shutdown
!
interface Serial0/3/1
 description WAN-TO-UNPAM-WITANA
 ip address 10.10.2.1 255.255.255.252
 ip nat inside
 clock rate 2000000
 no shutdown
!
interface Serial0/2/0
 description WAN-TO-UNPAM-VIKTOR
 ip address 10.10.3.1 255.255.255.252
 ip nat inside
 clock rate 2000000
 no shutdown
!
interface Serial0/2/1
 description WAN-TO-UNPAM-SERANG
 ip address 10.10.4.1 255.255.255.252
 ip nat inside
 clock rate 2000000
 no shutdown
!
router ospf 1
 router-id 1.1.1.1
 network 10.0.1.0 0.0.0.255 area 0
 network 10.10.1.0 0.0.0.3 area 0
 network 10.10.2.0 0.0.0.3 area 0
 network 10.10.3.0 0.0.0.3 area 0
 network 10.10.4.0 0.0.0.3 area 0
 network 192.168.1.0 0.0.0.255 area 0
 network 192.168.2.0 0.0.0.255 area 0
 network 192.168.10.0 0.0.3.255 area 0
 network 192.168.20.0 0.0.3.255 area 0
 network 192.168.30.0 0.0.3.255 area 0
 network 192.168.40.0 0.0.1.255 area 0
 network 192.168.4.0 0.0.0.255 area 0
 default-information originate
!
ip route 0.0.0.0 0.0.0.0 203.0.113.1
!
ip nat inside source list NAT_ALL interface GigabitEthernet0/0 overload
ip access-list standard NAT_ALL
 permit 192.168.0.0 0.0.255.255
 permit 10.0.1.0 0.0.0.255
!
class-map match-any DOSEN-PREMIUM
 match access-group name DOSEN-ACL
class-map match-any MHS-GOLD
 match access-group name MHS-ACL
!
policy-map UNPAM-QOS
 class DOSEN-PREMIUM
  bandwidth percent 30
  priority
 class MHS-GOLD
  bandwidth percent 50
  fair-queue
 class class-default
  fair-queue
!
ip access-list extended DOSEN-ACL
 permit ip 192.168.40.0 0.0.1.255 any
ip access-list extended MHS-ACL
 permit ip 192.168.1.0 0.0.0.255 any
 permit ip 192.168.2.0 0.0.0.255 any
 permit ip 192.168.10.0 0.0.3.255 any
 permit ip 192.168.20.0 0.0.3.255 any
 permit ip 192.168.30.0 0.0.3.255 any
 permit ip 192.168.4.0 0.0.0.255 any
!
service password-encryption
enable secret unpam@admin2024
username admin privilege 15 secret unpam@admin2024
!
line vty 0 4
 login local
 transport input ssh
!
end"""

CFG_PUSAT = """\
hostname Router-Pusat
no ip domain-lookup
!
aaa new-model
aaa authentication dot1x default group radius
aaa authorization network default group radius
!
radius-server host 10.0.1.100 auth-port 1812 acct-port 1813 key unpam@radius2024
radius-server host 10.0.1.101 auth-port 1812 acct-port 1813 key unpam@radius2024
!
interface Serial0/3/0
 description WAN-TO-CORE-UNPAM
 ip address 10.10.1.2 255.255.255.252
 ip nat outside
 no shutdown
!
interface GigabitEthernet0/0
 description LAN-KAMPUS-PUSAT
 ip address 192.168.1.1 255.255.255.0
 ip nat inside
 ip helper-address 10.0.1.100
 no shutdown
!
ip dhcp pool PUSAT-POOL
 network 192.168.1.0 255.255.255.0
 default-router 192.168.1.1
 dns-server 8.8.8.8 8.8.4.4
 lease 0 8
!
ip dhcp excluded-address 192.168.1.1 192.168.1.10
!
router ospf 1
 router-id 1.1.1.2
 network 10.10.1.0 0.0.0.3 area 0
 network 192.168.1.0 0.0.0.255 area 0
!
ip nat inside source list NAT_PUSAT interface Serial0/3/0 overload
ip access-list standard NAT_PUSAT
 permit 192.168.1.0 0.0.0.255
!
service password-encryption
enable secret pusat@2024
username admin privilege 15 secret pusat@2024
!
end"""

CFG_WITANA = """\
hostname Router-Witana
no ip domain-lookup
!
aaa new-model
aaa authentication dot1x default group radius
aaa authorization network default group radius
!
radius-server host 10.0.1.100 auth-port 1812 acct-port 1813 key unpam@radius2024
radius-server host 10.0.1.101 auth-port 1812 acct-port 1813 key unpam@radius2024
!
interface Serial0/3/0
 description WAN-TO-CORE-UNPAM
 ip address 10.10.2.2 255.255.255.252
 ip nat outside
 no shutdown
!
interface GigabitEthernet0/0
 description LAN-KAMPUS-WITANA
 ip address 192.168.2.1 255.255.255.0
 ip nat inside
 ip helper-address 10.0.1.100
 no shutdown
!
ip dhcp pool WITANA-POOL
 network 192.168.2.0 255.255.255.0
 default-router 192.168.2.1
 dns-server 8.8.8.8 8.8.4.4
 lease 0 8
!
ip dhcp excluded-address 192.168.2.1 192.168.2.10
!
router ospf 1
 router-id 1.1.1.3
 network 10.10.2.0 0.0.0.3 area 0
 network 192.168.2.0 0.0.0.255 area 0
!
ip nat inside source list NAT_WITANA interface Serial0/3/0 overload
ip access-list standard NAT_WITANA
 permit 192.168.2.0 0.0.0.255
!
service password-encryption
enable secret witana@2024
username admin privilege 15 secret witana@2024
!
end"""

CFG_VIKTOR = """\
hostname Router-Viktor
no ip domain-lookup
!
aaa new-model
aaa authentication dot1x default group radius
aaa authorization network default group radius
!
radius-server host 10.0.1.100 auth-port 1812 acct-port 1813 key unpam@radius2024
radius-server host 10.0.1.101 auth-port 1812 acct-port 1813 key unpam@radius2024
radius-server retransmit 3
radius-server timeout 5
!
interface Serial0/3/0
 description WAN-TO-CORE-UNPAM
 ip address 10.10.3.2 255.255.255.252
 ip nat outside
 no shutdown
!
interface GigabitEthernet0/0
 description TRUNK-TO-DIST-SWITCH-VIKTOR
 no ip address
 no shutdown
!
interface GigabitEthernet0/0.10
 description VLAN10-Mahasiswa-GdgA
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.252.0
 ip nat inside
 ip helper-address 10.0.1.100
!
interface GigabitEthernet0/0.20
 description VLAN20-Mahasiswa-GdgB
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.252.0
 ip nat inside
 ip helper-address 10.0.1.100
!
interface GigabitEthernet0/0.30
 description VLAN30-Mahasiswa-GdgC
 encapsulation dot1Q 30
 ip address 192.168.30.1 255.255.252.0
 ip nat inside
 ip helper-address 10.0.1.100
!
interface GigabitEthernet0/0.40
 description VLAN40-Dosen
 encapsulation dot1Q 40
 ip address 192.168.40.1 255.255.254.0
 ip nat inside
 ip helper-address 10.0.1.100
!
interface GigabitEthernet0/0.50
 description VLAN50-Management
 encapsulation dot1Q 50
 ip address 10.3.0.1 255.255.255.0
 ip nat inside
!
ip dhcp pool VIKTOR-VLAN10
 network 192.168.10.0 255.255.252.0
 default-router 192.168.10.1
 dns-server 8.8.8.8 8.8.4.4
 lease 0 4
!
ip dhcp pool VIKTOR-VLAN20
 network 192.168.20.0 255.255.252.0
 default-router 192.168.20.1
 dns-server 8.8.8.8 8.8.4.4
 lease 0 4
!
ip dhcp pool VIKTOR-VLAN30
 network 192.168.30.0 255.255.252.0
 default-router 192.168.30.1
 dns-server 8.8.8.8 8.8.4.4
 lease 0 4
!
ip dhcp pool VIKTOR-VLAN40-DOSEN
 network 192.168.40.0 255.255.254.0
 default-router 192.168.40.1
 dns-server 8.8.8.8 8.8.4.4
 lease 0 8
!
ip dhcp excluded-address 192.168.10.1 192.168.10.20
ip dhcp excluded-address 192.168.20.1 192.168.20.20
ip dhcp excluded-address 192.168.30.1 192.168.30.20
ip dhcp excluded-address 192.168.40.1 192.168.40.20
!
router ospf 1
 router-id 1.1.1.4
 network 10.10.3.0 0.0.0.3 area 0
 network 192.168.10.0 0.0.3.255 area 0
 network 192.168.20.0 0.0.3.255 area 0
 network 192.168.30.0 0.0.3.255 area 0
 network 192.168.40.0 0.0.1.255 area 0
 network 10.3.0.0 0.0.0.255 area 0
!
ip nat inside source list NAT_VIKTOR interface Serial0/3/0 overload
ip access-list standard NAT_VIKTOR
 permit 192.168.10.0 0.0.3.255
 permit 192.168.20.0 0.0.3.255
 permit 192.168.30.0 0.0.3.255
 permit 192.168.40.0 0.0.1.255
!
class-map match-any DOSEN-PREMIUM
 match access-group name DOSEN-ACL
class-map match-any MHS-GOLD
 match access-group name MHS-ACL
!
policy-map VIKTOR-QOS
 class DOSEN-PREMIUM
  bandwidth percent 30
  priority
 class MHS-GOLD
  bandwidth percent 50
  fair-queue
 class class-default
  fair-queue
!
ip access-list extended DOSEN-ACL
 permit ip 192.168.40.0 0.0.1.255 any
ip access-list extended MHS-ACL
 permit ip 192.168.10.0 0.0.3.255 any
 permit ip 192.168.20.0 0.0.3.255 any
 permit ip 192.168.30.0 0.0.3.255 any
!
service password-encryption
enable secret viktor@2024
username admin privilege 15 secret viktor@2024
!
end"""

CFG_SERANG = """\
hostname Router-Serang
no ip domain-lookup
!
aaa new-model
aaa authentication dot1x default group radius
aaa authorization network default group radius
!
radius-server host 10.0.1.100 auth-port 1812 acct-port 1813 key unpam@radius2024
radius-server host 10.0.1.101 auth-port 1812 acct-port 1813 key unpam@radius2024
!
interface Serial0/3/0
 description WAN-TO-CORE-UNPAM
 ip address 10.10.4.2 255.255.255.252
 ip nat outside
 no shutdown
!
interface GigabitEthernet0/0
 description LAN-KAMPUS-SERANG
 ip address 192.168.4.1 255.255.255.0
 ip nat inside
 ip helper-address 10.0.1.100
 no shutdown
!
ip dhcp pool SERANG-POOL
 network 192.168.4.0 255.255.255.0
 default-router 192.168.4.1
 dns-server 8.8.8.8 8.8.4.4
 lease 0 8
!
ip dhcp excluded-address 192.168.4.1 192.168.4.10
!
router ospf 1
 router-id 1.1.1.5
 network 10.10.4.0 0.0.0.3 area 0
 network 192.168.4.0 0.0.0.255 area 0
!
ip nat inside source list NAT_SERANG interface Serial0/3/0 overload
ip access-list standard NAT_SERANG
 permit 192.168.4.0 0.0.0.255
!
service password-encryption
enable secret serang@2024
username admin privilege 15 secret serang@2024
!
end"""

CFG_SW_DIST_VIKTOR = """\
hostname Dist-Switch-Viktor
!
vlan 10
 name Mahasiswa-GdgA
vlan 20
 name Mahasiswa-GdgB
vlan 30
 name Mahasiswa-GdgC
vlan 40
 name Dosen-Viktor
vlan 50
 name Management
!
interface GigabitEthernet1/0/1
 description UPLINK-TO-ROUTER-VIKTOR
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,50
 no shutdown
!
interface GigabitEthernet1/0/2
 description TO-ACC-SWITCH-GDGA
 switchport mode trunk
 switchport trunk allowed vlan 10,50
 no shutdown
!
interface GigabitEthernet1/0/3
 description TO-ACC-SWITCH-GDGB
 switchport mode trunk
 switchport trunk allowed vlan 20,50
 no shutdown
!
interface GigabitEthernet1/0/4
 description TO-ACC-SWITCH-GDGC
 switchport mode trunk
 switchport trunk allowed vlan 30,40,50
 no shutdown
!
interface Vlan10
 ip address 192.168.10.2 255.255.252.0
 no shutdown
interface Vlan50
 ip address 10.3.0.2 255.255.255.0
 no shutdown
!
ip routing
!
end"""

CFG_SW_ACC_A = """\
hostname Acc-Switch-Viktor-A
!
vlan 10
 name Mahasiswa-GdgA
vlan 50
 name Management
!
interface FastEthernet0/1
 description UPLINK-TO-DIST-SWITCH
 switchport mode trunk
 switchport trunk allowed vlan 10,50
 no shutdown
!
interface FastEthernet0/2
 description TO-AP-VIKTOR-A
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
!
interface FastEthernet0/3
 description TO-LAPTOP-MHS-VIKTOR
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
!
interface FastEthernet0/4
 description TO-LAPTOP-DOSEN-VIKTOR
 switchport mode access
 switchport access vlan 40
 spanning-tree portfast
 no shutdown
!
end"""

CFG_SW_ACC_B = """\
hostname Acc-Switch-Viktor-B
!
vlan 20
 name Mahasiswa-GdgB
vlan 50
 name Management
!
interface FastEthernet0/1
 description UPLINK-TO-DIST-SWITCH
 switchport mode trunk
 switchport trunk allowed vlan 20,50
 no shutdown
!
interface FastEthernet0/2
 description TO-AP-VIKTOR-B
 switchport mode access
 switchport access vlan 20
 spanning-tree portfast
 no shutdown
!
interface FastEthernet0/3
 description TO-LAPTOP-MHS-VIKTOR-B
 switchport mode access
 switchport access vlan 20
 spanning-tree portfast
 no shutdown
!
end"""

CFG_SW_ACC_C = """\
hostname Acc-Switch-Viktor-C
!
vlan 30
 name Mahasiswa-GdgC
vlan 40
 name Dosen-Viktor
vlan 50
 name Management
!
interface FastEthernet0/1
 description UPLINK-TO-DIST-SWITCH
 switchport mode trunk
 switchport trunk allowed vlan 30,40,50
 no shutdown
!
interface FastEthernet0/2
 description TO-AP-VIKTOR-C
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast
 no shutdown
!
end"""

CFG_SW_GENERIC = """\
hostname {name}
!
interface FastEthernet0/1
 description UPLINK-TO-ROUTER
 no shutdown
!
interface FastEthernet0/2
 description TO-AP
 spanning-tree portfast
 no shutdown
!
interface FastEthernet0/3
 description TO-LAPTOP-1
 spanning-tree portfast
 no shutdown
!
interface FastEthernet0/4
 description TO-LAPTOP-2
 spanning-tree portfast
 no shutdown
!
end"""

CFG_SW_HQ = """\
hostname Core-Switch-HQ
!
interface FastEthernet0/1
 description TO-CORE-ROUTER
 no shutdown
!
interface FastEthernet0/2
 description TO-RADIUS-SERVER-1
 spanning-tree portfast
 no shutdown
!
interface FastEthernet0/3
 description TO-RADIUS-SERVER-2
 spanning-tree portfast
 no shutdown
!
interface FastEthernet0/4
 description TO-DNS-NTP-SERVER
 spanning-tree portfast
 no shutdown
!
end"""

# =============================================================================
# DEVICE DEFINITIONS
# =============================================================================

DEVICES = [
    # name, type, subtype, platform, x, y, config
    ("Cloud-PT",           "Cloud",       "Cloud-PT",     "Cloud-PT",          760,   50,  ""),
    ("ISP-Router",         "Router",      "Router",       "Router-PT",         760,  165,  CFG_ISP),
    ("Core-Router-UNPAM",  "Router",      "Router",       "Router-PT-AC",      760,  290,  CFG_CORE),
    ("Core-Switch-HQ",     "Switch",      "Switch",       "2960-24TT",        1080,  390,  CFG_SW_HQ),
    ("RADIUS-Server-1",    "Server",      "Server",       "Server-PT",         990,  510,  ""),
    ("RADIUS-Server-2",    "Server",      "Server",       "Server-PT",        1100,  510,  ""),
    ("DNS-NTP-Server",     "Server",      "Server",       "Server-PT",        1210,  510,  ""),
    # --- Kampus Pusat ---
    ("Router-Pusat",       "Router",      "Router",       "Router-PT",         100,  440,  CFG_PUSAT),
    ("Switch-Pusat",       "Switch",      "Switch",       "2960-24TT",         100,  570,  CFG_SW_GENERIC.format(name="Switch-Pusat")),
    ("AP-Pusat",           "AccessPoint", "AccessPoint",  "AccessPoint-PT",     60,  700,  ""),
    ("Laptop-Mhs-Pusat",   "PC",          "Laptop",       "Laptop-PT",          40,  830,  ""),
    ("Laptop-Dosen-Pusat", "PC",          "Laptop",       "Laptop-PT",         155,  830,  ""),
    # --- Kampus Witana ---
    ("Router-Witana",      "Router",      "Router",       "Router-PT",         330,  440,  CFG_WITANA),
    ("Switch-Witana",      "Switch",      "Switch",       "2960-24TT",         330,  570,  CFG_SW_GENERIC.format(name="Switch-Witana")),
    ("AP-Witana",          "AccessPoint", "AccessPoint",  "AccessPoint-PT",    330,  700,  ""),
    ("Laptop-Mhs-Witana",  "PC",          "Laptop",       "Laptop-PT",         270,  830,  ""),
    # --- Kampus Viktor ---
    ("Router-Viktor",      "Router",      "Router",       "Router-PT-AC",      620,  440,  CFG_VIKTOR),
    ("Dist-Switch-Viktor", "Switch",      "Switch",       "3560-24PS",         620,  570,  CFG_SW_DIST_VIKTOR),
    ("Acc-Switch-Viktor-A","Switch",      "Switch",       "2960-24TT",         490,  700,  CFG_SW_ACC_A),
    ("Acc-Switch-Viktor-B","Switch",      "Switch",       "2960-24TT",         620,  700,  CFG_SW_ACC_B),
    ("Acc-Switch-Viktor-C","Switch",      "Switch",       "2960-24TT",         750,  700,  CFG_SW_ACC_C),
    ("AP-Viktor-A",        "AccessPoint", "AccessPoint",  "AccessPoint-PT",    490,  830,  ""),
    ("AP-Viktor-B",        "AccessPoint", "AccessPoint",  "AccessPoint-PT",    620,  830,  ""),
    ("AP-Viktor-C",        "AccessPoint", "AccessPoint",  "AccessPoint-PT",    750,  830,  ""),
    ("Laptop-Mhs-Viktor",  "PC",          "Laptop",       "Laptop-PT",         490,  960,  ""),
    ("Laptop-Dosen-Viktor","PC",          "Laptop",       "Laptop-PT",         750,  960,  ""),
    # --- Kampus Serang ---
    ("Router-Serang",      "Router",      "Router",       "Router-PT",         900,  440,  CFG_SERANG),
    ("Switch-Serang",      "Switch",      "Switch",       "2960-24TT",         900,  570,  CFG_SW_GENERIC.format(name="Switch-Serang")),
    ("AP-Serang",          "AccessPoint", "AccessPoint",  "AccessPoint-PT",    900,  700,  ""),
    ("Laptop-Mhs-Serang",  "PC",          "Laptop",       "Laptop-PT",         840,  830,  ""),
]

# =============================================================================
# LINK DEFINITIONS
# name: (from_device, from_port, to_device, to_port, link_type)
# link_type: "Copper Straight-Through" | "Copper Cross-Over" | "Serial DCE"
# =============================================================================

LINKS = [
    # Internet
    ("Cloud-PT",             "Coax0",              "ISP-Router",           "GigabitEthernet0/0", "Copper Straight-Through"),
    ("ISP-Router",           "GigabitEthernet0/1", "Core-Router-UNPAM",    "GigabitEthernet0/0", "Copper Cross-Over"),
    # Server Farm
    ("Core-Router-UNPAM",    "GigabitEthernet0/1", "Core-Switch-HQ",       "FastEthernet0/1",    "Copper Straight-Through"),
    ("Core-Switch-HQ",       "FastEthernet0/2",    "RADIUS-Server-1",      "FastEthernet0",      "Copper Straight-Through"),
    ("Core-Switch-HQ",       "FastEthernet0/3",    "RADIUS-Server-2",      "FastEthernet0",      "Copper Straight-Through"),
    ("Core-Switch-HQ",       "FastEthernet0/4",    "DNS-NTP-Server",       "FastEthernet0",      "Copper Straight-Through"),
    # WAN — Serial DCE di Core, DTE di kampus
    ("Core-Router-UNPAM",    "Serial0/3/0",        "Router-Pusat",         "Serial0/3/0",        "Serial DCE"),
    ("Core-Router-UNPAM",    "Serial0/3/1",        "Router-Witana",        "Serial0/3/0",        "Serial DCE"),
    ("Core-Router-UNPAM",    "Serial0/2/0",        "Router-Viktor",        "Serial0/3/0",        "Serial DCE"),
    ("Core-Router-UNPAM",    "Serial0/2/1",        "Router-Serang",        "Serial0/3/0",        "Serial DCE"),
    # Pusat LAN
    ("Router-Pusat",         "GigabitEthernet0/0", "Switch-Pusat",         "FastEthernet0/1",    "Copper Straight-Through"),
    ("Switch-Pusat",         "FastEthernet0/2",    "AP-Pusat",             "Port0",              "Copper Straight-Through"),
    ("Switch-Pusat",         "FastEthernet0/3",    "Laptop-Mhs-Pusat",     "FastEthernet0",      "Copper Straight-Through"),
    ("Switch-Pusat",         "FastEthernet0/4",    "Laptop-Dosen-Pusat",   "FastEthernet0",      "Copper Straight-Through"),
    # Witana LAN
    ("Router-Witana",        "GigabitEthernet0/0", "Switch-Witana",        "FastEthernet0/1",    "Copper Straight-Through"),
    ("Switch-Witana",        "FastEthernet0/2",    "AP-Witana",            "Port0",              "Copper Straight-Through"),
    ("Switch-Witana",        "FastEthernet0/3",    "Laptop-Mhs-Witana",    "FastEthernet0",      "Copper Straight-Through"),
    # Viktor LAN — trunk + multi-VLAN
    ("Router-Viktor",        "GigabitEthernet0/0", "Dist-Switch-Viktor",   "GigabitEthernet1/0/1","Copper Straight-Through"),
    ("Dist-Switch-Viktor",   "GigabitEthernet1/0/2","Acc-Switch-Viktor-A", "FastEthernet0/1",    "Copper Straight-Through"),
    ("Dist-Switch-Viktor",   "GigabitEthernet1/0/3","Acc-Switch-Viktor-B", "FastEthernet0/1",    "Copper Straight-Through"),
    ("Dist-Switch-Viktor",   "GigabitEthernet1/0/4","Acc-Switch-Viktor-C", "FastEthernet0/1",    "Copper Straight-Through"),
    ("Acc-Switch-Viktor-A",  "FastEthernet0/2",    "AP-Viktor-A",          "Port0",              "Copper Straight-Through"),
    ("Acc-Switch-Viktor-B",  "FastEthernet0/2",    "AP-Viktor-B",          "Port0",              "Copper Straight-Through"),
    ("Acc-Switch-Viktor-C",  "FastEthernet0/2",    "AP-Viktor-C",          "Port0",              "Copper Straight-Through"),
    ("Acc-Switch-Viktor-A",  "FastEthernet0/3",    "Laptop-Mhs-Viktor",    "FastEthernet0",      "Copper Straight-Through"),
    ("Acc-Switch-Viktor-C",  "FastEthernet0/3",    "Laptop-Dosen-Viktor",  "FastEthernet0",      "Copper Straight-Through"),
    # Serang LAN
    ("Router-Serang",        "GigabitEthernet0/0", "Switch-Serang",        "FastEthernet0/1",    "Copper Straight-Through"),
    ("Switch-Serang",        "FastEthernet0/2",    "AP-Serang",            "Port0",              "Copper Straight-Through"),
    ("Switch-Serang",        "FastEthernet0/3",    "Laptop-Mhs-Serang",    "FastEthernet0",      "Copper Straight-Through"),
]

# =============================================================================
# AP SETTINGS (channel, SSID, auth)
# =============================================================================

AP_SETTINGS = {
    "AP-Pusat":    {"ssid": "Kampus-Mahasiswa", "channel": "1",  "auth": "WPA2-Enterprise"},
    "AP-Witana":   {"ssid": "Kampus-Mahasiswa", "channel": "6",  "auth": "WPA2-Enterprise"},
    "AP-Viktor-A": {"ssid": "Kampus-Mahasiswa", "channel": "1",  "auth": "WPA2-Enterprise"},
    "AP-Viktor-B": {"ssid": "Kampus-Mahasiswa", "channel": "6",  "auth": "WPA2-Enterprise"},
    "AP-Viktor-C": {"ssid": "Kampus-Mahasiswa", "channel": "11", "auth": "WPA2-Enterprise"},
    "AP-Serang":   {"ssid": "Kampus-Mahasiswa", "channel": "1",  "auth": "WPA2-Enterprise"},
}

# =============================================================================
# SERVER IP ASSIGNMENTS
# =============================================================================

SERVER_IPS = {
    "RADIUS-Server-1": {"ip": "10.0.1.100", "mask": "255.255.255.0", "gw": "10.0.1.1"},
    "RADIUS-Server-2": {"ip": "10.0.1.101", "mask": "255.255.255.0", "gw": "10.0.1.1"},
    "DNS-NTP-Server":  {"ip": "10.0.1.102", "mask": "255.255.255.0", "gw": "10.0.1.1"},
}

# =============================================================================
# PKT XML BUILDER
# =============================================================================

def build_pkt():
    root = ET.Element("PACKETTRACER5")
    ver  = ET.SubElement(root, "VERSION")
    ver.text = "8.2.0"

    network = ET.SubElement(root, "NETWORK")
    topo    = ET.SubElement(network, "TOPOLOGY")
    ET.SubElement(topo, "DISTANCES")

    dim = ET.SubElement(network, "DIMENSIONS")
    ET.SubElement(dim, "WIDTH").text  = "1600"
    ET.SubElement(dim, "HEIGHT").text = "1100"

    devices_el = ET.SubElement(network, "DEVICES")
    links_el   = ET.SubElement(network, "LINKS")

    # --- Build devices ---
    for (name, dtype, subtype, platform, x, y, cfg) in DEVICES:
        dev = ET.SubElement(devices_el, "DEVICE")
        ET.SubElement(dev, "NAME").text     = name
        ET.SubElement(dev, "TYPE").text     = dtype
        ET.SubElement(dev, "SUBTYPE").text  = subtype
        ET.SubElement(dev, "PLATFORM").text = platform

        pos = ET.SubElement(dev, "POSITION")
        ET.SubElement(pos, "X").text        = str(x)
        ET.SubElement(pos, "Y").text        = str(y)
        ET.SubElement(pos, "ALTITUDE").text = "0"

        # Startup config for routers and switches
        if cfg:
            cfg_el = ET.SubElement(dev, "STARTUPCONFIG")
            cfg_el.text = cfg

        # AP-specific settings
        if name in AP_SETTINGS:
            ap = AP_SETTINGS[name]
            ap_el = ET.SubElement(dev, "WIRELESS")
            ET.SubElement(ap_el, "SSID").text    = ap["ssid"]
            ET.SubElement(ap_el, "CHANNEL").text = ap["channel"]
            ET.SubElement(ap_el, "AUTH").text    = ap["auth"]
            ET.SubElement(ap_el, "RADIUS_SERVER").text = "10.0.1.100"
            ET.SubElement(ap_el, "RADIUS_KEY").text    = "unpam@radius2024"

        # Server IP settings
        if name in SERVER_IPS:
            s = SERVER_IPS[name]
            srv_el = ET.SubElement(dev, "IPCONFIG")
            ET.SubElement(srv_el, "ADDRESS").text = s["ip"]
            ET.SubElement(srv_el, "MASK").text    = s["mask"]
            ET.SubElement(srv_el, "GATEWAY").text = s["gw"]

    # --- Build links ---
    for (fr_dev, fr_port, to_dev, to_port, ltype) in LINKS:
        lnk = ET.SubElement(links_el, "LINK")
        ET.SubElement(lnk, "FROMDEVICE").text = fr_dev
        ET.SubElement(lnk, "TODEVICE").text   = to_dev
        ET.SubElement(lnk, "FROMPORT").text   = fr_port
        ET.SubElement(lnk, "TOPORT").text     = to_port
        ET.SubElement(lnk, "TYPE").text       = ltype

    return root

# =============================================================================
# WRITE FILE
# =============================================================================

def pretty_xml(element):
    rough = ET.tostring(element, encoding="unicode")
    reparsed = minidom.parseString(rough)
    return reparsed.toprettyxml(indent="  ", encoding=None)

def main():
    print("Generating TOPOLOGI_UNPAM.pkt ...")
    root = build_pkt()
    xml_str = pretty_xml(root)

    # Strip minidom's default xml declaration (we add our own)
    if xml_str.startswith("<?xml"):
        xml_str = xml_str[xml_str.index("?>") + 2:].lstrip()

    header = '<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE pkt>\n'
    final  = header + xml_str

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(final)

    size = os.path.getsize(OUTPUT_PATH)
    print(f"  Selesai: {OUTPUT_PATH}")
    print(f"  Ukuran : {size:,} bytes ({size//1024} KB)")
    print(f"  Perangkat: {len(DEVICES)}")
    print(f"  Link    : {len(LINKS)}")
    print()
    print("Cara pakai:")
    print("  Buka Cisco Packet Tracer 7.x atau 8.x")
    print("  File → Open → pilih TOPOLOGI_UNPAM.pkt")
    print()
    print("Jika PT tidak bisa buka langsung (format version mismatch),")
    print("gunakan README_CARA_BUILD_PKT_v2.md sebagai panduan manual.")
    print()
    print("Akun RADIUS untuk demo:")
    print("  mahasiswa01 / unpam2024    (Gold)")
    print("  dosen01     / dosen@unpam  (Premium)")

if __name__ == "__main__":
    main()
