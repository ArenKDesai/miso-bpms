---
title: "BPM-005 MS-OP-030 MISO Guide to FERC Electric Quarterly Reporting 8080 1"
bpm: "BPM-005"
bpm_title: "Market Settlements"
document: "MS-OP-030"
revision: "r15"
effective_date: "2024-09-01"
pages: 86
source_file: "MS-OP-030-r15_MISO_Guide_to_FERC_Electric_Quarterly_Reporting_(8080_-1) CLEAN.pdf"
source_url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
sha256: "0a4583f647d3004f47176ae8bddd3827c11a2fd251326e80be874693a860721e"
retrieved: "2026-11-19"
---

> Automated Markdown conversion of MISO's official PDF (MS-OP-030-r15_MISO_Guide_to_FERC_Electric_Quarterly_Reporting_(8080_-1) CLEAN.pdf). Figures and some complex tables may not convert perfectly; the original PDF is in `pdf/BPM-005_MS-OP-030_MISO_Guide_to_FERC_Electric_Quarterly_Reporting_8080_1.pdf` in this repository. MISO's Tariff governs over any BPM.

# **_MISO Guide to FERC Electric Quarterly Reporting_**

_(formerly known as Attachment B)_

**_For Operating Days after JAN-05-2009_**

###### **TABLE OF CONTENTS**

|**A             Purpose**..................................................................................................................... 4|
|---|
|**B             Scope**......................................................................................................................... 4|
|**C             FERC Electric Quarterly Reporting**.......................................................................... 4|
|**Transaction Types**............................................................................................................... 4|
|**Directional Netting**............................................................................................................... 5|
|**D**<br>**MISO EQR Process**.......................................................................................................... 5|
|**Monthly EQR Schedule**........................................................................................................ 6|
|**Quarterly EQR Schedule**...................................................................................................... 6|
|**File Naming Conventions**.................................................................................................... 7|
|**E**<br>**MISO Data Dictionary**....................................................................................................... 7|
|**F**<br>**Resource Links**...............................................................................................................13|
|**G**<br>**Appendix**.........................................................................................................................14|
|**Exhibit C- 1: Symbol Definition Used in Exhibits**..........................................................14|
|**C.1** **MISO reported EQR transactions**.......................................................................15|
|**C.1.1** **Day-Ahead MW at an Asset**............................................................................15|
|**Exhibit C- 3: DA 5 MW Sale at L1**................................................................................16|
|**Exhibit C- 4: No DA Transactions Reported**..............................................................17|

|**Exhibit C- 5: DA 110 MW Sale at G1**...........................................................................18|
|---|
|**Exhibit C- 6: DA 50 MW Sale at G1 & 60 MW Sale at G2**...........................................19|
|**C.1.2** **Day-Ahead MW at an Interface**...........................................................................20|
|**Exhibit C- 7: DA 40 MW Sale at I2**...............................................................................20|
|**Exhibit C- 8: DA 100 MW Sale at I2**.............................................................................21|
|**Exhibit C- 9: DA 100 MW Wheel Through Sale at I2**..................................................22|
|**Exhibit C- 10: DA No Transaction Report #1**.............................................................23<br>|
|**Exhibit C- 11: DA 150 MW Sale at I2**...........................................................................24|
|**Exhibit C- 12: DA No Transaction Report #2**.............................................................25|
|**Exhibit C- 13: DA 110 MW Sale at I2**...........................................................................26|
|**Exhibit C- 14: DA 50 MW Sale at I2 & 60 MW Sale at I3**.............................................27|
|**C.1.3** **Day-Ahead MW at a common Commercial Pricing Node**.................................28|
|**Exhibit C- 15: DA 60 MW Sale at O1**...........................................................................28|
|**C.1.4** <br>**Real-Time MW at an Asset**.............................................................................29|
|**Exhibit C- 16: RT -5 MW Sale at G1**............................................................................29|
|**Exhibit C- 17: No RT Transactions Reported Scenario #1**........................................30|
|**Exhibit C- 18: RT -105 MW Sale at G1**........................................................................31|
|**Exhibit C- 19: RT -5 MW Sale at G1 & 5 MW Sale at L1**.............................................32|
|**Exhibit C- 20: RT 5 MW Sale at L1**..............................................................................33|
|**Exhibit C- 21: RT -5 MW Sale at G1 & 5 MW Sale at L1**.........................................34|
|**Exhibit C- 22: RT 5 MW Sale at G1 & 5 MW Sale at L1**..............................................35|
|**Exhibit C- 23: RT -5 MW Sale at G1**............................................................................36|
|**Exhibit C- 24: No RT Transactions Reported Scenario #2**........................................37|
|**Exhibit C- 25: RT -30 MW Sale at L1**...........................................................................38|
|**Exhibit C- 26: RT -10 MW Sale at L1**...........................................................................39|
|**Exhibit C- 27: No RT Transactions Reported Scenario #3**........................................40|
|**Exhibit C- 28: RT 85 MW Sale at L1**............................................................................41|
|**Exhibit C- 29: RT 10 MW Sale at G1**............................................................................42|
|**Exhibit C- 30: RT -15 Sale at G1**..................................................................................43|
|**Exhibit C- 31: RT -65 Sale at G1**..................................................................................44|
|**Exhibit C- 32: RT -15 Sale at G1**..................................................................................45|
|**Exhibit C- 33: RT 85 MW Sale at G1**............................................................................46|
|**Exhibit C- 34: RT 5 MW Sale at G1**.............................................................................47|
|**Exhibit C- 35: RT 15 MW Sale at G1**............................................................................48|
|**Exhibit C- 36: RT -35 MW Sale at G1**..........................................................................49|
|**Exhibit C- 37: RT 80 MW Sale at G2**............................................................................50|
|**Exhibit C- 38: RT -100 MW Sale at G1 & RT 100 MW Sale at L1 & RT 80 MW Sale at**|
|**G2**.................................................................................................................................51|
|**Exhibit C- 39: RT 30 MW Sale at G1 & RT 180 MW Sale at G2**..................................52|
|**C.1.5** **Real-Time MW at an Interface**............................................................................53|

