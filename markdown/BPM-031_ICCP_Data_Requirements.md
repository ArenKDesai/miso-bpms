---
title: "BPM-031 ICCP Data Requirements"
bpm: "BPM-031"
bpm_title: "ICCP Data Requirements"
document: "BPM-031"
revision: "r22"
effective_date: "2026-03-31"
pages: 24
source_file: "BPM-031-r22_ICCP_Data_Requirements_CLEAN.pdf"
source_url: "https://cdn.misoenergy.org/BPM-031%20ICCP%20Data%20Requirements165746.zip"
sha256: "2d67489f3831dbae2b3a7e4e2cef3bf2783496ce636ee27d6b7928ed00d10b14"
retrieved: "2026-11-19"
---

> Automated Markdown conversion of MISO's official PDF (BPM-031-r22_ICCP_Data_Requirements_CLEAN.pdf). Figures and some complex tables may not convert perfectly; the original PDF is in `pdf/BPM-031_ICCP_Data_Requirements.pdf` in this repository. MISO's Tariff governs over any BPM.

**Manual No. 031**

# **_Business Practices Manual ICCP Data Requirements_**

## **Disclaimer**

This document is prepared for informational purposes only, to support the application of the provisions of the Tariff and the services provided thereunder. MISO may revise or terminate this document at any time at its discretion without notice. While every effort will be made by MISO to update this document and inform its users of changes as soon as practicable, it is the responsibility of the user to ensure use of the most recent version of this document in conjunction with the Tariff and other applicable documents, including, but not limited to, the applicable North American Electric Reliability Corporation (NERC) Standards. Nothing in this document shall be interpreted to contradict, amend, or supersede the Tariff. MISO is not responsible for any reliance on this document by others, or for any errors or omissions or misleading information contained herein. In the event of a conflict between this document, including any definitions, and either the Tariff, NERC Standards, or NERC Glossary, the Tariff, NERC Standards, or NERC Glossary shall prevail. In the event of a conflict between the Tariff and the NERC Standards, or NERC Glossary, the Tariff shall prevail until or unless the Federal Energy Regulatory Commission (FERC) orders otherwise. Any perceived conflicts or questions should be directed to the Legal Department.

## **Revision History**

|**Doc Number**|**Description**|**Revised by:**|**Effective Date**|
|---|---|---|---|
|BPM-031-r22|Annual review completed. Added due<br>date for data submittals in section 2.2.1|M. Sutton|MAR-31-2026|
|BPM-031-r21|Clarification to status information<br>regarding On Regulation Test Flag and<br>UDE Flag|J. Phillips|JUL-1-2025|
|BPM-031-r20|Addition of UDE information and<br>requirements. Annual review completed:<br>minor formatting changes.|R.Garg<br>J. Phillips|MAR-1-2025|
|BPM-031-r19|Annual review completed: minor<br>formatting changes.|J. Phillips|MAY-1-2024|
|BPM-031-r18|Annual Review. Completed compliance<br>review. Removed Storage Energy<br>Resources (SER) references with phase<br>out of resource type. Updated MISO<br>Model Manager and modeling contact<br>information.|J. Phillips|JUN-09-2023|
|BPM-031 -r17|Add Electric Storage Resource (ESR)<br>requirements and yearly review|K. Mitchell|APR-01-2022|
|BPM-031 -r16|Remove DRR1 as ICCP is no longer used<br>for data telemetry.|K. Mitchell|SEP-01-2021|
|BPM-031-r15|Annual Review Completed|K. Mitchell|APR-01-2021|
|BPM-031-r14|Annual Review Completed|K. Mitchell|APR-01-2020|
|BPM-031-r13|Annual Review Completed|K. Mitchell|APR-01-2019|
|BPM-031-r12|Annual Review Completed<br>Changed document from RTO-SPEC-005<br>(Reliability Operarating Procedure) to a<br>BPM.|K. Mitchell|APR-01-2018|
|RTO-SPEC-005 v11|Removed IRO-002-4:R1 reference from<br>procedure. Controlled Document Owner<br>approval on file.|K. Mitchell|SEP-15-2017|
|RTO-SPEC-005 v10|Updated Compliance References.<br>Controlled Document Owner approval on<br>file.|K. Mitchell|AUG-04-2017|

