# Tabel Pengalamatan IP — Topologi UNPAM Wi-Fi

## Skema Jaringan

```
[Internet/Cloud]
      |
  [ISP-Router]  203.0.113.1/30 ←→ 203.0.113.2/30
      |
  [Core-Router]  (HQ UNPAM Pusat)
      |
  ┌───┼───────────────────────────────┐
  │   │                               │
[RADIUS-Server]  [WAN ke 4 Kampus]   [Management]
10.0.1.100/24    Serial links         10.0.0.0/24
```

---

## WAN Links (Serial DCE/DTE antar kampus)

| Link                        | Interface Core     | Interface Campus   | Subnet          |
|-----------------------------|--------------------|--------------------|-----------------|
| Core ↔ ISP                  | Gi0/0/0: 203.0.113.2/30 | Gi0/1: 203.0.113.1/30 | /30          |
| Core ↔ Router-Pusat         | Se0/1/0: 10.10.1.1/30 | Se0/3/0: 10.10.1.2/30 | /30         |
| Core ↔ Router-Witana        | Se0/1/1: 10.10.2.1/30 | Se0/3/0: 10.10.2.2/30 | /30         |
| Core ↔ Router-Viktor        | Se0/2/0: 10.10.3.1/30 | Se0/3/0: 10.10.3.2/30 | /30         |
| Core ↔ Router-Serang        | Se0/2/1: 10.10.4.1/30 | Se0/3/0: 10.10.4.2/30 | /30         |

---

## LAN per Kampus

| Kampus  | LAN Subnet      | Gateway (Router) | DHCP Pool        | AP IP       | Laptop Mahasiswa | Laptop Dosen  |
|---------|-----------------|------------------|------------------|-------------|------------------|---------------|
| Pusat   | 192.168.1.0/24  | 192.168.1.1      | .100 – .200      | 192.168.1.2 | DHCP             | DHCP          |
| Witana  | 192.168.2.0/24  | 192.168.2.1      | .100 – .200      | 192.168.2.2 | DHCP             | DHCP          |
| Viktor  | 192.168.3.0/24  | 192.168.3.1      | .100 – .200      | 192.168.3.2 | DHCP             | DHCP          |
| Serang  | 192.168.4.0/24  | 192.168.4.1      | .100 – .200      | 192.168.4.2 | DHCP             | DHCP          |

---

## Infrastruktur Sentral (HQ / Core)

| Perangkat       | Interface  | IP Address       | Fungsi                        |
|-----------------|------------|------------------|-------------------------------|
| Core-Router     | Gi0/0/0    | 203.0.113.2/30   | Uplink ke ISP                 |
| Core-Router     | Gi0/0/1    | 10.0.1.1/24      | LAN ke Server farm            |
| Core-Router     | —          | (10.0.0.0/24 dicadangkan) | Management: ISR 4321 tidak punya Gi0/2 |
| RADIUS-Server   | Fa0        | 10.0.1.100/24    | AAA (autentikasi WPA2-Ent)    |
| DNS/NTP-Server  | Fa0        | 10.0.1.101/24    | Layanan jaringan              |

---

## Akun RADIUS (simulasi)

| Username       | Password     | Tier/Group  | Dipakai di       |
|----------------|--------------|-------------|------------------|
| mahasiswa01    | unpam2024    | Gold        | Semua kampus     |
| dosen01        | dosen@unpam  | Premium     | Semua kampus     |
| mahasiswa02    | unpam2024    | Gold        | Semua kampus     |

Shared Secret RADIUS: `unpam@radius2024`

---

## SSID per Kampus (simulasi di PKT)

| Kampus  | SSID Publik         | SSID Enterprise       | Security        |
|---------|---------------------|-----------------------|-----------------|
| Pusat   | UNPAM-PUSAT         | Kampus-Mahasiswa      | WPA2-Enterprise |
| Witana  | UNPAM-WITANA        | Kampus-Mahasiswa      | WPA2-Enterprise |
| Viktor  | UNPAM-VIKTOR        | Kampus-Mahasiswa      | WPA2-Enterprise |
| Serang  | —                   | Kampus-Mahasiswa      | WPA2-Enterprise |