|**Exhibit C- 40: RT -5 MW Sale at I2**..............................................................................54|
|---|
|**Exhibit C- 41: RT -100 MW Sale at I2**..........................................................................55|
|**Exhibit C- 42: RT -10 MW Sale at I2**............................................................................56|
|**Exhibit C- 43: RT 10 MW Sale at I2**.............................................................................57|
|**Exhibit C- 44: RT 20 MW Sale at I2**.............................................................................58|
|**Exhibit C- 45: No RT Transactions Reported #1**........................................................59|
|**Exhibit C- 46: RT 20 MW Sale at I2**.............................................................................60|
|**Exhibit C- 47: RT 100 MW Sale at I2**...........................................................................61|
|**Exhibit C- 48: RT 10 MW Sale at I2**.............................................................................62|
|**Exhibit C- 49: No RT Reportable Transactions #2**.....................................................63|
|**Exhibit C- 50: RT -10 MW Sale at I2 & RT 10 MW Sale at I4**.......................................64|
|**Exhibit C- 51: RT -10 MW Sale at I2**............................................................................65|
|**Exhibit C- 52: RT 10 MW Sale at I2 & RT 10 MW Sale at I4**........................................66|
|**Exhibit C- 53: RT 10 MW Sale at I4**.............................................................................67|
|**Exhibit C- 54: RT 10 MW Sale at I2**.............................................................................68|
|**Exhibit C- 55: RT -5 MW Sale at I2 & RT 5 MW Sale at I4**..........................................69|
|**Exhibit C- 56: RT -5 MW Sale at I2 & a RT -15 MW Sale at I4**....................................70|
|**Exhibit C- 57: No RT Transactions Reported #3**........................................................71|
|**Exhibit C- 58: RT -5 MW Sale at I2, Scenario #1**........................................................72|
|**Exhibit C- 59: RT -5 MW Sale at I2, Scenario #2**........................................................73|
|**Exhibit C- 60: RT 5 MW Sale at I2**...............................................................................74|
|**Exhibit C- 61: RT 10 MW Sale at I4**.............................................................................75|
|**Exhibit C- 62: RT 80 MW Sale at I1 & RT -85 MW Sale at I2**......................................76|
|**Exhibit C- 63: RT -40 MW Sale at I2**............................................................................77|
|**Exhibit C- 64: RT -100 MW Sale at I2**..........................................................................78|
|**Exhibit C- 65: RT 60 MW Sale at I2**.............................................................................79|
|**C.1.6** **Real-Time MW at a common Commercial Pricing Node**...................................80|
|**Exhibit C- 66: RT 40 MW Sale at I2 & RT -40 MW Sale at I3 & RT 20 MW Sale at I4**.81|
|**Exhibit C- 67: RT 20 MW Sale at O4**............................................................................82|
|**Exhibit C- 68: RT 60 MW Sale at O1**............................................................................83|
|**H**<br>**Disclaimer**..............................................................................................................83|
|**I             Revision History**........................................................................................................84|

