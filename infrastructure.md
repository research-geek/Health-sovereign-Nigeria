# Infrastructure Baseline

Specifications of the server proposed as the in-country hosting base, taken from the operating system's system information report and PowerShell queries run on the server.

**Last updated:** 2026-12-08

The system name (hostname), IP addresses, serial numbers, and credentials are deliberately excluded from this public document.

## Summary

| Component | Specification |
|---|---|
| Server | HPE ProLiant DL360 Gen9 (1U rack), dual-socket |
| Processing | 2 × Intel Xeon E5-2687W v4, 24 cores / 48 logical processors in total |
| Memory | 96 GB installed (six 16 GB modules); approximately 79.9 GB visible to the operating system |
| Storage | Two logical SSD volumes of approximately 1 TB each (about 2 TB total), with approximately 552 GB free |
| Network | Three 1 Gbps ports teamed (3 Gbps), feeding a Hyper-V virtual switch |
| GPU | None installed. Two PCIe slots reported as available |
| Operating system | Windows Server 2022 Datacenter, with Hyper-V in use |
| Security baseline | Legacy BIOS, Secure Boot unsupported, no TPM, device encryption unavailable, and 2016 firmware |

## 1. Hardware and Platform Specifications

### 1.1 Platform and Firmware

| Item | Specification |
|---|---|
| Model | HPE ProLiant DL360 Gen9 |
| SKU | 755258-B21 |
| Platform Role | Enterprise Server |
| Processor Configuration | 2 processors |
| Processor Model | Intel Xeon E5-2687W v4 |
| Processor Clock Speed | 3.0 GHz |
| Cores per Processor | 12 |
| Logical Processors per Processor | 24 |
| Total Physical Cores | 24 |
| Total Logical Processors | 48 |
| BIOS | HP P89 |
| BIOS Date | 13/09/2016 |
| SMBIOS Version | 2.8 |
| Embedded Controller | 2.82 |
| BIOS Mode | Legacy |
| Secure Boot | Unsupported |
| TPM | Not present (`TpmPresent = False`) |
| Kernel DMA Protection | Off |
| Virtualisation-Based Security | Running |
| Available Virtualisation Security Properties | Base virtualisation support, DMA protection, and APIC virtualisation |
| Configured or Running Security Services | None reported |
| Device Encryption Support | Not available |
| Time Zone | W. Central Africa Standard Time |

### 1.2 Operating System and Virtualisation

| Item | Specification |
|---|---|
| Operating System | Microsoft Windows Server 2022 Datacenter |
| OS Version | 10.0.20348 |
| OS Build | 20348 |
| Hypervisor | Detected |
| Virtual Switch | `vEthernet (Server-Network)` |
| Virtualisation Platform | Hyper-V |

The presence of a Hyper-V virtual switch indicates that Hyper-V is in use on the server. This provides a virtualisation environment for deploying and managing workloads, including Linux-based virtual machines and associated open-source infrastructure services.

## 2. Memory Configuration

| Item | Specification |
|---|---|
| Installed Memory | 96 GB |
| Memory Modules | 6 × 16 GB |
| Reported Module Speeds | Two modules at 2133 MHz and four at 2600 MHz |
| Memory Visible to Operating System | Approximately 79.9 GB |
| Available Memory at Time of Report | Approximately 9.19 GB |
| Total Virtual Memory | Approximately 91.4 GB |
| Available Virtual Memory | Approximately 18.6 GB |
| Page File | Approximately 11.5 GB on `C:` |

The server has 96 GB of physically installed memory, although approximately 79.9 GB is visible to the operating system.

The difference between installed and operating-system-visible memory is a relevant hardware configuration consideration.

The memory modules also operate at different reported speeds, with two modules at 2133 MHz and four at 2600 MHz. Mixed memory speeds may affect the overall memory operating frequency.

The available memory figure represents a snapshot taken when the system information report was generated and should not be interpreted as a long-term utilisation average.

## 3. Storage Configuration

The operating system reports two physical disk devices identified as HP LOGICAL VOLUME. Both are approximately 1 TB SSD volumes and report healthy status.

These are logical volumes presented by the RAID controller. The underlying physical drive configuration and RAID arrangement are not exposed in the available operating system report.

### 3.1 Storage Allocation

| Volume | Description | Total Capacity | Free Space | Utilisation |
|---|---|---:|---:|---:|
| C: | System Volume | Approximately 999.5 GB | Approximately 61.7 GB | Approximately 94% |
| D: | New Volume | Approximately 1,000.2 GB | Approximately 490.1 GB | Approximately 51% |
| **Total** | | **Approximately 2.0 TB** | **Approximately 552 GB** | **Approximately 72%** |

