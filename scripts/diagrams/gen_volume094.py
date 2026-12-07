#!/usr/bin/env python3
"""Volume XCIV (Illumio Segmentation Build-It-Yourself Lab) topology diagram.

Chapter 1 (Lab Overview and Topology): the segmented IT/OT environment showing
where Illumio enforcement lands -- a VEN on the router and the three servers,
and the agentless PLC represented as an unmanaged workload protected by its
managed neighbor il-gw -- with il-gw as the single routing choke point between
the three virtual-network segments, the two legitimate east-west flows, and
the lateral-movement flow the design denies. Matches the lab built in the
chapter's hands-on section.

Run from scripts/diagrams:  python3 gen_volume094.py
"""
import sys
sys.path.insert(0, ".")
from labtopo import Canvas, Line

OUT = "../../diagrams/volume-094-illumio-lab"


def ch01():
    c = Canvas(960, 680,
        title="Chapter 1 Lab Topology: Illumio Segmentation Across an IT/OT Environment",
        subtitle="VENs on the router and servers, unmanaged-workload protection for the PLC — il-gw is the one routing choke point between three segments",
        svg_title="Chapter 1 lab topology: a five-VM IT/OT environment segmented with Illumio, VENs on the servers and unmanaged-workload protection for the PLC",
        svg_desc="A Windows 11 host running VMware Workstation Pro hosts three virtual-network segments joined by "
                 "one three-legged Linux router, il-gw, which runs an Illumio VEN and is the managed enforcement "
                 "point for the OT cell. The IT/Corporate segment (VMnet8 NAT, 192.168.170.0/24) carries the host "
                 "itself, which doubles as the attacker 'IT laptop', and the VMware NAT gateway. The Data Center "
                 "segment (VMnet2 host-only, 10.10.20.0/24) holds three VEN-enforced workloads: il-app01 (nginx), "
                 "il-db01 (PostgreSQL, the crown jewels), and il-win01 (Windows Server SCADA/HMI, enforced through "
                 "the Windows Filtering Platform). The OT cell (VMnet3 host-only, 10.10.30.0/24) is isolated with no "
                 "host adapter and holds il-ot01, a Modbus PLC that can run no agent; it is modeled as an unmanaged "
                 "workload and protected by policy on its managed neighbors and on il-gw. Two flows are legitimate "
                 "and allowed: il-app01 to il-db01 on TCP 5432, and il-win01 (the HMI) to il-ot01 on Modbus TCP 502. "
                 "The lateral-movement flow from the compromised il-win01 to il-db01 on 5432 is denied by the "
                 "enforced policy, and the PLC is reachable only by routing through il-gw.")

    # --- IT / Corporate segment (host + NAT) ---
    c.node_box(300, 68, 360, 54, "mgmt", [
        Line("Windows 11 Host · Workstation Pro 26H1 U1", 12.5, 700, "#111827"),
        Line("Illumio admin (PCE access) + 'IT laptop' (attacker, Lab 5.3)", 9.5, 400, "#374151"),
    ])
    c.plane_bar(60, 140, 840, 30, "mgmt",
                "VMnet8 — NAT · 'IT / Corporate' · 192.168.170.0/24 · DHCP .128–.254")
    c.node_box(60, 188, 170, 52, "neutral", [
        Line("VMware NAT", 11.5, 700, "#111827"),
        Line("192.168.170.2", 10.5, 700, "#374151"),
    ])
    c.connector(480, 122, 480, 140, "mgmt")   # host -> IT bar

    # --- il-gw: the routing + enforcement choke point ---
    c.node_box(380, 196, 200, 104, "neutral", [
        Line("il-gw", 14, 700, "#111827"),
        Line("Ubuntu 22.04 · 3-legged router", 10, 400, "#374151"),
        Line("VEN · enforcement point for OT", 10.5, 700, "#b45309"),
        Line(".170.10 / .20.254 / .30.254", 10, 700, "#374151"),
    ])
    c.connector(480, 170, 480, 196, "mgmt")   # IT bar -> il-gw

    # Routing path down to the OT cell, threaded through the gap between
    # il-app01 and il-db01 (drawn before the Data Center bar so the bar
    # cleanly overpaints the crossing).
    c.raw('<line x1="480" y1="315" x2="335" y2="315" stroke="#33415c" stroke-width="1.5"/>')
    c.raw('<line x1="335" y1="315" x2="335" y2="468" stroke="#33415c" stroke-width="1.5"/>')
    c.connector(480, 300, 480, 330, "mgmt")   # il-gw -> Data Center bar

    # --- Data Center segment (VEN-enforced workloads) ---
    c.plane_bar(60, 330, 840, 30, "alt",
                "VMnet2 — Host-only · 'Data Center' · 10.10.20.0/24 · no DHCP")
    c.node_box(70, 372, 250, 74, "alt", [
        Line("il-app01", 13, 700, "#111827"),
        Line("nginx :80 · app tier", 10, 400, "#374151"),
        Line("VEN · 10.10.20.11", 10, 700, "#166534"),
    ])
    c.node_box(355, 372, 250, 74, "alt", [
        Line("il-db01", 13, 700, "#111827"),
        Line("PostgreSQL :5432 · CROWN JEWELS", 9.5, 700, "#7f1d1d"),
        Line("VEN · 10.10.20.12", 10, 700, "#166534"),
    ])
    c.node_box(640, 372, 250, 74, "alt", [
        Line("il-win01", 13, 700, "#111827"),
        Line("Win2022 · SCADA / HMI", 10, 400, "#374151"),
        Line("VEN (WFP) · 10.10.20.21", 9.5, 700, "#166534"),
    ])
    c.connector(195, 360, 195, 372, "alt")    # DC bar -> app01
    c.connector(765, 360, 765, 372, "alt")    # DC bar -> win01

    # legitimate: app01 -> db01 on 5432
    c.connector(320, 405, 355, 405, "alt", label="5432", label_pos=(324, 398))
    # lateral movement (denied): win01 -> db01 on 5432
    c.connector(640, 424, 605, 424, "warn", label="5432 DENIED", label_pos=(612, 462))

    # --- OT cell (agentless, unmanaged-workload) ---
    c.connector(335, 456, 335, 474, "mgmt")   # routing trunk -> OT bar
    c.plane_bar(60, 474, 840, 30, "data",
                "VMnet3 — Host-only · 'OT Cell' · 10.10.30.0/24 · isolated (no host adapter)")
    c.node_box(355, 516, 250, 78, "data", [
        Line("il-ot01 · 'PLC'", 13, 700, "#111827"),
        Line("Modbus TCP :502", 10, 400, "#374151"),
        Line("AGENTLESS — unmanaged workload", 9.5, 700, "#7c2d12"),
        Line("10.10.30.50", 9.5, 700, "#374151"),
    ], dashed=True)
    # legitimate: win01 (HMI) -> ot01 on 502
    c.connector(765, 446, 585, 516, "alt", label="502", label_pos=(735, 462))

    c.legend(60, 640, [
        ("alt", "Legitimate flow (allowed)"),
        ("warn", "Lateral movement (denied)"),
        ("mgmt", "Routing via il-gw"),
    ])
    c.save(f"{OUT}/chapter-01-lab-topology.svg")


if __name__ == "__main__":
    ch01()