|RTO-SPEC-005 v9|Annual Review. Completed Compliance<br>Review. Controlled Document Owner<br>approval on file.|K. Mitchell|JAN-13-2017|
|---|---|---|---|
|RTO-SPEC-005 v8|Updated language in Section 3.1.2<br>regarding manual overrides. Controlled<br>Document Owner approval on file.|K. Mitchell|MAY-13-2017|
|RTO-SPEC-005 v7|Annual Review. Completed Compliance<br>Review. Reliability data requirements<br>moved to RTO-SPEC-006. Controlled<br>Document Owner approval on file.|K. Mitchell|JAN-29-2016|
|RTO-SPEC-005 v6|Annual Review. Completed Compliance<br>Review. Updates for the Bi-directional<br>EAR enhancements. Controlled<br>Document Owner approval on file.|K. Mitchell|FEB-06-2015|
|RTO-SPEC-005 v5|Updates to DRR2 requirements for DRE<br>modifications which become effective<br>December 1, 2014. Controlled Document<br>Owner approval on file.|K. Mitchell|AUG-15-2014|
|RTO-SPEC-005 v4|Annual review. Completed Compliance<br>Review. Added NERC Standard reference<br>endnotes and Compliance Review section<br>at the end of the specification. Controlled<br>Document Owner approval on file.|K. Mitchell|MAY-02-2017|
|RTO-SPEC-005 v3|Annual review, include new market<br>measurements, and AMP measurements|K. Mitchell|APR-19-2017|
|RTO-SPEC-005 v2|Add use of ISN network, generation<br>status breaker requirement, and removal<br>of market limit measurements|K. Mitchell|NOV-03-2017|
|RTO-SPEC-005 v1|Incorporate additional AGC design<br>requirements|K. Mitchell|MAR-26-2017|

|**Conten**|**ts**|
|---|---|
|1.<br>Intro|duction ......................................................................................................................... 6|
|1.1|Purpose of the MISO Business Practices Manuals ..................................................... 6|
|1.2|Business Practices Manual Overview ......................................................................... 6|
|1.2.1|Purpose .................................................................................................................. 6|
|1.2.2|Scope ..................................................................................................................... 6|
|1.3|References ................................................................................................................. 7|
|2.<br>Relat|ed Procedures ............................................................................................................ 8|
|2.1|Required Real-Time Data Transfer Rates and Data Integrity ...................................... 8|
|2.1.1|Description .............................................................................................................. 8|
|2.1.2|Data Integrity .......................................................................................................... 8|
|2.1.3|Reliability Data requirements .................................................................................. 9|
|2.2|Notification Requirements ........................................................................................... 9|
|2.2.1|Description .............................................................................................................. 9|
|2.3|Real-time Ancillary Service Market Output Data ......................................................... 9|
|2.3.1|Description .............................................................................................................. 9|
|2.3.2|Purpose .................................................................................................................10|
|2.3.3|Communications Network ......................................................................................10|
|2.3.4|Communications Protocol ......................................................................................10|
|2.3.5|Validation ...............................................................................................................10|
|2.3.6|Error Handling .......................................................................................................10|
|2.3.7|Data Format ...........................................................................................................11|
|2.4 Rea|l-time Market Input Data ............................................................................................19|
|2.4.1|Description .............................................................................................................19|
|2.4.2|Purpose .................................................................................................................19|
|2.4.3|Communications Network ......................................................................................19|
|2.4.4|Communications Protocol ......................................................................................19|
|2.4.5|Validation ...............................................................................................................19|
|2.4.6|Error Handling .......................................................................................................19|
|2.4.7|Data Format ...........................................................................................................21|
|3.<br>Cont|acts ............................................................................................................................24|

### **1. Introduction**

This introduction to the Midcontinent Independent System Operator, Inc. (MISO) _Business Practices Manual (BPM) for ICCP Data Requirements_ includes basic information about this BPM and the other MISO BPMs. The first section (Section 1.1) of this Introduction provides information about the MISO BPMs. The second section (Section 1.2) is an introduction to this BPM. The third section (Section 1.3) identifies other documents in addition to the BPMs, which can be used by the reader as references when reading this BPM.

### **1.1 Purpose of the MISO Business Practices Manuals**

The BPMs developed by MISO provide background information, guidelines, business rules, and processes established by MISO for the operation and administration of the MISO markets, provisions of transmission reliability services, and compliance with the MISO settlements, billing, and accounting requirements. A complete list of MISO BPMs is available for reference through MISO’s website.

### **1.2 Business Practices Manual Overview**

#### **1.2.1 Purpose**

