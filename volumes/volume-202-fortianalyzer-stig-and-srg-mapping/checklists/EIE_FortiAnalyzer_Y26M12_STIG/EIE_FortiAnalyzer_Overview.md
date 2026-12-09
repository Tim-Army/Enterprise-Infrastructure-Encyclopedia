# EIE FortiAnalyzer Lab Benchmarks: Overview

Package EIE_FortiAnalyzer_Y26M12_STIG, made by make-xccdf.py from the SRG requirement labs of the Enterprise Infrastructure Encyclopedia (<https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia>).

**These are lab benchmarks, not STIGs. DISA has not reviewed them.** DISA publishes no STIG for FortiAnalyzer. Each benchmark holds the requirements of one SRG, with the steps of the lab that tests each one as its check text and its fix text.

## Benchmarks in this package

The package follows the STIG packages of DISA for a product that falls under several SRGs, such as the Cisco IOS XE Switch package with its NDM, L2S, and RTR STIGs: one benchmark for each SRG, each with its own identifier, version, and release.

| Benchmark | SRG | Identifier | Version | Rules | CAT I | CAT II | CAT III | Lab chapter |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EIE FortiAnalyzer CLS Lab Benchmark | Central Log Server SRG | `EIE_FortiAnalyzer_CLS` | V1R1 | 60 | 8 | 36 | 16 | Volume CCII, Chapter 03 |
| EIE FortiAnalyzer NDM Lab Benchmark | Network Device Management SRG | `EIE_FortiAnalyzer_NDM` | V1R1 | 5 | 2 | 3 | 0 | Volume CCII, Chapter 04 |

Total: 65 rules in 2 benchmark(s). A requirement that two SRGs share is a rule of each benchmark, as in the STIG packages of DISA.

## How to make one checklist with every benchmark

1. Unzip the package. In STIG Viewer 3, open the STIG Library and import each `*-xccdf.xml` file of the package.
2. Create one checklist and select every benchmark of this package for it. STIG Viewer 3 holds them as the STIGs of one checklist, side by side, as it holds the STIGs of a Cisco switch.
3. Fill in the asset (the host name and the addresses of the device), and review each rule with its lab.

`make-ckl.py` writes such a checklist from the results file of the Lab Selector: one checklist for each device, with every benchmark as a STIG of its own (`<device>_EIE_FortiAnalyzer_Y26M12.cklb`).

## Files

- one `*-xccdf.xml` file for each benchmark above
- `EIE_FortiAnalyzer_Overview.md`: this file
- `EIE_FortiAnalyzer_Revision_History.md`: the releases of each benchmark