## **A        Purpose**

This MISO Guide to Federal Energy Regulatory Commission (FERC) Electric Quarterly Reporting defines MISO’s role in reporting sales transactions between Market Participants (MPs) and MISO to MPs for use in the MP’s required FERC Electric Quarterly Reports (ERQs). This document identifies the types of Market transactions that will be reported and how the volumes are determined, as well as MISO’s EQR Process.

## **B          Scope**

These descriptions apply to the Operating Days after January 5, 2009

## **C         FERC Electric Quarterly Reporting**

Since the start of the Energy Markets and continuing with the opening of the Energy and Operating Reserve Markets, MISO has assisted MPs in reporting transactions to  FERC through the MP’s EQRs. However, the main responsibility for the quarterly reporting to FERC under this procedure currently resides with MPs. MISO only reports to MPs transactions that occur between MPs and MISO (MISO Reports). Bilateral transactions continue to be reported by individual parties without MISO assistance. The transactions contained in the MISO Reports involve the MPs net market activity for energy at each node and market activity for Regulating Reserve, Spinning Reserve, Supplemental Reserve, and Short-Term Reserve at each node. The general criteria for determining whether a transaction is included in a MISO Report is summed up in the question: “Is it a sale?” It is not necessary to report both the sale and purchase halves of a transaction.

### **Transaction Types**

- **ENERGY:** Transactions reportable as Energy are derived from the market charge type calculations for Day-Ahead Asset Energy, Real-Time Excessive Energy and Non-Excessive Energy and Day-Ahead, Real-Time Non-Asset Energy & Net Regulation Generation Adjustment.

- **OPERATING RESERVE:** Transactions reportable as Operating Reserve are derived from the market charge type calculations for Day-Ahead & Real-Time Regulating Reserve, Spinning Reserve, Supplemental Reserve, and Short-Term Reserve.

- **UPLIFT** : Make Whole Payments to ensure Revenue Sufficiency for Generators committed by MISO in both the Day-Ahead and Real-Time markets are reportable as Uplift.

### **Directional Netting**

As a rule, since the bilateral transactions for Energy are still reported by the parties, MISO will ‘directionally net’ them from the spot market transactions for Energy at the same node to avoid reporting the same MW twice. Directional netting for EQR reporting closely resembles the methods used in determining the Day-Ahead/Real-Time Energy volumes and the Day-Ahead/Real-Time Administration volumes.

In order to completely understand what directional netting means it is necessary to examine what transaction volumes would be reported in a vast number of scenarios. In some cases, MISO will report net market purchases as ‘negative sales’. Negative sales occur only in Real-Time, and are defined as net Real-Time market purchases where there were reportable sales in the Day-Ahead. In general, negative sales occur when injection obligations from the Day-Ahead market are not met in Real-Time by NonExcessive Energy injection, Financial Schedules, or a combination of the two.

## **D MISO EQR Process**

MISO agreed to assist MPs with their required quarterly reporting to FERC by generating reports documenting transactions between MPs and MISO.  MISO does not assume any responsibility for filing the quarterly reports discussed herein with FERC – this obligation continues to reside with the MPs.  MISO’s role is to help streamline the process by supplying the MPs with data already available to the Market Settlements (MS) application.  A discussed in Section C above, Only Net-Sale (MP to MISO) transactions are recorded by MISO for this purpose in addition to SCUC and RAC Make Whole Payments made by MISO to MPs.

Internally, the MISO EQR procedure is a three-step process in which (1) MISO Reports (EQR csv files) are generated, (2) MISO Reports are posted to the portal, and (3) notifications are sent to Market Participants.

The execution timeline adopted for this functionality dictates that EQR-relevant data is to be saved from MS during the S14 and S105 settlements (currently considered to be the “final” scheduled settlement).  At the time of the S14 (14 days after the actual Operating Date (OD)), the saved EQR data is considered new data.  At the time of the S105 (105 days after the OD) settlement the original EQR data is replaced with data produced at this settlement.  As a product of this new functionality, MS is capable of producing either a preliminary report for all ODs in a calendar month once all ODs have undergone the S14 settlement or the quarterly report once all ODs in the quarter have undergone the S105 settlement.

