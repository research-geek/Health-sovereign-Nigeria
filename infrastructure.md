# Infrastructure baseline

Specifications recorded on **2026-12-07** from the system information report of the server proposed as the in-country hosting base. The system name (hostname), IP addresses, serial numbers and credentials are deliberately left out of this public file.

## Specification as reported

| Item                                   | Value                                                                                                                                                                                                                    |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Model                                  | HPE ProLiant DL360 Gen9 (1U rack server), SKU 755258-B21                                                                                                                                                                 |
| System type                            | x64-based, platform role: enterprise server                                                                                                                                                                              |
| Processor                              | Intel Xeon E5-2687W v4, 2997 MHz, 12 cores / 24 logical processors. **The report lists this processor twice**, so the server may be dual-socket (24 cores / 48 logical processors in total). **[Confirm socket count.]** |
| Installed memory                       | 96.0 GB                                                                                                                                                                                                                  |
| Memory visible to the operating system | 79.9 GB (about 16 GB not visible, see observations)                                                                                                                                                                      |
| Available memory at time of report     | 9.19 GB                                                                                                                                                                                                                  |
| Virtual memory                         | 91.4 GB total, 18.6 GB available                                                                                                                                                                                         |
| Page file                              | 11.5 GB at `C:\pagefile.sys`                                                                                                                                                                                             |
| GPU                                    | None                                                                                                                                                                                                                     |
| Operating system                       | Microsoft Windows Server 2022 Datacenter, version 10.0.20348, build 20348                                                                                                                                                |
| Boot device                            | `\Device\HarddiskVolume1`                                                                                                                                                                                                |
| Firmware                               | HP BIOS P89 dated 13/09/2016, SMBIOS 2.8, embedded controller 2.82                                                                                                                                                       |
| BIOS mode                              | Legacy                                                                                                                                                                                                                   |
| Secure Boot                            | Unsupported                                                                                                                                                                                                              |
| Kernel DMA protection                  | Off                                                                                                                                                                                                                      |
| Virtualisation-based security          | Running. Available properties: base virtualisation support, DMA protection, APIC virtualisation. No security services reported as configured or running                                                                  |
| Device encryption support              | Not available                                                                                                                                                                                                            |
| Hypervisor                             | Detected (Hyper-V features are not displayed in the report)                                                                                                                                                              |
| Time zone                              | W. Central Africa Standard Time                                                                                                                                                                                          |

## Observations

**Useful as a starting point**

- A real server in Nigeria with a substantial amount of memory and a 12-core (possibly 24-core) Xeon, so a small platform can be hosted without new capital spending.
- Windows Server 2022 with a hypervisor present can run Linux guest virtual machines, so the open-source tools in this design remain available.

**Gaps we plan to address** (these become work items, not footnotes)

- **Memory pressure.** About 9.19 GB of 79.9 GB visible memory was available when the report was taken, so roughly 89% was in use at that moment. This is a single snapshot, not a load measurement. A migration needs headroom, so measure typical load first (see below).
- **About 16 GB of installed memory is not visible to the operating system** (96.0 GB installed, 79.9 GB total). Possible reasons include memory reserved by the hypervisor or firmware, a memory protection mode, or a faulty or misconfigured module. **[Check the populated memory modules and server management logs.]**
- **Weak baseline for sensitive data.**
  - Legacy BIOS mode, with Secure Boot unsupported.
  - Kernel DMA protection off.
  - Device encryption reported as not available.
  - Firmware from 2016.
  - **Plan:** update firmware where HPE support allows, enable full-disk encryption (for example BitLocker if a TPM is present, or an alternative), and add application-level encryption with split keys so disk encryption is not the only protection. **[Check HPE's support status for the Gen9 generation.]**
- **GPU fit.** A 1U DL360 has limited space and power for GPU cards. If benchmarks justify GPU work, we expect it to be a separate node. **[Verify against HPE riser and power options before committing.]**

## Not in the report (to be filled in)

The system information report does not include storage, network, TPM or PCIe details. Fill these in:

| Question                                                                     | Answer  |
| ---------------------------------------------------------------------------- | ------- |
| Storage capacity, type (SSD/HDD) and RAID layout                             | **[ ]** |
| TPM present and version                                                      | **[ ]** |
| Network adapters and link speed                                              | **[ ]** |
| Internet bandwidth and ISP redundancy at the site                            | **[ ]** |
| Backup in place today (what, where, how often, last restore test)            | **[ ]** |
| Power backup (UPS runtime, generator, solar)                                 | **[ ]** |
| Cooling and physical security of the room                                    | **[ ]** |
| Who has administrator access today                                           | **[ ]** |
| Who owns the server (organisation) and how hosting for SRHIN would be agreed | **[ ]** |

Commands that give most of the missing technical details (run in PowerShell as administrator):

```powershell
Get-CimInstance Win32_ComputerSystem | Select NumberOfProcessors, NumberOfLogicalProcessors
Get-CimInstance Win32_PhysicalMemory | Select BankLabel, Capacity, Speed
Get-PhysicalDisk | Select FriendlyName, MediaType, Size, HealthStatus
Get-Volume | Select DriveLetter, FileSystemLabel, Size, SizeRemaining
Get-NetAdapter | Select Name, LinkSpeed, Status
Get-Tpm
Get-CimInstance Win32_SystemSlot | Select SlotDesignation, CurrentUsage
```

## Current load (measure over at least 7 days)

| Metric                      | Average             | Peak                     |
| --------------------------- | ------------------- | ------------------------ |
| CPU utilisation             | **[ ]%**            | **[ ]%**                 |
| Memory in use               | **[ ]%**            | **[ ]%**                 |
| Storage used / total        | **[ ] TB / [ ] TB** | growth per month **[ ]** |
| Network throughput          | **[ ] Mbps**        | **[ ] Mbps**             |
| Uptime over the period      | **[ ]%**            |                          |
| Workloads currently running | **[ ]**             |                          |

How we measured: **[Performance Monitor data collector set, dates]**.

## Sizing the migration (to complete after the above)

- Size of data to migrate: **[ ] TB** (recordings, transcripts, metadata).
- Expected growth per month: **[ ]**.
- Target availability: **[ ]%**, with a tested restore from encrypted backup at a second Nigerian site.
- Power budget for the server room under load, and the runtime the battery or solar backup must cover: **[ ]**.