The purpose of this document is to document the Inter-Control Center Communications Protocol (ICCP) data exchange specification information for all participants with MISO. The participants can use this document to configure ICCP node data exchange link information. This document describes the data, frequency requirements, and naming conventions for MISO ICCP data exchanged in support of a MISO Local Balancing Authority (LBA) and /or market participant.

#### **1.2.2 Scope**

Participants familiar with the ICCP standards used commonly throughout the Eastern Interconnection should be able to read and understand this document. Market system background information in this document as it pertains to the policies and procedures of MISO is very limited and people requiring information in these areas should either refer to the Market business rules or the business practice documents.

### **1.3 References**

Other reference information related to this BPM includes:

|**Name**<br>**Date**|**Author**|**Description**|
|---|---|---|
|TASE.2 ICCP Standard|International<br>Electrotechnical<br>Commission<br>(IEC)|International standard<br>for ICCP protocol|
|RTO-SPEC-006|MISO|Defines real-time data<br>requirements|

### **2. Related Procedures**

### **2.1 Required Real-Time Data Transfer Rates and Data Integrity 2.1.1 Description**

To support the Balancing Authority (BA) function at MISO, the data scan rate needs to be at a high periodicity. The following diagram shows the required data transfer rates from MISO to the Local Balancing Authority (LBA)/Market Participant (MP) and vice-versa. These are the scan rates between MISO and the LBA/MP. The actual physical scan rate to the device is defined by the owner of the data.

<!-- Start of picture text -->
LBA EMS<br>See (a) below<br>LBA ICCP<br>See (b) below<br>MISO ICCP<br>See (a) below<br>MISO EMS<br><!-- End of picture text -->

(a) Analog transfer rate from EMS to ICCP node:  2 seconds or less

(a) Status transfer rate from EMS to ICCP node:  RBE or 2 seconds

(b) Ancillary analog transfer rate to/from LBA to MISO:  2 seconds or less

(b) Ancillary status transfer rate to/from LBA to MISO:  RBE or 2 seconds

#### **2.1.2 Data Integrity**

Any MISO members who are unable to supply the requested data at the specified scan rates must work with MISO to establish an agreeable data definition and transfer rate. Each MISO member

is responsible for determining data quality indicators for all data transmitted to MISO. Both failed individual values and any value calculated using a failed point must be flagged. At times, state estimated values may suffice for an interim period but this transition must be quality coded. However, when a point fails for an extended period, a manual update/override of the point’s value is necessary to keep the data as accurate as possible or when requested by MISO operations for reliable monitoring of the MISO system. Per SO-P-AOP-00-216 ICCP Data Failure, overridden Energy Management System (EMS) source data has specific requirements for updating the MISO Reliability Coordinator (RC) to ensure the integrity of the Bulk Electric System (BES).

#### **2.1.3 Reliability Data requirements**

The MISO reliability data requirements are defined in the MISO Reliability Data Specification RTO-SPEC-006. The modeling standards defined in this specification apply to these measurements as well.

### **2.2 Notification Requirements**

#### **2.2.1 Description**

For each of the data definition sections defined below, the physical network model modifications and associated parameters must be sent to the MISO modeling team at least six (6) months prior to energization. The associated ICCP measurements for the modifications must be sent to the MISO modeling team at least one (1) month prior to testing. In addition, ICCP data for any ICCP update not coinciding with an EMS model update, must be submitted four (4) business days before the scheduled ICCP update. For updates coinciding with MISO’s quarterly EMS model updates, ICCP data must be submitted no later than two (2) weeks before the update. Data definitions with a Point Type of Analog are Real32 with Quality and those with a Point Type of Status are State with Quality.  MISO Model Manager (MMM) is designated as the tool of record and data submitters will utilize Model Change Requests (MCRs) to submit accurate data modeling representation to MISO.

### **2.3 Real-time Ancillary Service Market Output Data**

#### **2.3.1 Description**

MISO is responsible for sending appropriate data that is required for the Ancillary Service Market System. This data is described below and includes the required periodicity. These measurements are sent for all market resources of at least 5 MW.

#### **2.3.2 Purpose**