- **NOTE** : The data in these reports provided by MISO to MPs IS NOT ready at that point to be submitted to FERC as an EQR.  MS does not have possession of some of the required information in a compliant FERC EQR (for example: company names, DUNS numbers, tariff reference, etc).

### **Monthly EQR Schedule**

Monthly EQR posting typically occurs on the 15th of the month (or within a few days depending on holidays, weekends, etc.) and provides reports for the previous month. For example, the January EQR report would be posted on February 15th. However, if that date falls on a weekend, it may be posted on the 16th-18th.

### **Quarterly EQR Schedule**

Files created by MISO will be accessible via the Web Portal. EQR files created for each month use data from the S14 settlement run, and quarterly files use data from the S105 settlement run.

|**Quarter**|**EQR Post Date**|**Months in Quarter**|
|---|---|---|
|1|July 15|January, February, March|
|2|October 15|April, May, June|

|3<br>January 15|July, August, September|
|---|---|
|4<br>April 15|October, November, December|

### **File Naming Conventions**

The following conventions are applied to file names for monthly and quarterly EQR reports:

###### **Monthly:**

EQR_<AO NAME>_<RUN DATE YYYYMMDD>_<TIME 000000>_M_<MONTH AND YEAR MMYYYY>

**_Example_** _:_ _<mark>EQR</mark>_ <mark>_</mark> <AO NAME>_ _<mark>20230616_000936_M_052023</mark>_

###### **Quarterly:**

EQR_<AO NAME>_<RUN DATE YYYYMMDD>_<TIME 000000>_Q_<QUARTER AND YEAR YYYY>

**_Example_** _:_ _<mark>EQR</mark>_ <mark>_</mark> <AO NAME>_ _<mark>20230417_151916_Q_Q42022</mark>_

## **E MISO Data Dictionary**

The following report columns are the standard fields found in all EQR reports. These can also be found detailed in the <u>FERC EQR Data Dictionary. All fields detailed below are required.</u>