### 3.2 Additional Partitions

The system also contains:

- System Reserved partition: approximately 105 MB.
- Small unlabelled partition: approximately 549 MB.

### 3.3 Storage Considerations

The server provides approximately 2 TB of SSD storage, with approximately 552 GB of currently available space.

The system volume (`C:`) has approximately 6% free space, making storage management particularly important before deploying additional workloads.

The `D:` volume provides approximately 490 GB of available space and represents the primary available storage capacity for additional deployments.

Storage capacity and redundancy are important considerations for the proposed hosting infrastructure, particularly where the platform will handle recordings, transcripts, metadata, and other operational data.

## 4. Network Configuration

The server has multiple embedded network interfaces, with three active 1 Gbps ports configured as a network team.

### 4.1 Network Interface Status

| Network Interface | Status | Link Speed |
|---|---|---|
| Embedded FlexibleLOM 1 Port 2 | Up | 1 Gbps |
| Embedded FlexibleLOM 1 Port 3 | Up | 1 Gbps |
| Embedded FlexibleLOM 1 Port 4 | Up | 1 Gbps |
| Team | Up | 3 Gbps |
| `vEthernet (Server-Network)` | Up | 3 Gbps |
| Embedded FlexibleLOM 1 Port 1 | Disconnected | — |
| Embedded LOM 1 Ports 1–4 | Disconnected | — |

### 4.2 Network Considerations

The three active 1 Gbps interfaces are configured as a team, providing an aggregated network link capacity of 3 Gbps to the Hyper-V virtual switch.

These figures represent internal network link speeds and do not indicate the available internet bandwidth at the hosting location.

Additionally, a 3 Gbps network team does not necessarily provide 3 Gbps throughput for a single connection or transfer. Actual throughput depends on the network teaming configuration, traffic distribution, and connected network infrastructure.

## 5. Expansion and Hardware Upgrade Capacity

The server's reported PCIe expansion slot configuration is as follows:

| Expansion Slot | Status |
|---|---|
| PCI-E Slot 1 | Available |
| PCI-E Slot 2 | Available |
| PCI-E Slot 3 | In Use |

The server has two reported available PCIe expansion slots, providing potential room for additional hardware components.

No dedicated GPU is currently installed.

GPU integration, particularly for AI workloads, would require consideration of the chassis form factor, riser configuration, available power capacity, cooling requirements, and hardware compatibility.

Given the server's 1U rack configuration, GPU deployment may be more practical through a separate compute node, depending on the requirements of the intended workloads.

## 6. Infrastructure Assessment and Observations

### 6.1 Existing Infrastructure Capacity

The existing server provides a foundation for establishing an in-country hosting environment without immediately procuring an entirely new server platform.

Its principal capabilities include:

- Dual Intel Xeon E5-2687W v4 processors.
- 24 physical processing cores and 48 logical processors.
- 96 GB of installed RAM.
- Approximately 2 TB of SSD storage.
- Three active 1 Gbps network interfaces configured as a team.
- Hyper-V virtualisation support.
- Two reported available PCIe expansion slots.

These specifications provide a foundation for hosting a data platform, associated application services, and governance infrastructure within a virtualised environment.

The existing Hyper-V configuration also provides the flexibility to deploy separate virtual machines for different infrastructure components and open-source services.

### 6.2 Storage Capacity and Management

Storage capacity is one of the primary considerations for deploying the proposed infrastructure.

The system currently has approximately 552 GB of free storage, with most of the available capacity residing on the `D:` volume.

The system volume (`C:`) is approximately 94% utilised, leaving limited room for additional applications or system-level storage requirements.

Storage management should therefore prioritise:

- Maintaining sufficient free space on the operating system volume.
- Allocating available storage appropriately across deployed services.
- Monitoring storage consumption as data volumes increase.
- Maintaining reliable backup and recovery arrangements.
- Providing additional storage capacity as the platform's data requirements grow.

The underlying RAID configuration is not visible in the available operating system report. Consequently, the reported logical volume health should not be interpreted as confirmation of the physical storage redundancy arrangement.

### 6.3 Memory Capacity and Utilisation

The server has 96 GB of installed memory, with approximately 79.9 GB visible to Windows Server.

At the time of the system report, approximately 9.19 GB of the visible memory was available, indicating that memory utilisation was relatively high at that particular point.