This output information is required for real-time ancillary service market operation of the MISO region. The XXXX in the table below refers to the LBA name (if not four (4) characters, padded with underscores. The YYYY refers to the individual generator where the LBA needs to have the appropriate mapping table which is provided by MISO. The YYYY mapping is consistent across multiple measurement types. MISO defines the XXXX and YYYY mappings. The table also indicates which Market Participants (MPs) receive the listed measurement:

- LBA - Local Balancing Authority

- TO - Transmission Operator

- ORP - Operating Reserve Provider

- DRR2 - Type II DRR provider

- EAR - External Asynchronous Provider

- DIR - Dispatchable Intermittent Resource

- ESR – Electric Storage Resource

#### **2.3.3 Communications Network**

The measurements defined in this section are received using the ICCP protocol over the MISO Wide Area Network (WAN).

#### **2.3.4 Communications Protocol**

The ICCP protocol being used for this transfer is TASE.2 ICCP Block1 and Block2.

#### **2.3.5 Validation**

MISO uses a Bilateral table modeling to confirm the ICCP connection.

#### **2.3.6 Error Handling**

Refer to TASE.2 ICCP manuals for the standard error codes with the protocol.

ICCP Data Requirements Business Practices Manual BPM-031-r22 <u>Effective Date: MAR-31-2026</u>

#### **2.3.7 Data Format**

|Point Name|Measurement<br>Available to:|MISO Object Name|Point<br>Type<br>STATE/<br>ANALOG|Periodicity<br>(secs)|Description|
|---|---|---|---|---|---|
|UDS Solve Date|LBA, ORP,<br>DRR2, EAR,<br>DIR, ESR|MISO_APPROVED_UDS_DA<br>TE|Analog|4|Indicates the target date for the current<br>approved UDS case. Date format is year,<br>month, day as real32 (eg: 06/13/2003 is<br>0030613.00). Time Zone is EST.|
|UDS Solve Time|LBA, ORP,<br>DRR2, EAR,<br>DIR, ESR|MISO_APPROVED_UDS_TIM<br>E|Analog|4|Indicates the target time for the current<br>approved UDS case. Time format is hour,<br>minute, second as real32 (eg: 7:33:00am<br>is 73300.00 and 3:16:00pm is 151600.00).<br>Time Zone is EST.|
|Dispatch Target<br>Energy<sup>**1**</sup>|LBA, ORP,<br>DRR2, DIR,<br>ESR|MISO_XXXX_DISPATCH_TA<br>RGET_YYYY|Analog|4|Indicates the desired resource or Type II<br>DRR dispatch target for energy|
||EAR|MISO_XXXX_TARGET_EAR|Analog|4|Indicates the desired EAR dispatch target<br>for energy.. The desired target can be<br>negative when exporting out of MISO.|
|Hourly Integrated<br>Export Dispatch<br>Target Instruction|EAR|MISO_XXXX_EAR_EXP_DSP<br>H_HR_INTG|Analog|4|Current hourly integrated exports value of<br>EAR dispatch instruction|
|Hourly Integrated<br>Import Dispatch<br>Target Instruction|EAR|MISO_XXXX_EAR_IMP_DSP<br>H_HR_INTG|Analog|4|Current hourly integrated imports value of<br>EAR dispatch instruction|

> 1 This measurement is available via an XML payload to use as a backup measurement for unit dispatch in the event that ICCP communications are lost. Dispatching entity is to not switch to using XML unless directed by the MISO Control Room. It is recommended that the Dispatching entity implement the XML listener using the Internet and MISO WAN but if only one is implemented, then use the Internet option.

|Point Name|Measurement<br>Available to:|MISO Object Name|Point<br>Type<br>STATE/<br>ANALOG|Periodicity<br>(secs)|<br>Description|
|---|---|---|---|---|---|
|Dispatch status for<br>the resource from<br>the last UDS<br>solution|LBA, ORP,<br>DRR2, DIR,<br>ESR|MISO_XXXX_UNIT_STATUS_<br>YYYY|Analog|4|Indicates the control mode of the unit or<br>Type II DRR from the current approved<br>UDS solution:<br>0 – offline<br>{indicates resource not available to the<br>market}<br>1 – online, not regulating<br>{indicates resource is available for<br>dispatch target for energy and/or<br>contingency reserves)<br>2 – online, regulating<br>{indicates resource is available for<br>regulation, dispatch target for energy, and<br>contingency reserves)<br>3 – off control<br>{indicates resource is online but off<br>control – setpoint is an echo of the current<br>MW reading)|
|Cleared spinning<br>reserves|LBA, ORP,<br>DRR2, ESR|MISO_XXXX_CLR_SPIN_RS<br>V_GN_YYYY|Analog|4|The amount of spinning reserves cleared<br>for this unit or Type II DRR from the<br>current approved UDS solution.|
||EAR|MISO_XXXX_CLR_SPIN_RS<br>V_EAR|Analog|4|The amount of spinning reserves cleared<br>for this EAR from the current approved<br>UDS solution.|
|Cleared<br>supplemental<br>reserves|LBA, ORP,<br>DRR2, ESR|MISO_XXXX_CLR_SUPP_RS<br>V_GN_YYYY|Analog|4|The amount of supplemental reserves<br>cleared for this unit or Type II DRR from<br>the current approved UDS solution.|
||EAR|MISO_XXXX_CLR_SUPP_RS<br>V_EAR|Analog|4|The amount of supplemental reserves<br>cleared for this EAR from the current<br>approved UDS solution.|

|Point Name|Measurement<br>Available to:|MISO Object Name|Point<br>Type<br>STATE/<br>ANALOG|Periodicity<br>(secs)|Description|
|---|---|---|---|---|---|
|Cleared Regulation|LBA, ORP,<br>DRR2, ESR|MISO_XXXX_CLR_GN_REG_<br>YYYY|Analog|4|The amount of regulation cleared for this<br>unit or Type II DRR from the current<br>approved UDS solution. This is a bi-<br>directional value.|
||EAR|MISO_XXXX_CLR_EAR_REG|Analog|4|The amount of regulation cleared for this<br>EAR from the current approved UDS<br>solution. This is a bi-directional value.|
|Deployed Spinning<br>Reserves|LBA, ORP,<br>DRR2, ESR|MISO_XXXX_DPL_SPIN_RSV<br>_GN_YYYY|Analog|4|The amount of deployed spinning reserves<br>included in the unit or Type II DRR setpoint<br>signal from the last MISO AGC cycle.|
||EAR|MISO_XXXX_DPL_SPIN_RSV<br>_EAR|Analog|4|The amount of deployed spinning reserves<br>included in the EAR setpoint signal from<br>the last MISO AGC cycle.|
|Deployed online<br>Supplemental<br>Reserves|LBA, ORP,<br>DRR2, ESR|MISO_XXXX_DPL_OLSUP_R<br>SV_GN_YYYY|Analog|4|The amount of deployed online<br>supplemental reserves included in the<br>resource or Type II DRR setpoint signal<br>from the last MISO AGC cycle.|
||EAR|MISO_XXXX_DPL_OLSUP_R<br>SV_EAR|Analog|4|The amount of deployed online<br>supplemental reserves included in the EAR<br>setpoint signal from the last MISO AGC<br>cycle.|
|Deployed offline<br>Supplemental<br>Reserves|LBA, ORP,<br>DRR2, ESR|MISO_XXXX_DPL_OFSUP_R<br>SV_GN_YYYY|Analog|4|The amount of deployed offline<br>supplemental reserves included in the unit<br>or Type II DRR setpoint signal from the last<br>MISO AGC cycle. The signal to start this<br>unit is when the deployed value exceeds<br>zero(0). It is recommended that a<br>deadband of 0.5mw be used for the<br>indication.|

|Point Name|Measurement<br>Available to:|MISO Object Name|Point<br>Type<br>STATE/<br>ANALOG|Periodicity<br>(secs)|Description|
|---|---|---|---|---|---|
|Deployed Regulation|LBA, ORP,<br>DRR2, ESR|MISO_XXXX_DPL_GN_REG_<br>YYYY|Analog|4|The amount of deployed regulation<br>included in the resource or Type II DRR<br>setpoint signal from the last MISO AGC<br>cycle. This is a bi-directional value.|
||EAR|MISO_XXXX_DPL_EAR_REG|Analog|4|The amount of deployed regulation<br>included in the EAR setpoint signal from<br>the last MISO AGC cycle. This is a bi-<br>directional value.|
|Ramped Regulation<br>Mileage Metric|LBA, ORP,<br>DRR2, EAR,<br>ESR|MISO_XXXX_REGMILAGE_M<br>ETRIC_YYYY|Analog|4|Ramped Regulation Mileage calculation<br>which determines if requested regulation is<br>provided.<br>NOTE: This is for settlements only|
|On regulation test<br>flag|LBA, ORP,<br>DRR2, EAR,<br>ESR|MISO_XXXX_ON_REG_TEST<br>_YYYY|Status|RBE|Indicates if MISO is going to be grading<br>this resource for this period<br>1 – not being graded<br>2 – being graded|
|Real-time control<br>setpoint|LBA, ORP,<br>DRR2, DIR,<br>ESR|MISO_XXXX_RT_SIG_GN_Y<br>YYY|Analog|4|The real-time control setpoint for this<br>resource or Type II DRR which includes<br>the dispatch target for energy, spinning<br>reserves, supplemental reserves, and<br>regulation.|
||EAR|MISO_XXXX_RT_SIG_EAR|Analog|4|The real-time control setpoint for this EAR<br>which includes the dispatch target for<br>energy, spinning reserves, supplemental<br>reserves, and regulation.|

|Point Name|Measurement<br>Available to:|MISO Object Name|Point<br>Type<br>STATE/<br>ANALOG|Periodicity<br>(secs)|Description|
|---|---|---|---|---|---|
|Permissive blocking<br>up|LBA, ORP,<br>DRR2, DIR,<br>ESR|MISO_XXXX_PERM_BLK_UP<br>_YYYY|Status|RBE|Status indicates that this resource/Type II<br>DRR is currently being blocked in the<br>positive direction by the MISO AGC.|
||EAR|MISO_XXXX_PERM_BLK_UP<br>_EAR|Status|RBE|Status indicates that this External<br>Asynchronous Resource (EAR) is currently<br>being blocked in the positive direction by<br>the MISO AGC.|
|Permissive blocking<br>down|LBA, ORP,<br>DRR2, DIR,<br>ESR|MISO_XXXX_PERM_BLK_DO<br>WN_YYYY|Status|RBE with<br>a 10<br>minute<br>integrity<br>scan|Status indicates that this resource/Type II<br>DRR is currently being blocked in the<br>negative direction by the MISO AGC.|
||EAR|MISO_XXXX_PERM_BLK_DO<br>WN_EAR|Status|RBE with<br>a 10<br>minute<br>integrity<br>scan|Status indicates that this External<br>Asynchronous Resource (EAR) is currently<br>being blocked in the negative direction by<br>the MISO AGC.|
|Regulation<br>Maximum limit|LBA, ORP,<br>DRR2, ESR|MISO_XXXX_REG_MAX_LIM<br>_YYYY|Analog|4|The regulation maximum limit used by the<br>current approved UDS solution for this<br>resource or Type II DRR.|
||EAR|MISO_XXXX_EAR_REG_MA<br>X_LIM|Analog|4|The regulation maximum limit used by the<br>current approved UDS solution for this<br>EAR.|
|Regulation Minimum<br>limit|LBA, ORP,<br>DRR2, ESR|MISO_XXXX_REG_MIN_LIM_<br>YYYY|Analog|4|The regulation minimum limit used by the<br>current approved UDS solution for this<br>resource or Type II DRR.|
||EAR|MISO_XXXX_EAR_REG_MIN<br>_LIM|Analog|4|The regulation minimum limit used by the<br>current approved UDS solution for this<br>EAR. This limit can be negative for export<br>capability.|

|Point Name|Measurement<br>Available to:|MISO Object Name|Point<br>Type<br>STATE/<br>ANALOG|Periodicity<br>(secs)|<br>Description|
|---|---|---|---|---|---|
|Economic Maximum<br>limit|LBA, ORP,<br>DRR2, DIR,<br>ESR|MISO_XXXX_ECO_MAX_LIM<br>_YYYY|Analog|4|The economic maximum limit used by the<br>current approved UDS solution for this<br>resource or Type II DRR.|
||EAR|MISO_XXXX_EAR_ECO_MA<br>X_LIM|Analog|4|The economic maximum limit used by the<br>current approved UDS solution for this<br>EAR.|
|Economic Minimum<br>limit|LBA, ORP,<br>DRR2, DIR,<br>ESR|MISO_XXXX_ECO_MIN_LIM_<br>YYYY|Analog|4|The economic minimum limit used by the<br>current approved UDS solution for this<br>resource or Type II DRR.|
||EAR|MISO_XXXX_EAR_ECO_MIN<br>_LIM|Analog|4|The economic minimum limit used by the<br>current approved UDS solution for this<br>EAR. This limit can be less than or equal to<br>zero(0) for export capability.|
|MISO ACE|LBA, TO|MISO_ACE|Analog|4|The MISO ACE as of the last AGC cycle.|
|MISO Load|LBA, TO|MISO_LOAD|Analog|4|The total MISO Load as of the last AGC<br>cycle.|
|MISO Total WIND|LBA, TO|MISO_TOTAL_WIND_GEN|Analog|4|The total MISO wind generation|
|Echo of resource<br>output|LBA, ORP,<br>DRR2, DIR,<br>ESR|MISO_XXXX_ECHO_GN_YY<br>YY|Analog|4|The last received resource measurement<br>for each resource or Type II DRR as<br>processed by the MISO AGC. The<br>participant can monitor that MISO has<br>received the last supplied signal as a<br>health check.|
||EAR|MISO_XXXX_ECHO_EAR|Analog|4|The last received external asynchronous<br>resource (EAR) measurement as<br>processed by the MISO AGC. The<br>participant can monitor that MISO has<br>received the last supplied signal as a<br>health check.|

|Point Name|Measurement<br>Available to:|MISO Object Name|Point<br>Type<br>STATE/<br>ANALOG|Periodicity<br>(secs)|Description|
|---|---|---|---|---|---|
|Echo of meter error<br>correction value|LBA|MISO_XXXX_METER_ERR_C<br>ORR|Analog|4|The last received meter error correction<br>measurement as processed by the MISO<br>AGC. The participant can monitor that<br>MISO has received the last supplied signal<br>as a health check.|
|Uninstructed<br>Deviation<br>Enhancement|LBA, ORP,<br>DRR2, DIR|MISO_XXXX_UDE_YYYY|Status|4|A per-unit manual override UDE flag.<br>UDEFlag = 1: Generation Resource may<br>generate above Setpoint. ESRs will always<br>be 0.<br>UDEFlag = 2: Generation Resource are<br>recommended or required to follow<br>dispatch signal, depending on reason<br>code.|

|Point Name|Measurement<br>Available to:|MISO Object Name|Point<br>Type<br>STATE/<br>ANALOG|Periodicity<br>(secs)|Description|
|---|---|---|---|---|---|
|Uninstructed<br>Deviation<br>Enhancement<br>Reason Code|LBA, ORP,<br>DRR2, DIR|MISO_XXXX_UDER_YYYY|Analog|4|A reason code of 0 is equivalent to null or<br>N/A which is the default. ESRs will always<br>be 0.<br>UDEReasonCode = 1: A Generation<br>Resource is using the Market Participant<br>provided forecast instead of MISOs<br>forecast.<br>UDEReasonCode = 2: A Generation<br>Resource is lower help for any binding or<br>OPERATOR SELECTED non-binding<br>constraint.<br>UDEReasonCode = 3: A Generation<br>Resource is being economically<br>dispatched down.<br>UDEReasonCode = 4: A Generation<br>Resource is being capped (Operator or MP<br>put a limit on Ecomax).<br>UDEReasonCode = 5: A Generation<br>Resource is being MRD (manual<br>redispatch).<br>UDEReasonCode = 6: Operator override of<br>UDE flag for an individual Generation<br>Resource for reliability|

### **2.4 Real-time Market Input Data**

#### **2.4.1 Description**

The MISO is responsible for receiving appropriate data that is required for the Ancillary Service Market System. This data is described below and includes the required periodicity. The table also indicates which MPs need to supply the stated measurement:

- LBA - Local Balancing Authority

- ORP - Operating Reserve Provider

- DRR2 - Type II DRR provider

- EAR - External Asynchronous Provider

- DIR - Dispatchable Intermittent Resource

- ESR – Electric Storage Resource

From the LBA perspective, internal is within the MISO market footprint and external is outside the MISO market footprint where indicated. Positive values indicate LBA exports. Negative values indicate LBA imports. All market resources at least 5 MW or greater must provide this information via ICCP.

#### **2.4.2 Purpose**

These input measurements are required for real time market operation of the MISO market footprint.

#### **2.4.3 Communications Network**

The measurements defined in this section are transmitted using the ICCP protocol over the MISO WAN.

#### **2.4.4 Communications Protocol**

The ICCP protocol being used for this transfer is TASE.2 ICCP Block1 and Block2.

#### **2.4.5 Validation**

MISO uses a Bilateral table modeling to confirm the ICCP connection.

#### **2.4.6 Error Handling**

Refer to TASE.2 ICCP manuals for the standard error codes with the protocol.

#### **2.4.7 Data Format**

|Point Name|Measurement<br>Required<br>from:|Market Participant’s Object Name|Point Type<br>STATE/<br>ANALOG|Periodicity<br>(secs)|Description|
|---|---|---|---|---|---|
|Unit Control<br>Mode|LBA, ORP,<br>DRR2, DIR,<br>ESR|Per resource|Analog|2|Indicates the current control mode of<br>the unit or Type II DRR:<br>0 – offline<br>{indicates resource not available to<br>the market}<br>1 – online, not regulating<br>{indicates resource is available for<br>dispatch target for energy and/or<br>contingency reserves}<br>2 – online, regulating<br>{indicates resource is available for<br>regulation, dispatch target for energy,<br>and contingency reserves – does not<br>apply to DIRs}<br>3 – off control<br>{indicates resource is online but off<br>control}|
|Resource<br>metered output –<br>MW|LBA, ORP,<br>EAR, DIR,<br>ESR|Per resource|Analog|2|The metered MW output for the<br>resource which can be net or gross.|
|Resource<br>metered output –<br>MVar|LBA, ORP,<br>EAR, DIR,<br>ESR|Per resource|Analog|2|The metered MVar output for the<br>resource which can be net or gross.|
|Resource<br>generator<br>breaker|LBA, ORP,<br>EAR, DIR,<br>ESR|Per resource|Status|RBE|Generator breaker status for resource|
|Type II DRR<br>actual net load|DRR2|Per resource|Analog|2|The actual net metering for the Type II<br>DRR load which is expected to be a<br>negative value.|

|Point Name|Measurement<br>Required<br>from:|Market Participant’s Object Name|Point Type<br>STATE/<br>ANALOG|Periodicity<br>(secs)|Description|
|---|---|---|---|---|---|
|Type II DRR<br>Daily Net CR<br>Deployment|DRR2|Per resource|Analog|2|Amount of contingency reserve<br>deployed by the Type II DRR in MWh<br>for the current market day. Must reset<br>to zero(0) at midnight EST.|
|Type II DRR<br>Daily Net Reg<br>Deployment|DRR2|Per resource|Analog|2|Amount of net regulating reserve<br>deployed by the Type II DRR in MWh<br>for the current market day. Value can<br>be positive or negative. Must rest to<br>zero(0) at midnight EST.|
|Battery Storage<br>Level|ESR|Per Resource|Analog|2|The remaining storage level (State of<br>Charge/SOC) in MWhrs|
|Current Filtered<br>Area Non-<br>Conforming Load|LBA||Analog|2|LBA’s current filtered non-conforming<br>load.|
|Area Load<br>Forecast for 15-<br>minute ahead<br>(non-conforming)|LBA||Analog|2|LBA’s 15-minute short-term load<br>forecast which is a MW value<br>averaged over a 5-minute period.|
|Instantaneous<br>EAR instruction<br>that participant is<br>supplying to it’s<br>ACE control|EAR||Analog|2|Current instantaneous value of real-<br>time EAR setpoint instruction that<br>participant is using for its AREA<br>control (only applies to EAR<br>transactions)|
|Aggregated<br>instantaneous<br>Net Dynamic<br>Schedules by<br>interface|LBA|Single measurement by interface|Analog|2|The summation of all instantaneous<br>dynamic schedules by interface (both<br>internal and external) for the LBA.|

|Point Name|Measurement<br>Required<br>from:|Market Participant’s Object Name|Point Type<br>STATE/<br>ANALOG|Periodicity<br>(secs)|Description|
|---|---|---|---|---|---|
|Aggregated<br>dynamic<br>schedules for 15-<br>minutes ahead|LBA||Analog|2|LBA’s 15-minutes ahead dynamic<br>schedule forecast|
|Aggregated Net<br>External Hourly<br>Tie-line meter<br>error correction|LBA||Analog|hourly|The summation of all net tie line meter<br>error correction values for the LBA that<br>are external to the MISO market<br>footprint. This measurement is used<br>as an input to the IME portion of the<br>ACE equation.|
|Aggregated<br>metered Tie-line<br>totals by<br>interface|LBA|Single measurement by interface|Analog|2|The summation of all metered tie lines<br>by interface (both internal and<br>external) for the LBA.|
|Aggregated<br>unmetered Tie<br>line totals by<br>interface|LBA|Single measurement by interface|Analog|2|The summation of all unmetered tie<br>lines by interface (both internal and<br>external) for the LBA.|
|Hourly tie-line<br>accumulator|LBA|Single measurement by external<br>tie line|Analog|Hourly|The hourly accumulator measurement<br>for each external tie line. LBA to<br>define the hourly accumulator offset<br>when each of these measurements<br>are available.|
|Echo resource<br>setpoint<br>measurement|LBA, ORP,<br>DRR2, DIR,<br>ESR|Per resource|Analog|2|Echo the received setpoint for each<br>resource which allows MISO to verify<br>that the setpoint was received.|

### **3. Contacts**

Questions regarding the contents of this document should be directed to the Model Engineering team by email to <u>ModelEngineering@misoenergy.org</u>

Any required application documents must be mailed to the following address:

MISO Attention: Model Engineering 720 City Center Drive Carmel, IN 46032