|**FERC**|**Field Name**|**Description**|**Data Type/**|**Participant Action**|
|---|---|---|---|---|
|**Field**<br>**#**<br>45|Transaction|A unique sequence within|**Value**<br>Concatenated|None|
||Unique ID|the file consisting of one|“T” plus||
|||record for each transaction|month in MM||

|||record that must be included<br>in an EQR for a given<br>quarter. A new transaction<br>record must be used every<br>time a price changes in a<br>sale.|format, plus<br>row record<br>number||
|---|---|---|---|---|
|46|Seller<br>Company<br>Name|The name of the company<br>that is authorized to make<br>sales.The name must match<br>the one provided as a<br>Seller’s “Company Name” in<br>Field 2 of the ID Data.|Seller’s<br>registered<br>asset owner<br>name at<br>MISO (100<br>characters)|Participant may need to<br>modify selling name if it does<br>not match the one used<br>when they defined the<br>contract.|
|47|Customer<br>Company<br>Name|Name of the purchaser:<br>“MIDCONTINENT<br>INDEPENDENT SYSTEM<br>OPERATOR, INC”|Name of the<br>purchaser (70<br>characters)|None; MISO will populate|
|48|FERC Tariff<br>Reference|This is the individual tariff<br>reference for the entity that<br>makes the sale.|Name of tariff<br>(60<br>characters)|Participant must fill in the<br>name of their tariff.|
|49|Contract<br>Service<br>Agreement<br>ID|Unique identifier given to<br>each service agreement that<br>can be used by the Seller to<br>produce the agreement, if<br>requested. The identifier<br>may be the number assigned<br>by FERC for those service<br>agreements that have been<br>filed and approved by the<br>Commission, or it may be<br>generated as part of an<br>internal identification system.|Contract ID<br>(30<br>characters)|Participant must fill in unique<br>identifier assigned by FERC.|
|50|Transaction<br>Unique<br>Identifier|Concatenated value of<br>1 - “MISO_” plus<br>2 - “DA_” for a Day-Ahead<br>Market related transaction or<br>“RT_” for a Real-Time<br>Market related transaction<br>(Refer to Product Name|Unique<br>reference<br>number<br>assigned by<br>seller (24<br>characters)|MISO uses special logic to<br>identify transactions for REG<br>and STR. For REG, use<br>_CAP, _ADD, _MWP, and<br>_UDP. FERC does not have<br>a product type for STR and|

|||cross reference tab) plus<br>3 - the month number in MM<br>format and row sequential<br>number used in the<br>TRANSACTION_UNIQUE_I<br>D||uses SUPP, so STR must be<br>inserted.|
|---|---|---|---|---|
|51|Transaction<br>Begin Date|First date and time the<br>product is sold during the<br>quarter.|Trade Date,<br>Hour<br>Beginning,<br>formatted as<br>YYYYMMDD<br>HHMM. HH is<br>00 - 23. MM<br>is always 00.|None|
|52|Transaction<br>End Date|Last date and time the<br>product is sold during the<br>quarter.|Trade Date,<br>Hour Ending,<br>formatted as<br>YYYYMMDD<br>HHMM. HH is<br>00 - 23. MM<br>is always 59.|None|
|53|Trade Date|The date upon which the<br>parties made the legally<br>binding agreement on the<br>price of a transaction.|For DA<br>transactions,<br>use Trade<br>Date minus<br>one day.<br>For RT<br>transactions,<br>use Trade<br>Date.|None|
|54|Exchange/<br>Brokerage<br>Service|If a broker service is used to<br>consummate or effectuate a<br>transaction, the term<br>“Broker” shall be provided. If<br>an exchange is used, the<br>specific exchange that is<br>used shall be selected from<br>the Commission-provided|Name of<br>Broker (50<br>characters)|Participant must fill in name<br>of broker|

|55|Type of Rate|list.<br>If the price is the result of an<br>RTO/ISO market or the sale<br>is made to the RTO/ISO.|"RTO/ISO"<br>(10<br>characters)|None; MISO populates|
|---|---|---|---|---|
|56|Time Zone|The time zone in which the<br>sales will be made under the<br>contract.|Time zone (2<br>characters)|None; MISO populates with<br>“ES”|
|57|Point of<br>Delivery<br>Balancing<br>Authority<br>(PODBA)|The registered Balancing<br>Authority (formerly called<br>NERC Control Area)<br>abbreviation used in OASIS<br>applications.|LBA of the<br>CPNode in<br>#58 (50<br>characters)|None; MISO populates|
|58|Point of<br>Delivery<br>Specific<br>Location<br>(PODSL)|The specific location at<br>which the product is<br>delivered. If receipt occurs at<br>a trading hub, a<br>standardized hub name must<br>be used.|CPNode (50<br>characters)|None; MISO populates with<br>CPNode on transaction|
|59|Class Name|Dynamic data description:<br>F- Firm<br>NF- NonFirm<br>UP- UnitPowerSale<br>BA- BillingAmount<br>N/A-NonApplicable<br>Static Data: F|Text (4<br>characters)|None; MISO populates with<br>“**F”**|
|60|Term Name|Power sales transactions<br>with durations of one year or<br>greater are<br>long-term. Transactions with<br>shorter durations are short-<br>term.|Text (4<br>characters)|None; MISO populates with<br>**“ST”**|
|61|Increment<br>Name|This column will be<br>populated with 5, 15, H, D, M<br>or Y, depending on the|Text (4<br>characters)|None: MISO populates with<br>“**H”**|

|||billing line item.<br>5 = Five-Minute<br>15 = Fifteen-Minute<br>H = Hourly<br>D = Daily<br>M = Monthly<br>Y = Yearly<br>N/A – not applicable|||
|---|---|---|---|---|
|62|Increment<br>Peaking<br>Name|**1**. The product described<br>was sold during Peak and<br>Off-Peak hours.**2**. The<br>product described was sold<br>only during those hours<br>designated as off-peak at the<br>point of delivery.**3**. The<br>product described was sold<br>only during those hours<br>designated as off-peak at the<br>point of delivery.**4**. To be<br>used only when the other<br>available increment peaking<br>names do not apply.|"P" for Peak<br>"OP" for Off-<br>Peak<br>Value based<br>on<br>Transaction<br>Begin Date<br>and FERC<br>definition of<br>Peak and Off-<br>Peak hours.<br>(4 characters)|None; MISO populates|
|63|Product<br>Name|Description of product being<br>offered. Based on Charge<br>Type. Refer to Product<br>Name cross reference tab|Text (50)<br>characters|None|
|64|Transaction<br>Quantity|The quantity of the product<br>in this transaction record. "1”<br>if Product Name is "UPLIFT"<br>or the calculated net energy<br>sale for all other Product<br>Names. Refer to Product<br>Name cross reference tab.|NUMBER(17)<br>_With up to 4_<br>_decimals_|None|
|65|Price|Actual price charged for the<br>product per unit. The price<br>reported cannot be averaged|NUMBER(17)<br>_With up to 6_<br>_decimals_|None|

|||or otherwise aggregated. For<br>UPLIFT Product Name, the<br>hourly RSG Make Whole<br>Payment. For other Product<br>Names, the commercial<br>node LMP or MCP. Refer to<br>Product Name cross<br>reference tab.|||
|---|---|---|---|---|
|66|Rate Units|Measure appropriate to the<br>price of the product sold.<br>“FLAT RATE” for UPLIFT<br>Product Name. “$/MWH” for<br>other Product Names<br>(except NRGA).<br>Refer to Product Name cross<br>reference tab.|Text (10<br>characters)|None|
|67|Standardized<br>Quantity|For product names energy,<br>capacity, and booked out<br>power only. Specify the<br>quantity in MWh if the<br>product is energy or booked<br>out power and specify the<br>quantity in MW-month if the<br>product is capacity or<br>booked out power. For<br>Product Name ENERGY<br>only.**Set equal to #64**<br>**Transaction Quantity**|NUMBER(17)<br>_With up to 4_<br>_decimals_|None|
|68|Standardized<br>Price|For product names energy,<br>capacity, and booked out<br>power only. Specify the price<br>in $/MWh if the product is<br>energy or booked out power<br>and specify the price in<br>$/MW-month if the product is<br>capacity or booked out<br>power. For Product Name|NUMBER(17)<br>_With up to 6_<br>_decimals_|None|

|||ENERGY only.**Set equal to**<br>**#65 Price.**|||
|---|---|---|---|---|
|69|Total<br>Transmission<br>Charge|Payments received for<br>transmission services when<br>explicitly identified.|NUMBER(17)<br>_With up to 2_<br>_decimals_|None; MISO will populate<br>with “zero”|
|70|Total<br>Transaction<br>Charge|This is a calculated field.<br>Transaction Quantity (FERC<br>field 64), times Price (FERC<br>field 65), plus Total<br>Transmission Charge (FERC<br>field 69)|NUMBER(17)<br>_With up to 2_<br>_decimals_|If the quantity, price and<br>transmission are zero, the<br>record should not be<br>reported to FERC.<br>If price is zero and quantity<br>or transmission are not<br>equal zero, report zero to<br>FERC.|

## **F Resource Links**

- <u>FERC EQR Overview</u>

- <u>FERC EQR Change Logs</u>

- <u>FERC EQR FAQs</u>

- <u>FERC EQR Templates</u>

- <u>FERC EQR Report Viewer</u>

- <u>EQR Filing Page</u>

- <u>MISO Stakeholder Engagement</u>

- <u>About MISO Market Settlements</u>

- <u>About MISO Transmission Settlements</u>

## **G Appendix**

**Exhibit C- 1: Symbol Definition Used in Exhibits**

#### **C.1 MISO reported EQR transactions**

**C.1.1 Day-Ahead MW at an Asset**

The following exhibits provide examples of MISO reporting scenarios for Day-Ahead MW at an Asset.

###### **Exhibit C- 3: DA 5 MW Sale at L1**

**Exhibit C- 4: No DA Transactions Reported**

###### **Exhibit C- 5: DA 110 MW Sale at G1**

**Exhibit C- 6: DA 50 MW Sale at G1 & 60 MW Sale at G2**

#### **C.1.2 Day-Ahead MW at an Interface**

The following exhibits provide examples of MISO reporting scenarios for Day-Ahead MW at an Interface.

###### **Exhibit C- 7: DA 40 MW Sale at I2**

**Exhibit C- 8: DA 100 MW Sale at I2**

**Exhibit C- 9: DA 100 MW Wheel Through Sale at I2**

**Exhibit C- 10: DA No Transaction Report #1**

###### **Exhibit C- 11: DA 150 MW Sale at I2**

**Exhibit C- 12: DA No Transaction Report #2**

###### **Exhibit C- 13: DA 110 MW Sale at I2**

**Exhibit C- 14: DA 50 MW Sale at I2 & 60 MW Sale at I3**

###### **C.1.3 Day-Ahead MW at a common Commercial Pricing Node**

The following exhibits provide examples of MISO reporting scenarios for Day-Ahead MW at a common Commercial Pricing Node (CPNode).

###### **Exhibit C- 15: DA 60 MW Sale at O1**

##### **C.1.4 Real-Time MW at an Asset**

The following exhibits provide examples of MISO reporting scenarios for Real-Time MW at an Asset.

###### **Exhibit C- 16: RT -5 MW Sale at G1**

**Exhibit C- 17: No RT Transactions Reported Scenario #1**

###### **Exhibit C- 18: RT -105 MW Sale at G1**

**Exhibit C- 19: RT -5 MW Sale at G1 & 5 MW Sale at L1**

###### **Exhibit C- 20: RT 5 MW Sale at L1**

**Exhibit C- 21: RT -5 MW Sale at G1 & 5 MW Sale at L1**

**Exhibit C- 22: RT 5 MW Sale at G1 & 5 MW Sale at L1**

**Exhibit C- 23: RT -5 MW Sale at G1**

**Exhibit C- 24: No RT Transactions Reported Scenario #2**

**Exhibit C- 25: RT -30 MW Sale at L1**

**Exhibit C- 26: RT -10 MW Sale at L1**

**Exhibit C- 27: No RT Transactions Reported Scenario #3**

###### **Exhibit C- 28: RT 85 MW Sale at L1**

**Exhibit C- 29: RT 10 MW Sale at G1**

**Exhibit C- 30: RT -15 Sale at G1**

**Exhibit C- 31: RT -65 Sale at G1**

**Exhibit C- 32: RT -15 Sale at G1**

**Exhibit C- 33: RT 85 MW Sale at G1**

###### **Exhibit C- 34: RT 5 MW Sale at G1**

**Exhibit C- 35: RT 15 MW Sale at G1**

**Exhibit C- 36: RT -35 MW Sale at G1**

###### **Exhibit C- 37: RT 80 MW Sale at G2**

###### **Exhibit C- 38: RT -100 MW Sale at G1 & RT 100 MW Sale at L1 & RT 80 MW Sale at G2**

**Exhibit C- 39: RT 30 MW Sale at G1 & RT 180 MW Sale at G2**

###### **C.1.5 Real-Time MW at an Interface**

The following exhibits provide examples of MISO reporting scenarios for Real-Time MW at an Interface.

Effective Date: SEP-01-2024

###### **Exhibit C- 40: RT -5 MW Sale at I2**

**Exhibit C- 41: RT -100 MW Sale at I2**

###### **Exhibit C- 42: RT -10 MW Sale at I2**

###### **Exhibit C- 43: RT 10 MW Sale at I2**

###### **Exhibit C- 44: RT 20 MW Sale at I2**

###### **Exhibit C- 45: No RT Transactions Reported #1**

###### **Exhibit C- 46: RT 20 MW Sale at I2**

###### **Exhibit C- 47: RT 100 MW Sale at I2**

###### **Exhibit C- 48: RT 10 MW Sale at I2**

**Exhibit C- 49: No RT Reportable Transactions #2**

**Exhibit C- 50: RT -10 MW Sale at I2 & RT 10 MW Sale at I4**

###### **Exhibit C- 51: RT -10 MW Sale at I2**

**Exhibit C- 52: RT 10 MW Sale at I2 & RT 10 MW Sale at I4**

**Exhibit C- 53: RT 10 MW Sale at I4**

**Exhibit C- 54: RT 10 MW Sale at I2**

**Exhibit C- 55: RT -5 MW Sale at I2 & RT 5 MW Sale at I4**

**Exhibit C- 56: RT -5 MW Sale at I2 & a RT -15 MW Sale at I4**

**Exhibit C- 57: No RT Transactions Reported #3**

**Exhibit C- 58: RT -5 MW Sale at I2, Scenario #1**

**Exhibit C- 59: RT -5 MW Sale at I2, Scenario #2**

###### **Exhibit C- 60: RT 5 MW Sale at I2**

###### **Exhibit C- 61: RT 10 MW Sale at I4**

**Exhibit C- 62: RT 80 MW Sale at I1 & RT -85 MW Sale at I2**

###### **Exhibit C- 63: RT -40 MW Sale at I2**

###### **Exhibit C- 64: RT -100 MW Sale at I2**

###### **Exhibit C- 65: RT 60 MW Sale at I2**

###### **C.1.6 Real-Time MW at a common Commercial Pricing Node**

**Exhibit C- 66: RT 40 MW Sale at I2 & RT -40 MW Sale at I3 & RT 20 MW Sale at I4**

The following exhibits provide examples of MISO reporting scenarios for Real-Time MW at a common CPNode.

**Exhibit C- 67: RT 20 MW Sale at O4**

**Exhibit C- 68: RT 60 MW Sale at O1**

## **H           Disclaimer**

This document is prepared for informational purposes only to support the application of the provisions of the MISO Tariff and the services provided thereunder. MISO may revise or terminate this document at any time at its discretion without notice. While every effort will be made by MISO to update this document and inform its users of changes as soon as practicable, it is the user’s responsibility to ensure you are using the most recent version of this document in conjunction with the MISO Tariff and other applicable documents, including, but not limited to, the applicable NERC Reliability

Standards. Nothing in this document shall be interpreted to contradict, amend, or supersede the MISO Tariff, and MISO is not responsible for any reliance on this document by others, or for any errors or omissions or misleading information contained herein. In the event of a conflict between this document, including any definitions, and either the Tariff or a NERC standard, the Tariff or NERC Reliability Standard shall prevail. In the event of a conflict between the Tariff and the NERC standard, the Tariff shall prevail until or unless the Commission orders otherwise. Any perceived conflicts or questions should be directed to the Legal Department.

## **I             Revision History**

|**Doc Number**|**Description**|**Revised by:**|**Effective Date**|
|---|---|---|---|
|MS-OP-030-r15|Annual Review completed. No additional<br>updates necessary.|E. Fjellman|SEP-01-2024|
|MS-OP-030-r14|Annual Review completed.|E. Fjellman|SEP-01-2023|
|MS-OP-030-r13|Annual Review completed. No additional<br>updates necessary.|E. Fjellman|SEP-08-2022|
|MS-OP-030-r12|Annual Review completed. No additional<br>updates necessary.|E. Fjellman|AUG-12-2021|
|MS-OP-030-r11|Annual Review completed. No additional<br>updates necessary.|E. Fjellman|JUN-16-2020|
|MS-OP-030-r10|Annual Review completed. No additional<br>updates necessary.|E. Fjellman|JUN-14-2019|
|MS-OP-030-r9|Annual Review completed. No additional<br>updates necessary.|E. Fjellman|JUN-01-2018|

|MS-OP-030-r8|Annual Review completed. No additional<br>updates necessary.|E. Fjellman|JUN-01-2017|
|---|---|---|---|
|MS-OP-030-r7|Annual Review completed. No<br>additional updates necessary.|E. Fjellman|JUN-01-2016|
|MS-OP-030-r6|Annual Review completed. No<br>additional updates necessary.|E. Fjellman|MAR-31-2015|
|MS-OP-030-r5|Annual Review completed. No<br>additional updates necessary.|O. Kacmar|MAR-31-2014|
|MS-OP-030-r4|Annual review completed.<br>·<br>No content changes<br>·<br>Updated exhibit numbers<br>Due to manual error in revision numbering<br>‘a’, ‘b’, and ‘c’ were added to distinguish<br>versions of revision 2.|B. Selear|MAR-01-2013|
|MS-OP-030-r3|Annual review completed. No content<br>changes|B. Selear|JAN-12-2012|
|MS-OP-030-<br>r2c|MISO rebranding changes|B. Selear|JAN-06-2010|
|MS-OP-030-<br>r2b|Annual review completed 12/30/2010.<br>No content changes. Format change to<br>section C.1.6 title only.|E. Fjellman|JAN-06-2010|

Effective Date: SEP-01-2024

|MS-OP-030-<br>r2a|Annual Review.<br>·<br>Removed Issue Date<br>column in Revision History per<br>Controlled Documents<br>·<br>Changed all BPM-MS-<br>001 references to BPM-005 per<br>Controlled Documents<br>No additional updates necessary.|E. Fjellman|JAN-06-2010|
|---|---|---|---|
|MS-OP-030-r1|Add descriptions of reported EQR data<br>types to Section C|D. Croy|JAN-06-2009|
|MS-OP-030|Establish separate Controlled<br>Document instead of BPM Attachment<br>B; Update for ASM|R. Terry|JAN-06-2009|
