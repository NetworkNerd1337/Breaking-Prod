# Network facts report

> Example output — this shows the report format, with values from a
> three-router OSPF triangle like the one Lab 02 builds. It was **not**
> produced by a live run (no Docker daemon was available when it was
> written). Your run will produce the same shape with your routers' values.

Generated: 2026-11-30 22:00 UTC
Routers checked: 3 of 3

## r1 (clab-breakingprod-r1)

- OSPF neighbors: 2 (2 Full)
  - 2.2.2.2 via 10.0.12.2 on eth1: Full
  - 3.3.3.3 via 10.0.13.2 on eth2: Full
- OSPF interfaces: 4
- Routes: 7 prefixes, 5 learned via OSPF
- Version: FRRouting 10.7.1

## r2 (clab-breakingprod-r2)

- OSPF neighbors: 2 (2 Full)
  - 1.1.1.1 via 10.0.12.1 on eth1: Full
  - 3.3.3.3 via 10.0.23.2 on eth2: Full
- OSPF interfaces: 3
- Routes: 7 prefixes, 5 learned via OSPF
- Version: FRRouting 10.7.1

## r3 (clab-breakingprod-r3)

- OSPF neighbors: 2 (2 Full)
  - 1.1.1.1 via 10.0.13.1 on eth1: Full
  - 2.2.2.2 via 10.0.23.1 on eth2: Full
- OSPF interfaces: 4
- Routes: 7 prefixes, 5 learned via OSPF
- Version: FRRouting 10.7.1