This is a single system snapshot rather than a sustained workload measurement.

The difference between installed and visible memory is also relevant when planning additional virtual machines and allocating memory to individual infrastructure services.

The mixed memory module speeds represent a minor hardware optimisation consideration.

### 6.4 Security and Firmware Baseline

The existing server configuration has several hardware and firmware security limitations that should be considered before deploying infrastructure intended to process sensitive or operational data.

The reported security baseline includes:

- Legacy BIOS boot mode.
- Secure Boot unsupported.
- No TPM detected.
- Kernel DMA protection disabled.
- Device encryption support unavailable.
- Firmware dated 2016.
- No configured or running virtualisation-based security services reported.

These limitations highlight the need for additional security controls at the infrastructure, operating system, and application levels.

Recommended security measures include:

1. **Firmware Management:** Maintain the server firmware and hardware components using supported HPE firmware updates.

2. **Data Encryption:** Implement appropriate full-disk encryption using a supported configuration that does not depend on an unavailable TPM, or compatible hardware security enhancements where supported.

3. **Application-Level Encryption:** Implement application-level encryption for sensitive information, including appropriate key separation and management. Disk encryption should not be treated as the only layer of data protection.

4. **Access Control:** Use individually assigned administrator accounts rather than shared administrative accounts.

5. **Authentication:** Implement multi-factor authentication for administrative access wherever supported.

6. **Audit and Monitoring:** Maintain appropriate access logs, system activity records, and security monitoring.

7. **Virtualisation Security:** Apply appropriate isolation and access restrictions across virtual machines and hosted services.

### 6.5 Infrastructure Availability and Backup

The available system report establishes the configuration of a single physical server.

This makes infrastructure availability, backup, and disaster recovery important considerations for the proposed hosting environment.

The hosting architecture should incorporate an encrypted backup arrangement at a separate Nigerian location.

The backup infrastructure should support:

- Protection of application data and system configurations.
- Encrypted backup storage.
- Separation between primary hosting and backup infrastructure.
- Recovery of critical services following infrastructure failure.
- Periodic backup integrity and restoration testing.

A geographically separate backup arrangement will provide an additional layer of resilience for the proposed in-country hosting infrastructure.

### 6.6 GPU and Compute Expansion

The server currently has no dedicated GPU.

Although two PCIe slots are reported as available, their availability alone does not establish compatibility with a particular GPU.

The 1U chassis form factor introduces potential limitations around physical dimensions, cooling, and power delivery.

For workloads involving intensive AI model training or GPU-accelerated processing, a separate GPU-equipped compute node may therefore be considered as part of the broader infrastructure architecture.

The existing server can provide the foundation for hosting the core platform services, while specialised compute resources can be introduced according to workload requirements.

## 7. Infrastructure Suitability for the Proposed Hosting Environment

The HPE ProLiant DL360 Gen9 provides an existing physical infrastructure platform with substantial CPU resources, installed memory, SSD storage, and network connectivity.

Its Hyper-V virtualisation environment provides a basis for separating infrastructure services into dedicated virtual machines.

The server can form the foundation of the proposed in-country hosting architecture, particularly for:

- Core data platform services.
- Application and API hosting.
- Database and metadata services.
- Governance and administrative services.
- Supporting open-source infrastructure components.
- Virtualised Linux-based services.
- Internal platform communication and service integration.

The available storage capacity, operating system memory visibility, firmware security baseline, and absence of a dedicated GPU are important considerations in determining the final deployment configuration.

These considerations can be addressed through appropriate resource allocation, infrastructure hardening, storage management, backup architecture, and supplementary compute resources where required.

## 8. Conclusion

The existing HPE ProLiant DL360 Gen9 server provides a physical infrastructure foundation for the proposed in-country hosting environment.

With dual Intel Xeon E5-2687W v4 processors, 24 physical cores, 48 logical processors, 96 GB of installed memory, approximately 2 TB of SSD storage, and a 3 Gbps aggregated network configuration, the server offers a substantial starting point for hosting the proposed data platform and associated infrastructure services.

Its existing Hyper-V configuration also supports a virtualised deployment approach, allowing infrastructure components to be separated and managed through dedicated virtual machines.

However, the current infrastructure baseline identifies several areas requiring consideration, particularly storage headroom, memory visibility, firmware security, data protection, backup arrangements, and specialised compute requirements.

With appropriate infrastructure hardening, resource management, and a geographically separate encrypted backup arrangement, the existing server can serve as the foundation for establishing the proposed in-country hosting infrastructure.
