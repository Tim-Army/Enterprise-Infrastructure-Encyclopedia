# EIE FortiSwitch Lab Benchmarks: Overview

Package EIE_FortiSwitch_Y26M12_STIG, made by make-xccdf.py from the SRG requirement labs of the Enterprise Infrastructure Encyclopedia (<https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia>).

**These are lab benchmarks, not STIGs. DISA has not reviewed them.** DISA publishes no STIG for FortiSwitch. Each benchmark holds the requirements of one SRG, with the steps of the lab that tests each one as its check text and its fix text.

## Benchmarks in this package

The package follows the STIG packages of DISA for a product that falls under several SRGs, such as the Cisco IOS XE Switch package with its NDM, L2S, and RTR STIGs: one benchmark for each SRG, each with its own identifier, version, and release.

| Benchmark | SRG | Identifier | Version | Rules | CAT I | CAT II | CAT III | Lab chapter |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EIE FortiSwitch L2S Lab Benchmark | Layer 2 Switch SRG | `EIE_FortiSwitch_L2S` | V1R1 | 33 | 1 | 28 | 4 | Volume CCI, Chapter 04 |
| EIE FortiSwitch NDM Lab Benchmark | Network Device Management SRG | `EIE_FortiSwitch_NDM` | V1R1 | 53 | 10 | 43 | 0 | Volume CCI, Chapter 05 |
| EIE FortiSwitch RTR Lab Benchmark | Router SRG | `EIE_FortiSwitch_RTR` | V1R1 | 92 | 8 | 57 | 27 | Volume CCI, Chapter 06 |

AAA Services SRG is not in this package. The AAA Services SRG applies to the AAA server, not the switch. The Cisco IOS XE Switch package of DISA has NDM, L2S, and RTR STIGs only. It is archived in `EIE_FortiSwitch_archive`.

Total: 178 rules in 3 benchmark(s). A requirement that two SRGs share is a rule of each benchmark, as in the STIG packages of DISA.

## How to make one checklist with every benchmark

1. Unzip the package. In STIG Viewer 3, open the STIG Library and import each `*-xccdf.xml` file of the package.
2. Create one checklist and select every benchmark of this package for it. STIG Viewer 3 holds them as the STIGs of one checklist, side by side, as it holds the STIGs of a Cisco switch.
3. Fill in the asset (the host name and the addresses of the device), and review each rule with its lab.

`make-ckl.py` writes such a checklist from the results file of the Lab Selector: one checklist for each device, with every benchmark as a STIG of its own (`<device>_EIE_FortiSwitch_Y26M12.cklb`).

## Files

- one `*-xccdf.xml` file for each benchmark above
- `EIE_FortiSwitch_Overview.md`: this file
- `EIE_FortiSwitch_Revision_History.md`: the releases of each benchmark
