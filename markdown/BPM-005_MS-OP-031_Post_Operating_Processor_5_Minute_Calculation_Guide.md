---
title: "BPM-005 MS-OP-031 Post Operating Processor 5 Minute Calculation Guide"
bpm: "BPM-005"
bpm_title: "Market Settlements"
document: "MS-OP-031"
revision: "r49"
effective_date: "2026-11-11"
pages: 168
source_file: "MS-OP-031-r49 Post Operating Processor 5 Minute Calculation Guide CLEAN.pdf"
source_url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip?v=20261119161200"
sha256: "8317d5ac26fe21763707683360793519e767ec29b52317ffb7773f7e55e164c0"
retrieved: "2026-12-02"
---

> Automated Markdown conversion of MISO's official PDF (MS-OP-031-r49 Post Operating Processor 5 Minute Calculation Guide CLEAN.pdf). Figures and some complex tables may not convert perfectly; the original PDF is in `pdf/BPM-005_MS-OP-031_Post_Operating_Processor_5_Minute_Calculation_Guide.pdf` in this repository. MISO's Tariff governs over any BPM.

# **_Post Operating Processor 5 Minute Calculation Guide_**

||**TABLE OF CONTENTS**|
|---|---|
|**A.** **Purpo**|**se .............................................................................................................................. 6**|
|**B.** **Scop**|**e .................................................................................................................................. 6**|
|**C.** **Acron**|**yms and Definitions ................................................................................................. 6**|
|C.1|Acronyms ................................................................................................................. 6|
|C.2|Definitions ................................................................................................................26|
|**D.** **Calcu**|**lations ...................................................................................................................... 29**|
|D.1|Resource Load Profiled Volume (RES_LP_VOL**) ..................................................29|
|D.1.1|Calculation Overview ........................................................................................29|
|D.2|Hourly Net Regulation Adjustment Amount (RT_ASM_NRGA*) ...............................31|
|D.2.1|Calculation Overview ........................................................................................32|
|D.3|Excessive/Non-Excessive/Deficient Energy .............................................................33|
|D.3.1|Threshold Overview ..........................................................................................33|
|D.3.2|Failure to Follow Dispatch Flag (FFDF): ...........................................................37|
|D.3.3|Excessive Energy Price (EXP**) .......................................................................40|
|D.3.4|Excessive Withdrawal Price (EWP**) ...............................................................42|
|D.3.5|Failure to Follow Dispatch Charge (FFDF_CHi) ................................................44|
|D.4|Real-Time Economic Minimum/Maximum Dispatch .................................................44|
|D.4.1|Calculation Overview ........................................................................................44|
|D.5|Hourly Real Time Dispatch Target for Energy ..........................................................47|
|D.6|Hourly Notification Deadline and As-Committed Economic Minimum/Maximum<br>Volume Proration .....................................................................................................47|
|D.7|Day-Ahead and Real-Time Revenue Sufficiency Guarantee Make Whole Payment<br>(DA_RSG_MWP* and RT_RSG_MWP*) .................................................................49|
|D.7.1|Calculation Overview ........................................................................................49|
|D.7.2|Start-up and Shut-Down Cost ...........................................................................49|
|D.7.3|Real-Time Hourly Revenue Calculations ..........................................................55|
|D.7.4|Hourly Production Costs ...................................................................................59|
|D.7.5|ELMP Make Whole Payments ..........................................................................65|
|D.8|Real-Time Price Volatility Make Whole Payment (RT_PV_MWP*) ...........................81|
|D.8.1|Real-Time Offer Revenue Sufficiency Guarantee Payment (RTORSGP*) ........81|
|D.8.2|Day-Ahead Margin Assurance Payment (DA_MAP*) ........................................90|
|D.8.3|Performance Factor (PERF_FCT*) ................................................................. 104|
|D.8.4|Ramp Rate Factor (RR_FCT*)........................................................................ 106|

|D.8.5|Manual Re-Dispatch Basepoint (MRD_BP*) ................................................... 109|
|---|---|
|D.9|Regulating Mileage Payment and Measurement .................................................... 109|
|D.9.1|Dispatch<br>Interval<br>Stepped<br>Contingency<br>Reserve<br>Deployment<br>Volume<br>(CRD_DPL_VOL**) ........................................................................................ 109|
|D.9.2|Dispatch Interval Begin Control Mode (CMODE**) ......................................... 110|
|D.9.3|ICCP Delay .................................................................................................... 110|
|D.9.4|Dispatch Interval Desired Mileage (DESIRED_MIL**) ..................................... 111|
|D.9.5|Dispatch Interval Instructed Total Mileage (INST_TOT_MIL**) ....................... 112|
|D.9.6|Dispatch Interval Instructed Regulating Mileage (INST_REG_MIL) ................ 114|
|D.9.7|Dispatch Interval Actual Mileage (ACT_MIL**) ................................................ 114|
|D.9.8|Dispatch Interval Failure Mileage Performance Test Flag (FMPTF**) and Follow<br>Percent (FOLLOW_PER**) ............................................................................. 115|
|D.9.9|Hourly Failure Mileage Performance Test Flag (FMPTF*) .............................. 115|
|D.9.10|Dispatch Interval Target Regulating Mileage (TARGET_REG_MIL) ............... 116|
|D.9.11|Market-Wide Regulating Mileage Deploy Ratio (REG_MIL_DPL_RATIO) ...... 116|
|D.9.12|Additional Regulating Mileage (ADD_REG_MIL_VOL) ................................... 117|
|D.9.13|Self<br>Schedule<br>Regulating<br>Reserve substituted for<br>Spinning<br>Reserve<br>(REG_SPIN_SS_MW) .................................................................................... 118|
|D.9.14|Hourly Undeployed Regulating Mileage Volume (REG_MIL_UNDP_VOL*) .... 118|
|D.9.15|Real<br>Time<br>Hourly<br>Undeployed<br>Regulating<br>Mileage<br>Amount<br>(REG_MIL_UNDP_AMT*) .............................................................................. 119|
|D.9.16|Mileage Charge Amount (MIL_CHARGE_AMT*) ............................................ 119|
|D.9.17|Real Time Regulating Mileage Total Make Whole Payment (RT_MIL_TOT_MWP)<br>120|
|**E.** **Speci**|**al Topics ................................................................................................................ 124**|
|E.1|Failure to Follow Dispatch Flag (FFDF*) ................................................................ 124|
|E.2|Excessive Energy Exemption Flag (EEEF*/**) and Hourly Real Time RSG Distribution<br>Exemption Flag (RSG_XMPT*).............................................................................. 124|
|E.3|Common Bus Substitution ..................................................................................... 125|
|E.3.1|Contingency Reserve Deployment Failure Charge (RT_ASM_CRDFC*) ........ 125|
|E.3.2|Excessive / Deficient Energy Calculation ........................................................ 125|
|E.3.3|Excessive / Deficient Energy Deployment Charge (EDEDC*) ......................... 126|
|E.4|Expected Output .................................................................................................... 126|
|E.4.1|Calculation Overview ...................................................................................... 127|
|E.4.2|Calculation Example ....................................................................................... 128|

|E.5|Ramped Regulation Deployment (REG_DEPL**) .................................................. 130|
|---|---|
|E.5.1|Calculation Overview ...................................................................................... 130|
|E.5.2|Calculation Example ....................................................................................... 131|
|E.6|Energy Management System (EMS) Data Sampling and Integration ..................... 135|
|E.6.1|Quality Codes ................................................................................................. 136|
|E.6.2|Data Substitution Hierarchy ............................................................................ 137|
|E.7|Combined Cycle Resources .................................................................................. 138|
|E.7.1|Resource Load Profiled Volume ..................................................................... 138|
|E.7.2|Real-Time Ancillary Service Volumes (RT_AS_VOL*) and Real-Time Ancillary<br>Service Market Clearing Prices (RT_AS_MCP*) ............................................. 139|
|E.7.3|Hourly Net Regulation Adjustment Amount (RT_ASM_NRGA*)...................... 139|
|E.7.4|Excessive/Non-Excessive/Deficient Energy .................................................... 139|
|E.7.5|Excessive Energy Price (EXP*) ...................................................................... 139|
|E.7.6|Failure to Follow Dispatch Flag ...................................................................... 140|
|E.7.7|Excessive Energy Exemption Flag ................................................................. 140|
|E.7.8|Day-Ahead<br>Revenue<br>Sufficiency<br>Guarantee<br>Make<br>Whole<br>Payment<br>(DA_RSG_MWP*) .......................................................................................... 140|
|E.7.9|Real-Time<br>Revenue<br>Sufficiency<br>Guarantee<br>Make<br>Whole<br>Payment<br>(RT_RSG_MWP*) .......................................................................................... 140|
|E.7.10|Real-Time Offer Revenue Sufficiency Guarantee Payment (RTORSGP*) ...... 140|
|E.7.11|Day-Ahead Margin Assurance Payment (DA_MAP*) ...................................... 141|
|E.7.12|Performance and Ramp Rate Factor .............................................................. 141|
|E.7.13|Hourly Real Time Economic Minimum and Maximum Dispatch ...................... 141|
|E.7.14|Hourly Real Time Economic Minimum/Maximum Limit at Notification Deadline<br>141|
|E.8|Product Substitution ............................................................................................... 141|
|E.9|Area Under the Offer Curve (AUC) ........................................................................ 143|
|E.9.1|Calculation Overview ...................................................................................... 144|
|E.10|Intermittent Resources ........................................................................................... 145|
|E.11|Mitigation of Make Whole Payment Costs .............................................................. 145|
|E.11.1|Mitigation of RT_RSG_MWP and DA_RSG_MWP for Economic Commitment<br>Periods ........................................................................................................... 145|
|E.11.2|Mitigation of RT_RSG_MWP and DA_RSG_MWP for Economic Minimum and<br>Minimum Run Time ........................................................................................ 145|

|E.12|Impact of Self-Schedule Ancillary Services on the Make Whole Payment Calculations<br>146|
|---|---|
|E.13|Rounding and Precision ......................................................................................... 147|
|E.14|Emergency Demand Response Make Whole Payment .......................................... 147|
|E.14.|1<br>Demand Reduction Data ................................................................................ 148|
|E.14.|2<br>EDR Make Whole Payment Settlement .......................................................... 148|
|E.15|Load Modifying Resources Penalty and Uplifted Allocation .................................... 149|
|E.16|Dispatchable (DISP) .............................................................................................. 149|
|E.17|Multiple Approved UDS Cases in a Single Dispatch Interval .................................. 150|
|E.17.|1<br>Calculation Example ....................................................................................... 151|
|E.18|Demand Response Resources and Contingency Reserve  or Short-Term Reserve<br>Deployments .......................................................................................................... 152|
|E.18.|1<br>CRD Shortfall MW Calculation ........................................................................ 152|
|E.18.|2<br>Real Time Dispatch Interval Cleared Contingency Reserves Calculation ....... 154|
|E.18.|3<br>STR Shortfall MW ........................................................................................... 154|
|E.18.|4<br>DRR-II Negative Generation Settlement ......................................................... 154|
|E.18.|5<br>Multi-Part Operating Reserve Offers and Short-Term Reserve for Demand<br>Response Resources ..................................................................................... 156|
|E.19|External Asynchronous Resource (EAR) Import Schedule for Energy Settlement.. 159|
|E.19.|1<br>EAR Import Schedule in Day-Ahead Market ................................................... 159|
|E.19.|2<br>EAR Import Schedule in Real-Time Market .................................................... 159|
|E.20|Short-Term Reserve Deployment Failure ............................................................... 160|
|E.21|Storage As Transmission Only Asset (SATOA) ..................................................... 160|
|E.21.|1<br>Dispatch Interval Non-Excessive Energy (NXEi) ............................................. 160|
|**F.**<br>**Refe**|**rences...................................................................................................................... 161**|
|**G.** **Discl**|**aimer ....................................................................................................................... 161**|
|**H.** **Revi**|**sion History ............................................................................................................. 162**|

### **A. Purpose**

The Post Operations Processor Calculation Guide defines how certain hourly determinants are calculated. The Post Operations Processor (POP) performs calculations using validated Dispatch Interval data to create hourly determinants for use in Market Settlements. For further detail on the calculation of hourly charge types, please see the Market Settlements Calculation Guide.

### **B. Scope**

These calculations apply to Operating Days after January 5, 2009.

### **C. Acronyms and Definitions**

In addition to the List of BPMs and Definitions BPM, there are several abbreviations and definitions that are unique to the POP.

### **C.1 Acronyms**

|**Acronym**|**Term**|**Definition**|
|---|---|---|
|AC_ECON_MIN|As-Committed Economic<br>Minimum|See Market Settlements Calculation Guide.|
|AC_ECON_MAX|As-Committed Economic<br>Maximum|See Market Settlements Calculation Guide.|
|ACH_MW_PH|Achievable energy MW<br>value for the previous<br>market hour|The Hourly Achievable energy MW value for<br>the previous market hour within the Must-Run<br>Commitment period|
|ACT_BLL_DIFF|Real-Time Metered Actual<br>Volume, Alternate Total<br>Energy Difference|= RT_BLL_MTR* – ATE|
|ACT_MIL**|Actual Mileage|The actual movement, in MWs, relative to<br>Setpoint Instructions for a Regulating<br>qualified Resource within a Dispatch Interval.|
|ACH_MIN_MW|Achievable minimum MW<br>value|The Hourly Achievable Minimum MW value<br>for Day-Ahead Must-Run unit|
||Achievable Megawatt (also|See Attachment D of the Energy and|
|ACH_MW|known as Initial Energy<br>Output)|Operating Reserves Markets BPM|

Effective Date: NOV-11-2026

|**Acronym**|**Term**|**Definition**|
|---|---|---|
|ADD_REG_MIL_VOL**|Additional Regulating<br>Mileage Volume|Any amount of INST_REG_MIL for a<br>Regulating qualified Resource in a Dispatch<br>Interval beyond the amount of<br>RT_REG_MW**.|
|ADJ_RT_ECON_MIN|Adjusted Real-Time<br>Economic Minimum|See “Real-Time Economic<br>Minimum/Maximum Dispatch” section of this<br>document.|
|ADJ_RT_ECON_MAX|Adjusted Real-Time<br>Economic Maximum|See “Real-Time Economic<br>Minimum/Maximum Dispatch” section of this<br>document.|
|AS|Ancillary Service|Collectively refers to Regulating, Regulating<br>Reserve substituted for Spinning Reserve,<br>Spinning, and Supplemental Reserve.|
|RT_AS_MCP**|Ancillary Service Market<br>Clearing Price|Collectively refers to RT_REG_MIL_MCP**,<br>RT_REG_MCP**, RT_SPIN_MCP**, and<br>RT_SUPP_MCP**.|
|RT_AS_MW**|Ancillary Service Cleared<br>Megawatt Volume|Collectively refers to RT_REG_MW**,<br>RT_SPIN_MW**, and RT_SUPP_MW**.|
|ATE|Alternate Total Energy|Time-weighted integration of the Dispatch<br>Interval TEL_VOL**.|
|AUC|Area Under the Offer Curve|See “Area Under the Offer Curve” section of<br>this document.|
|AVG_BP**|Average Basepoint|= ( ( BP** at time t ) + ( BP** at t – 5 minutes<br>) ) / 2|
|AVG_DEV|Average Deviation|The Dispatch Interval difference between the<br>AVG_SP and the Actual Energy Injection.|
|AVG_SP|Average Setpoint Instruction|For a given Dispatch Interval, is equal to the<br>sum of AVG_BP** and REG_DEPL**.|
|AVOF|Availability Offer|The Market Participant’s offer data for a<br>given AS.|
|BI_RR**|Bidirectional Ramp Rate|The Bidirectional Ramp Rate used by the<br>UDS for a given Dispatch Interval.|
|||See “Real-Time Offer Revenue Sufficiency|
|BO|Base Output|Guarantee Payment (RTORSGP*)” of this<br>document.|

### Post Operating Processor 5 Minute Calculation Guide MS-OP-031-r49 Effective Date: NOV-11-2026

|**Acronym**|**Term**|**Definition**|
|---|---|---|
|BP**|Basepoint|Dispatch Target for Energy at time t.|
|BP_DIFF|Basepoint Difference|= ( BP** at time t ) – ( BP** at time t – 5<br>minutes )|
|CMODE**|Control Mode|The Control Mode at the beginning of a given<br>Dispatch Interval.|
|COMMIT_STATUS|Commit Status|The offered commit status of a resource|
|CP|Commitment Period|A Commitment Period is defined as a set of<br>contiguous Commitment Blocks.|
|CPN_NAME**|Commercial Pricing Node<br>Name (also defined as<br>CPNode)|See List of BPMs and Definitions BPM.|
|CRD|Contingency Reserve<br>Deployment|N/A|
|CRDC|Contingency Reserve<br>Deployment Compliance|N/A|
|CRDC_PASS_TEST|Contingency Reserve<br>Deployment Compliance<br>Pass Test|IF the Resource has passed at least 1 of the<br>4 compliance checks either at the resource<br>level or at the common bus, the value is set<br>to one, otherwise the value is set to zero|
|CRD_DEPL_ACT|Contingency Reserve<br>Deployment Actual|= MAX ( Meter_before – Meter_after, 0 )|
|CRD_INST_MW|Contingency Reserve<br>Deployment Instruction MW|The MW value requested for the resource for<br>the CRD Event from the Transmission<br>Provider.|
|CRD_SHORTFALL_MW*|Contingency Reserve<br>Deployment Shortfall MW|Represents the Shortfall MW amount for the<br>Contingency Reserve Event for a CRD<br>Resource|
|CRD_DPL_VOL**|Contingency Reserve<br>Deployment MW|The MW amount deployed for Contingency<br>Reserve|
|DA_CONROL_STATUS*|Day-Ahead Unit Control<br>Status|Hourly value. “0” represents Off-Line, “1”<br>represents online non-regulating, “2”<br>represents online for Regulation; and, “3”<br>represents online but off control.|

|**Acronym**|**Term**|**Definition**|
|---|---|---|
|DA_AS_SS_VOL|Day-Ahead Ancillary Service<br>Self-Scheduled Volume|The Day-Ahead Hourly offered Self-Schedule<br>MW value for a given Ancillary Service.|
|DA_AS_VOL*|Day-Ahead Ancillary<br>Services Volume|Collectively refers to DA_REG_VOL*,<br>DA_REG_SPIN_VOL*, DA_SPIN_VOL*, and<br>DA_SUPP_VOL*.|
|DA_AS_MCP*|Day-Ahead Ancillary<br>Services Market Clearing<br>Price|Collectively refers to DA_REG_MCP*,<br>DA_SPIN_MCP*, and DA_SUPP_MCP*.|
|DA_ASOF_MWP*|Day-Ahead As Offered Make<br>Whole Payment|See Market Settlements Calculation Guide.|
|DA_CR_VOL|Day-Ahead Contingency<br>Reserve Volume|Collectively represents Spinning or<br>Supplemental Reserve Volume in the Day-<br>Ahead Market|
|DA_ECON_MAX|Hourly Economic Maximum<br>Limit|Refers to the As-Offered limits reflected in<br>offer data|
|DA_ECON_MIN|Hourly Economic Minimum<br>Limit|Refers to the As-Offered limits reflected in<br>offer data|
|DA_ENERGY_DISP_STAT<br>US|Day-Ahead Energy Dispatch<br>Status|Market Participant submitted Dispatch Status|
|DA_LMP_EN*|Day-Ahead Location<br>Marginal Price|See Market Settlements Calculation Guide.|
|DA_MAP*|Day-Ahead Margin<br>Assurance Preservation<br>Payment|See Market Settlements Calculation Guide.|
|DA_MIL_POT_MWP*|Day Ahead Potential<br>Mileage Make-Whole<br>Payment|Day Ahead Mileage Potential Make-Whole<br>Payment|
|DA_MIN_LIMIT|Day-Ahead Minimum Limit<br>MW|The Hourly Day-Ahead minimum Limit MW<br>value calculated based on the unit’s Day-<br>Ahead Regulating or Economic minimum limit|
|DA_PROD_SUB_FL*|Day-Ahead Hourly Product<br>Substitution|See “Product Substitution” section of this<br>document|
||Day-Ahead Down Ramp|See Market Settlements Calculation Guide.|
|DA_DRC_MCP*|Capability Market Clearing<br>Price||

|**Acronym**|**Term**|**Definition**|
|---|---|---|
|DA_DRC_VOL*|Day-Ahead Down Ramp<br>Capability Volume|See Market Settlements Calculation Guide.|
|DA_RC_VOL*|Day-Ahead Ramp Capability<br>Volume|Collectively refers to DA_DRC_VOL* and<br>DA_URC_VOL*.|
|DA_REG_MCP*|Day-Ahead Regulation<br>Market Clearing Price|See Market Settlements Calculation Guide.|
|DA_REG_MIN|Day-Ahead Regulation<br>Minimum Limit|See “Day-Ahead Must-Run ELMP Make<br>Whole Payment” section in this guide.|
|DA_REG_VOL*|Day-Ahead Regulation<br>Volume|See Market Settlements Calculation Guide.|
|DA_REG_SPIN_VOL|Day-Ahead Regulation for<br>Spinning Reserve Volume|See Market Settlements Calculation Guide.|
|DA_REG_SPIN_SS_MW|Day-Ahead Self-Schedule<br>Regulating Reserve<br>substituted for Spinning<br>Reserve|See “Day-Ahead Must-Run ELMP Make<br>Whole Payment” section in this guide.|
|||Ramp Rate for a given Hour used in the Day-|
|DA_RR|Day-Ahead Ramp Rate|Ahead Energy and Operating Reserve<br>Market for a given Resource.|
|DA_RSG_ELIGIBILITY*|Day-Ahead Revenue<br>Sufficiency Guarantee<br>Eligibility|See Market Settlements Calculation Guide.|
|DA_RSG_EN_VAL_TOTAL|Daily Day-Ahead Revenue<br>Sufficiency Market Energy<br>Amount|See Market Settlements Calculation Guide.|
|DA_RSG_MWP*|Day-Ahead Revenue<br>Sufficiency Guarantee Make<br>Whole Payment Amount|See Market Settlements Calculation Guide.|
|DA_SCHD*|Day-Ahead Schedule<br>Volume|For the language and calculations included in<br>this document, a negative DA_SCHD* will<br>represent load and a positive DA_SCHD* will<br>represent injection.|
|DA_SET_REG_VOL*|Day-Ahead Operational<br>Regulation Reserve Volume|The amount of Day-Ahead Regulation<br>Reserves after product substitution.|

|**Acronym**|**Term**|**Definition**|
|---|---|---|
|DA_SET_SPIN_VOL*|Day-Ahead Operational<br>Spinning Reserve Volume|The amount of Day-Ahead Spinning<br>Reserves after product substitution.|
|DA_SET_SUPP_VOL*|Day-Ahead Operational<br>Supplemental Reserve<br>Volume|The amount of Day-Ahead Supplemental<br>Reserves after product substitution.|
||Day-Ahead Spinning|See Market Settlements Calculation Guide.|
|DA_SPIN_MCP*|Reserve Market Clearing<br>Price||
|DA_SPIN_VOL*|Day-Ahead Spinning<br>Reserve Volume|See Market Settlements Calculation Guide.|
|DA_SUPP_MCP*|Day-Ahead Supplemental<br>Reserve Market Clearing<br>Price|See Market Settlements Calculation Guide.|
|DA_SUPP_VOL*|Day-Ahead Supplemental<br>Reserve Volume|See Market Settlements Calculation Guide.|
|DA_STR_MCP*|Day-Ahead Short-Term<br>Reserve Market Clearing<br>Price|See Market Settlements Calculation Guide.|
|DA_STR_VOL*|Day-Ahead Short-Term<br>Reserve Volume|See Market Settlements Calculation Guide.|
|DA_OFF_STR_AVOF|Day-Ahead Offline Short-<br>Term Reserve Offer|The offered Day Ahead price of Offline Short-<br>Term Reserves.|
|DA_UNUSED_MARGIN*|Day Ahead Unused<br>Regulating Reserve Margin|Day Ahead Net Positive Unused Regulating<br>Reserve Margin|
|DA_DB_ELMP_MWP*|Day-Ahead Hourly Price<br>Sensitive Demand Bid ELMP<br>MWP Amount|Hourly Price Sensitive Demand Bid ELMP<br>Make Whole Payment Amount at Loading<br>Zone CP Nodes or EAR CP Node in Day-<br>Ahead Market|
||Day-Ahead Up Ramp|See Market Settlements Calculation Guide.|
|DA_URC_MCP*|Capability Market Clearing<br>Price||
|DA_URC_VOL*|Day-Ahead Up Ramp<br>Capability Volume|See Market Settlements Calculation Guide.|

### Post Operating Processor 5 Minute Calculation Guide MS-OP-031-r49

|**Acronym**|**Term**|**Definition**|
|---|---|---|
|DAMAP_EN_CON*|Day-Ahead Margin<br>Assurance Payment Energy<br>Contribution|See “Day-Ahead Margin Assurance<br>Payment” section in this guide.|
|DAMAP_REG_CON*|Day-Ahead Margin<br>Assurance Payment<br>Regulation Contribution|See “Day-Ahead Margin Assurance<br>Payment” section in this guide.|
|DAMAP_SPIN_CON*|Day-Ahead Margin<br>Assurance Payment<br>Spinning Contribution|See “Day-Ahead Margin Assurance<br>Payment” section in this guide.|
|DAMAP_SUPP_CON*|Day-Ahead Margin<br>Assurance Payment<br>Supplemental Contribution|See “Day-Ahead Margin Assurance<br>Payment” section in this guide.|
|DAMAP_STR_CON*|Day-Ahead Margin<br>Assurance Payment Short-<br>Term Contribution|See “Day-Ahead Margin Assurance<br>Payment” section in this guide.|
|DAMAP_URC_CON*|Day-Ahead Margin<br>Assurance Payment Up<br>Ramp Contribution|See “Day-Ahead Margin Assurance<br>Payment” section in this guide.|
|DAMAP_DRC_CON*|Day-Ahead Margin<br>Assurance Payment Down<br>Ramp Contribution|See “Day-Ahead Margin Assurance<br>Payment” section in this guide.|
|DB_ELMP_MWP|Demand Bid ELMP Make<br>Whole Payment|Hourly Price Sensitive Demand Bid ELMP<br>Make Whole Payment|
|DESIRED_MIL**|Desired Mileage|The movement, in MW, that a Regulating<br>qualified Resource is capable to provide<br>during a Dispatch Interval in response to<br>Setpoint Instructions based on the<br>Resource's applicable RT_BI_RR, starting<br>from its TEL_VOL** at the beginning of each<br>Dispatch Interval.|
|DESIRED_SP|Desired Setpoint|The 4-second Setpoint for a Resource based<br>on the Resource’s applicable RT_BI_RR,<br>starting for its TEL_VOL** at the beginning of<br>each Dispatch Interval.|

|**Acronym**|**Term**|**Definition**|
|---|---|---|
|DFE** or DFE_HRLY*|Deficient Energy|See Market Settlements Calculation Guide.<br>DFEirefers to the Dispatch Internal DFE.|
|DFE_INT**|Dispatch Interval Deficient<br>Energy|See Excessive/Non-Excessive/Deficient<br>Energy section in this guide.|
|||See List of BPMs and Definitions BPM.|
|DFE_T|Deficient Energy Threshold|DFE_Tirefers to the Dispatch Interval<br>DFE_T.|
|DEW_INT|Dispatch Interval Deficient<br>Energy Withdrawal|See Excessive/Non-Excessive/Deficient<br>Energy section in this guide.|
|DEW**|Deficient Energy Withdrawal|See Market Settlements Calculation Guide.<br>DEWirefers to the Dispatch Interval DEW.|
|DISP|Dispatchable|A flag that defines if a given Resource, based<br>on the initial parameters to the UDS, is able<br>to be dispatched by the UDS.|
|DIR_FC**|Dispatchable Intermittent<br>Resource Forecast Source|This value indicates the source of the DIR<br>Forecast Maximum Limit for a given Dispatch<br>Interval.  A “1” indicates the source was<br>MISO.  A “0’ indicates the source was Market<br>Participant.|
|DIR_FORECAST_MAX|Dispatchable Intermittent<br>Resource Dispatch Interval<br>Forecast Maximum Limit|See BPM 002 Energy and Operating<br>Reserves Markets|
|||The Down Ramp Rate used by the UDS for a|
|DN_RR**|Down Ramp Rate|given Dispatch Interval. For an ESR, this is<br>the Charge Ramp Rate.|
|EC|Economic Dispatch Status|An offered dispatch status for a resource.|
|EDEDC*|Excessive/Deficient Energy<br>Deployment Charge|See List of BPMs and Definitions BPM.|
|EEEF** or EEEF_HRLY*|Excessive Energy<br>Exemption Flag|Hourly and Dispatch Interval flag<br>representing exemption from EDEDC*.|
|||Compared to LMP, this is a new LMP|
|ELMP|Extended Locational<br>Marginal Price|calculated by considering certain fast-start<br>and EDR Resources (effective on<br>03/01/2015)|

|**Acronym**|**Term**|**Definition**|
|---|---|---|
|ENERGY_SS_MW|Energy Self-Schedule MW|The Hourly offered Self-Schedule MW value<br>for Energy. (Not applicable to Demand<br>Response Resources).|
|EXE** or EXE_HRLY*|Excessive Energy|See Market Settlements Calculation Guide.<br>EXEirefers to the Dispatch Internal EXE.|
|EXE_INT**|Dispatch Interval Excessive<br>Energy|See Excessive/Non-Excessive/Deficient<br>Energy section in this guide.|
|||See List of BPMs and Definitions BPM.|
|EXE_T|Excessive Energy Threshold|EXE_Tirefers to the Dispatch Interval<br>EXE_T.|
|EXE_TOLi|Excessive Energy Tolerance|For a given Dispatch Interval, is equal to<br>EXE_Ti- AVG_SPi|
|EXP**|Excessive Energy Price|See Market Settlements Calculation Guide.<br>EXPirefers to the Dispatch Internal EXP.|
|EEW_INT|Dispatch Interval Excessive<br>Energy Withdrawal|See Excessive/Non-Excessive/Deficient<br>Energy section in this guide.|
|EEW**|Excessive Energy<br>Withdrawal|See Market Settlements Calculation Guide.<br>EEWirefers to the Dispatch Interval EEW.|
|EWP**|Excessive Withdrawl Price|See Market Settlements Calculation Guide.<br>EWPirefers to the Dispatch Interval EWP.|
|FFDF** or FFDF_HRLY*|Hourly Failure to Follow<br>Dispatch Flag|See Market Settlements Calculation Guide.|
|FMPTF ** or FMPTF_HRLY*|Failure Mileage Performance<br>Test Flag|The flag is set to 1 or ‘Y” if the Regulating<br>Resource fails the mileage performance<br>accuracy measurement test.|
|FOLLOW_PER**|Follow Percent|The measurement of following the desired<br>mileage when the FMPTF is set to 1 or “Y”|
|ICCP|Inter-Control Center Protocol|A protocol to manage the inbound and<br>outbound SCADA data.|
|INST_ENG_MIL**|Instructed Energy Mileage|The movement, in MW, that a Regulating<br>qualified Resource is asked to provide during<br>a Dispatch Interval in response to Energy<br>Dispatch Targets and Contingency Reserve<br>Deployment Instructions using a Resource’s<br>applicable ramp rate.|

### Post Operating Processor 5 Minute Calculation Guide MS-OP-031-r49

|**Acronym**|**Term**|**Definition**|
|---|---|---|
|INST_REG_MIL|Instructed Regulating<br>Mileage|The movement during a Dispatch Interval, in<br>MW, that a Regulating qualified Resource is<br>asked to provide in response to Regulation<br>Reserve Deployment instructions.|
|INST_TOT_MIL**|Instructed Total Mileage|The movement, in MW, that a Regulating<br>qualified Resource is asked to provide during<br>a Dispatch Interval in response to Setpoint<br>Instructions using the Resource’s applicable<br>ramp rate.|
|IOH|InitialOnHours|InitialOnHours (IOH) is the number of hours<br>(rounded to the nearest whole number)<br>elapsed since the Resource was On-Line as<br>determined by the Day-Ahead Commitment<br>Process. The IOH value is driven by the<br>market plan for a specified resource;<br>therefore, any existing commitment period<br>and/or Control Mode (CMODE) transition<br>may affect the IOH calculation. A positive<br>value means that the Resource was On-Line<br>for a period of time leading up to the start of<br>the OD. A negative value means that the<br>Resource Off-Line for a period leading up to<br>the start of the OD.|
|LMP_CC**|LMP Congestion Component|<sup>See BPM 002 Energy and Operating</sup><br>Reserves Markets|
|MARG_COST**|Marginal Cost|The Marginal Cost for a given Dispatch<br>Interval.|
|MIL_CHARGE_AMT*|Mileage Charge Amount|See Market Settlements Calculation Guide.|
|MKT_INT_BEG_EST**|Market Interval Begin in<br>Eastern Standard Time|In some examples, this has been shortened<br>to ‘MKT_INT’ to save space.|
|||The price, in dollars per MW, at which a|
|MIL_OF|Mileage Offer|Regulating Reserve qualified Resource has<br>agreed to provide Regulating Mileage.|
|MIN_IN_INT|Minutes in Interval|The number of committed minutes in a<br>Dispatch Interval|

|**Acronym**|**Term**|**Definition**|
|---|---|---|
|MQF**|Mileage Qualify Flag|Dispatch Interval flag that is set equal to ‘1’<br>when a Resource is committed to provide<br>Regulating Reserve.|
|MR_ELMP_MWP*|Day-Ahead Must-Run ELMP<br>Make Whole Payment|The hourly RSG MWP for a Day-Ahead<br>Must-Run Resource|
|MR_IE_COST|Must-Run Incremental<br>Energy Cost|The hourly Day-Ahead Must-Run Resource<br>Incremental Energy Production Cost|
||Hourly Day-Ahead Must-Run|See “Day-Ahead Must-Run ELMP Make|
|MR_IE_REV|Incremental Energy<br>Revenue|Whole Payment” section in this guide.|
|MR_MWP_ELIG_FL|Day-Ahead Must-Run ELMP<br>MWP Eligibility Flag|An hourly flag used to determine if a Day-<br>Ahead Must-Run Resource is eligible for<br>ELMP MWP|
|MR_RC_REV|Hourly Day-Ahead Ramp<br>Capability Amount|See “Day-Ahead Must-Run ELMP Make<br>Whole Payment” section in this guide.|
|MR_REG_REV|Hourly Day-Ahead<br>Regulating Reserve Amount|See “Day-Ahead Must-Run ELMP Make<br>Whole Payment” section in this guide.|
|MR_REG_COST|Hourly Day-Ahead<br>Regulating Reserve Cost|See “Day-Ahead Must-Run ELMP Make<br>Whole Payment” section in this guide.|
|MR_SPIN_REV|Hourly Day-Ahead Spinning<br>Reserve Service Amount|See “Day-Ahead Must-Run ELMP Make<br>Whole Payment” section in this guide.|
|MR_SPIN_COST|Hourly Day-Ahead Spinning<br>Reserve Service Cost|See “Day-Ahead Must-Run ELMP Make<br>Whole Payment” section in this guide.|
|MR_SUPP_REV|Hourly Day-Ahead<br>Supplemental Reserve<br>Service Cost|See “Day-Ahead Must-Run ELMP Make<br>Whole Payment” section in this guide.|
|MR_SUPP_COST|Hourly Day-Ahead<br>Supplemental Reserve<br>Service Cost|See “Day-Ahead Must-Run ELMP Make<br>Whole Payment” section in this guide.|
|MR_STR_REV|Hourly Day-Ahead Short-<br>Term Reserve Service Cost|See “Day-Ahead Must-Run ELMP Make<br>Whole Payment” section in this guide.|
|MRD_BP**|Manual Redispatch<br>Basepoint|Dispatch Target for Energy at time t during<br>Manual Redispatch|

|**Acronym**|**Term**|**Definition**|
|---|---|---|
|||An hourly flag that defines if a resource has|
|MRD_FL*|Manual Re-Dispatch Flag|been Manually Re-Dispatched within a given<br>hour.|
|NBPT|Net Benefits Price Threshold|See Market Settlements Calculation Guide.|
|NDL_ECON_MAX*|Hourly Notification Deadline<br>Economic Maximum Volume|The economic maximum limit for a<br>generation asset at the Notification Deadline.|
|NDL_ECON_MIN*|Hourly Notification Deadline<br>Economic Minimum Volume|The economic minimum limit for a generation<br>asset at the Notification Deadline.|
|NRGA*|Net Regulation Adjustment|See “Hourly Net Regulation Adjustment<br>Amount (RT_ASM_NRGA*)” section of this<br>document. NRGAirefers to Dispatch Interval<br>NRGA*.|
|||See Market Settlements Calculation Guide.<br>NXEirefers to the Dispatch Interval NXE|
|NXE**|Non-Excessive Energy|amount<br>For the purposes of this document, a<br>negative NXEirepresents load and a positive<br>NXEirepresents injection.|
|NWF|Normalized Weighting<br>Factor|A factor used to weight a given value by<br>another value.|
|OD|Operating Day|See List of BPMs and Definitions BPM.|
|Offer@AVG_BP|Offer Price at AVG_BP**|Dollar amount corresponding to the price<br>point where the AVG_BP** crosses a<br>Resource Offer Curve.|
|PERF_FCT*|Performance Factor|See the “Real-Time Price Volatility Make<br>Whole Payment” Section of this document.|
|||The PO is equal to the NXEifor each|
|PO|Pay Output|Dispatch Interval in the Hour. POirefers to<br>the Dispatch Interval PO.|
|POP|Post Operations Processor|N/A|
|RAMP_ADJ|Shared Ramp MW<br>Adjustment|See the “Excessive/Non-Excessive/Deficient<br>Energy” Section of this document.|
|RAMPED_SP|Ramped Setpoint|This is the 4-second ICCP data for a<br>Resource.|

|**Acronym**|**Term**|**Definition**|
|---|---|---|
|RAO_MW|Regulation Actual Output|See “Hourly Net Regulation Adjustment<br>Amount (RT_ASM_NRGA*)” section of this<br>document.|
|REG_DEPL**|Ramped Regulation<br>Deployment|See “Ramped Regulation Deployment<br>(REG_DEPL**)” section of this document.|
|REG_DISP_STATUS|Regulating Reserve<br>Dispatch Status|Hourly flag that represents the Regulating<br>Reserve Dispatch Status for a given<br>Resource (i.e. Economic, Self-Schedule,<br>etc.).|
|REG_MIL_DPL_RATIO|Regulating Mileage Deploy<br>Ratio|The Market-Wide monthly average ratio of<br>Dispatch Interval TARGET_REG_MIL and<br>RT_REG_MW** between the 15<sup>th</sup>day of the<br>previous month and the 15<sup>th</sup>day of the<br>current month. Once the ratio has been<br>calculated, it is applied for the upcoming<br>month.|
|REG_MIL_UNDP_VOL*|Regulating Mileage<br>Undeployed Volume|The MW volume of Target_Reg_Mileage<br>below the RT_REG_MW**|
|REG_MIL_UNDP_AMT*|Regulating Mileage<br>Undeployed Amount|The charge amount to a Regulating qualified<br>Resource based on the Undeployed<br>Regulating Mileage volume times the Real<br>Time Regulating Mileage MCP|
|REG_SPIN_SS_MW|Regulating Reserve for<br>Spinning Reserve<br>Substitution Self-Schedule<br>MW|Calculated Self-Schedule of Regulating<br>Reserve for Spinning Reserve substitution|
|RES_LP_VOL**|Resource Load Profiled<br>Volume|Represents the Resource Dispatch Interval<br>TEL_VOL**, adjusted for RT_ACT_MTR.|
|RR_CURVE_EN*|Ramp Rate Curve Enabled|Binary value indicating if the Real-Time<br>Ramp Rate Curve was enabled for a given<br>Market Hour.  A “1” indicates it was enabled<br>and “0” indicates it was not enabled.|
|RR_FCT*|Ramp Rate Factor|See the “Real-Time Price Volatility Make<br>Whole Payment” Section of this document.|

|**Acronym**|**Term**|**Definition**|
|---|---|---|
|RSG_XMPT*|Hourly Real-Time RSG<br>Distribution Exemption Flag|Results in the exemption of Real-Time RSG<br>Distribution megawatt volume for the given<br>Commercial Pricing Node|
|RT|Real-Time|See List of BPMs and Definitions BPM.|
|RT_ACT_MTR**|Real-Time Metered Actual<br>Volume|See Market Settlements Calculation Guide.|
|RT_AS_MCP**|Real-Time Ancillary Service<br>Market Clearing Price|Collectively refers to the<br>RT_REG_MIL_MCP*, RT_REG_MCP*,<br>RT_SPIN_MCP*, RT_SUPP_MCP*, and<br>RT_STR_MCP*.|
|RT_AS_SS_VOL|Real-Time Ancillary Service<br>Self-Scheduled Volume|The Real-Time Hourly offered Self-Schedule<br>MW value for a given Ancillary Service.|
|RT_ASM_EXE*|Excessive Energy Amount|See Market Settlements Calculation Guide.|
|RT_ASM_NRGA*|Net Regulation Adjustment<br>Amount|See Market Settlements Calculation Guide.|
|RT_ASOF_MWP*|Real-Time As-Offered Make<br>Whole Payment|See Market Settlements Calculation Guide.|
|RT_BI_RR|Real-Time Bi-Directional<br>Ramp Rate|Real-Time up and down directional ramp rate<br>(MW/Minute) for a Dispatch Interval.|
|RT_BLL_MTR*|Real-Time Metered Billable<br>Volume|See Market Settlements Calculation Guide.<br>Also see the “Resource Load Profiled<br>Volume (RES_LP_VOL**) section of this<br>document.|
|RT_CR_MW|Real-Time Contingency<br>Reserve Volume|Collectively represents Spinning or<br>Supplemental Reserve Volume in the Real-<br>Time Market|
||Real-Time ELMP Make|Hourly Price Sensitive Demand Bid ELMP|
|RT_DB_ELMP_MWP*|Whole Payment for EAR<br>Wheel-Out Schedule|Make Whole Payment Amount at EAR CP<br>Node in Real-Time Market|
||Dispatch Interval Real-Time|The maximum achievable MW level at which|
|RT_DISP_MAX**|Maximum Dispatchable<br>Volume|a Resource may be dispatched by the UDS<br>in RT.|

|**Acronym**|**Term**|**Definition**|
|---|---|---|
|RT_DISP_MIN**|Dispatch Interval Real-Time<br>Minimum Dispatchable<br>Volume|The minimum achievable MW level at which<br>a Resource may be dispatched by the UDS<br>in RT.|
|RT_DRC_MCP**|Hourly and Dispatch Interval<br>Real-Time Down Ramp<br>Capability Market Clearing<br>Price|Real-Time Hourly and Dispatch Interval<br>Down Ramp Capability Market Clearing Price<br>in $/MW.|
|RT_DRC_MW**|Real-Time Dispatch Interval<br>Cleared Down Ramp<br>Capability|N/A|
|RT_DSP_TARG_EN*|Hourly Real Time Dispatch<br>Target for Energy|Hourly Integrated Average Basepoint for a<br>Resource|
|RT_ECON_MAX|Hourly Economic Maximum<br>Limit|The Economic Maximum Limit of a Resource<br>used by the UDS.|
|RT_ECON_MIN|Hourly Economic Minimum<br>Limit|The Economic Minimum Limit of a Resource<br>used by the UDS.|
|RT_REG_MAX|Hourly Regulation Maximum<br>Limit|The Regulation Maximum Limit of a<br>Resource used by the UDS.|
|RT_REG_MIN|Hourly Regulation Minimum<br>Limit|The Regulation Minimum Limit of a Resource<br>used by the UDS.|
|RT_ENERGY_DISPATCH_<br>STATUS|Real-Time Energy Dispatch<br>Status|See “Real-Time Economic<br>Minimum/Maximum Dispatch” section of this<br>document.|
|RT_LMP_EN*|Real-Time Locational<br>Marginal Price|See Market Settlements Calculation Guide.|
|RT_LMP_EN_INT**|Dispatch Interval Real-Time<br>Locational Marginal Price|See Market Settlements Calculation Guide.|
|RT_MAX_DSP*|Hourly Real-Time Maximum<br>Dispatchable Volume|See Market Settlements Calculation Guide.|
|RT_MIL_OF|Real-Time Regulation<br>Mileage Offer|The offered Real-Time price of providing<br>Regulation Mileage.|
|RT_MIL_POT_MWP*|Real-Time Potential Mileage<br>Make-Whole Payment|Real-Time Mileage Potential Make-Whole<br>Payment|
|RT_MIL_TOT_MWP|Real-Time Mileage Total<br>Make-Whole Payment|The total amount of Make Whole Payment due<br>to a Resource.|

|**Acronym**|**Term**|**Definition**|
|---|---|---|
|RT_MIN_DSP*|Hourly Real-Time Minimum<br>Dispatchable Volume|See Market Settlements Calculation Guide.|
|RT_MKT_EN_VAL|Hourly Real-Time Market<br>Energy Amount|See Market Settlements Calculation Guide.|
|RT_ORSGP_ELIG_MWH**|Real-Time ORSGP Eligible<br>MWh|Dispatch Interval NXE (NXEi) – Dispatch<br>Interval Base Output (BOi)|
|RT_ORSGP_FL*|Real-Time Offer Revenue<br>Sufficiency Guarantee Flag|See Market Settlements Calculation Guide.|
|RT_PC_AMT_MIT_CP|Commitment Period Real-<br>Time Mitigated RSG<br>Production Cost Amount|See Market Settlements Calculation Guide.|
|RT_PROD_SUBST_FL**|Real Time Dispatch Interval<br>Product Substitution|See “Product Substitution” section of this<br>document|
|RT_REG_AC*|Hourly Real-Time Regulation<br>Availability Cost|See the “Day-Ahead and Real-Time Revenue<br>Sufficiency Guarantee Make Whole<br>Payment” section in this guide.|
|RT_REG_MCP**|Hourly Real-Time Regulation<br>Market Clearing Price|See Market Settlements Calculation Guide.|
|RT_REG_MIL_MCP**|Dispatch Interval Regulating<br>Mileage Marginal Clearing<br>Price|Real-Time Dispatch Interval Regulation<br>Mileage Market Clearing Price in $/MW|
|RT_REG_MW**|Real-Time Regulation<br>Reserve MW|The cleared Real-Time Regulation Reserve<br>MW for a Dispatch Interval.|
|RT_REG_OF|Real-Time Regulation Offer|The offered Real-Time price for Regulation<br>Reserves.|
|RT_REG_SPIN_MW|Regulating Reserve for<br>Spinning Reserve<br>Substitution|The amount, in MW, of Regulating Reserve<br>that is substituted for Spinning Reserve for a<br>Dispatch Interval.|
|||Minimum Resource ramp rate used as an|
|RT_RR|Real-Time Ramp Rate|input into a given Dispatch Interval UDS<br>case.|
|RT_RSG_ADD_EN_MARGIN<br>*|Real-Time Revenue<br>Sufficiency Guarantee<br>Additional Energy Margin|See Market Settlements Calculation Guide.|

|**Acronym**|**Term**|**Definition**|
|---|---|---|
|RT_RSG_DIST1*|Real-Time Revenue<br>Sufficiency Guarantee First<br>Pass Distribution Amount|See Market Settlements Calculation Guide.|
|RT_RSG_ELIGIBILITY*|Real-Time Revenue<br>Sufficiency Guarantee<br>Eligibility|See Market Settlements Calculation Guide.|
|RT_RSG_ELIG_MWHi**|Real-Time RSG Eligible<br>Megawatt-Hour (MWh)|See the “Day-Ahead and Real-Time Revenue<br>Sufficiency Guarantee Make Whole<br>Payment” section in this guide.|
|RT_IMM_RSG_MWHi**|Real-Time Mitigated RSG<br>Megawatt-Hour (MWh)|See the “Day-Ahead and Real-Time Revenue<br>Sufficiency Guarantee Make Whole<br>Payment” section in this guide.|
|RT_RSG_ENER_REV*|Hourly Real-Time RSG<br>Market Energy Amount|See the “Day-Ahead and Real-Time Revenue<br>Sufficiency Guarantee Make Whole<br>Payment” section in this guide.|
|RT_RSG_ENER_MIT_REV*|Hourly Real-Time Mitigated<br>RSG Market Energy Amount|See the “Day-Ahead and Real-Time Revenue<br>Sufficiency Guarantee Make Whole<br>Payment” section in this guide.|
|RT_RSG_EN_VAL_CP|Commitment Period Real-<br>Time RSG Market Energy<br>Amount|See Market Settlements Calculation Guide.|
|RT_RSG_IE*|Hourly Real-Time RSG<br>Incremental Energy Cost|See the “Day-Ahead and Real-Time Revenue<br>Sufficiency Guarantee Make Whole<br>Payment” section in this guide.|
|RT_RSG_REG_REV*|Hourly Real-Time RSG<br>Regulation Amount|See the “Day-Ahead and Real-Time Revenue<br>Sufficiency Guarantee Make Whole<br>Payment” section in this guide.|
|RT_RSG_SPIN_REV*|Hourly Real-Time RSG<br>Spinning Reserve Amount|See the “Day-Ahead and Real-Time Revenue<br>Sufficiency Guarantee Make Whole<br>Payment” section in this guide.|
||Hourly Real-Time RSG|See the “Day-Ahead and Real-Time Revenue|
|RT_RSG_SUPP_REV*|Supplemental Reserve<br>Amount|Sufficiency Guarantee Make Whole<br>Payment” section in this guide.|

|**Acronym**|**Term**|**Definition**|
|---|---|---|
|RT_RSG_CRADJ_REV*|Hourly Real-Time RSG<br>Contingency Reserve<br>Adjustment Amount|See the “Day-Ahead and Real-Time Revenue<br>Sufficiency Guarantee Make Whole<br>Payment” section in this guide.|
|RT_RSG_DRC_REV|Hourly Real-Time RSG<br>Down Ramp Capability<br>Amount|See the “Day-Ahead and Real-Time Revenue<br>Sufficiency Guarantee Make Whole<br>Payment” section in this guide.|
|RT_RSG_RC_REV*|Hourly Real-Time RSG<br>Ramp Capability Amount|See the “Day-Ahead and Real-Time Revenue<br>Sufficiency Guarantee Make Whole<br>Payment” section in this guide.|
|RT_RSG_URC_REV|Hourly Real-Time RSG Up<br>Ramp Capability Amount|See the “Day-Ahead and Real-Time Revenue<br>Sufficiency Guarantee Make Whole<br>Payment” section in this guide.|
|RT_RSG_STR_REV*|Hourly Real-Time RSG<br>Short-Term Reserve Amount|See the “Day-Ahead and Real-Time Revenue<br>Sufficiency Guarantee Make Whole<br>Payment” section in this guide.|
|RT_RSG_STRADJ_REV|Hourly Real-Time Short-<br>Term Reserve Adjustment<br>Amount|See the “Day-Ahead and Real-Time Revenue<br>Sufficiency Guarantee Make Whole<br>Payment” section in this guide.|
|RT_RSG_MWP*|Real-Time Revenue<br>Sufficiency Guarantee Make<br>Whole Payment Amount|See Market Settlements Calculation Guide.|
|RT_SET_REG_MW**|Real-Time Operational<br>Regulation Reserve MW|The amount of Real-Time Regulation<br>Reserves after product substitution for a<br>Dispatch Interval.|
|RT_SET_SPIN_MW**|Real-Time Operational<br>Spinning Reserve MW|The amount of Real-Time Spinning Reserves<br>after product substitution for a Dispatch<br>Interval.|
|RT_SET_SUPP_MW**|Real-Time Operational<br>Supplemental Reserve MW|The amount of Real-Time Supplemental<br>Reserves after product substitution for a<br>Dispatch Interval.|
|RT_SPIN_AC*|Hourly Real-Time Spinning<br>Reserve Availability Cost|See the “Day-Ahead and Real-Time Revenue<br>Sufficiency Guarantee Make Whole<br>Payment” section in this guide.|
|RT_SPIN_AVOF|Real-Time Spinning Reserve<br>Offer|The offered Real-Time price of Spinning<br>Reserves.|

|**Acronym**|**Term**|**Definition**|
|---|---|---|
|RT_SPIN_MCP**|Dispatch Interval Real-Time<br>Spinning Reserve Market<br>Clearing Price|See Market Settlements Calculation Guide.|
|RT_SPIN_MW|Real-Time Spinning Reserve<br>MW|The amount of cleared Real-Time Spinning<br>Reserves.|
||Hourly Real-Time|See the “Day-Ahead and Real-Time Revenue|
|RT_SUPP_AC*|Supplemental Reserve<br>Availability Cost|Sufficiency Guarantee Make Whole<br>Payment” section in this guide.|
|RT_SUPP_AVOF|Real-Time Supplemental<br>Reserve Offer|The offered Real-Time price of Supplemental<br>Reserves.|
|RT_SUPP_MCP**|Hourly Real-Time<br>Supplemental Reserve<br>Market Clearing Price|See Market Settlements Calculation Guide.|
|RT_SUPP_MW|Real-Time Supplemental<br>Reserve MW|The amount of cleared Real-Time<br>Supplemental Reserves.|
|RT_STR_MCP**|Dispatch Interval Real-Time<br>Short-Term Reserve Market<br>Clearing Price|See Market Settlements Calculation Guide.|
|RT_STR_MW|Real-Time Short-Term<br>Reserve MW|The amount of cleared Real-Time Short-<br>Term Reserves.|
|RT_TOTALREG_AVOF|Real-Time Total Regulation<br>Offer|The combined offer price of Regulation<br>capacity and Regulation Mileage.|
||Real-Time Unit Dispatch|See Attachment D of the Energy and|
|RT_UDS_CS|Control Status (also known<br>as Control Status)|Operating Reserve Markets BPM|
|RT_UNUSED_MARGIN*|Real-Time Net Unused<br>Regulating Reserve Margin|Real-Time Net Positive Unused Regulating<br>Reserve Margin|
|RT_URC_MCP **|Dispatch Interval Real-Time<br>Up Ramp Capability Market<br>Clearing Price|See Market Settlements Calculation Guide.|
||Dispatch Interval Real-Time|Real-Time Hourly and Dispatch Interval Up|
|RT_URC_MCP**|Up Ramp Capability Market<br>Clearing Price|Ramp Capability Market Clearing Price in<br>$/MW.|
|RT_URC_MW**|Real-Time Dispatch Interval<br>Cleared Up Ramp Capability|N/A|

|**Acronym**|**Term**|**Definition**|
|---|---|---|
|RTMR|Real-Time Must-Run|A Real-Time Must-Run commitment|
|RTORSGP*|Real-Time Offer Revenue<br>Sufficiency Guarantee<br>Payment|See “Real-Time Price Volatility Make Whole<br>Payment” section of this document.|
|RTORSGP_ASM_REV_HR|Real-Time Hourly Operating<br>Reserve Revenue|See “Real-Time Price Volatility Make Whole<br>Payment” section of this document.|
|RTORSGP_EN_REV_HR|Real-Time Hourly Energy<br>Revenue|See “Real-Time Price Volatility Make Whole<br>Payment” section of this document.|
|RTORSGP_RC_REV_HR|Real-Time Hourly Ramp<br>Capability Revenue|See “Real-Time Price Volatility Make Whole<br>Payment” section of this document.|
|RTORSGP_STR_REV_HR|Real-Time Hourly Short-<br>Term Reserve Revenue|See “Real-Time Price Volatility Make Whole<br>Payment” section of this document.|
|SEMW|State Estimator Megawatt|N/A|
|SP|Setpoint|= BP** + REG_DEPL**|
|SS|Self-Schedule|See List of BPMs and Definitions BPM.<br>Applicable to REG_DISP_STATUS.|
|STEPPED_SP|Stepped Setpoint|4-second ICCP data of adding the Operating<br>Reserve deployment MW to the Dispatch<br>Target for Energy.|
|TARGET_REG_MIL|Target Regulating Mileage|=MIN (INST_REG_MIL, DESIRED_MIL**)|
|TEL_VOL **|Dispatch Interval Telemetry<br>Volume|See “Data Substitution Hierarchy” section of<br>this document.|
|TOL_%|Tolerance Percentage|Excessive / Deficient Energy Tolerance<br>Percentage (Currently 12% as of 05/01/2019)|
|TOL_MAX|Tolerance Max|Excessive / Deficient Energy Tolerance<br>Maximum MW (Currently 30 MW as of<br>03/01/2010)|
|TOL_MIN|Tolerance Min|Excessive / Deficient Energy Tolerance<br>Minimum MW (6 MW)|
|UDE_REASON_CODE**|UDE Reason Code|See the Energy and Operating Reserve<br>Markets BPM.|
|||The Up Ramp Rate used by the UDS for a|
|UP_RR**|Up Ramp Rate|given Dispatch Interval. For an ESR, this is<br>the Discharge Ramp Rate.|

|**Acronym**|**Term**|**Definition**|
|---|---|---|
|VIRT_ELMP_MWP*|Virtual Transaction ELMP<br>Make Whole Payment|Hourly Day-Ahead Make Whole Payment for<br>Both Virtual Bid and Offer Transactions|

- _These determinants, intermediate calculations, or charge types appear on the DA and/or RT settlement statements._

_** These determinants appear on the 5-minute Dispatch Interval settlement statements_

_Note: The ‘AS’ variables, referring to Ancillary Services (AS), defined above also contain the * or ** annotation as they collectively refer to a group of AS values._

### **C.2 Definitions**

Capitalized terms herein shall have the meaning provided in the <u>MISO Tariff, the NERC Reliability</u> Standards (“NERC Standards”), the NERC Glossary of Terms Used in Reliability Standards (“NERC Glossary”), or as defined by this document.

- **<u>Adjusted DA Schedules</u>** : DA_SCHD* and/or DA_AS_VOL* adjusted for any RT de-rates.

- **<u>As-Committed Offer</u>** : The Market Participant’s offer data at the close of the DA Energy and Operating Reserve Market or at the clock time the Resource is issued a RT commitment.

- **<u>As-Dispatched Offer</u>** : The Market Participant’s offer data at the close of the DA Energy and Operating Reserve Market or close of the RT Hour. The close of the RT Hour occurs 30 minutes prior to each Hour.

- **<u>Commitment Block</u>** <u>: A Commitment Block is a single set of MISO specified DA or RT SCUC</u> instructions. In short, a Commitment Block refers to a Call On / Call Off SCUC instruction pair. Adjacent or overlapping Commitment Blocks form a single continuous CP.

- **<u>Control Mode</u>** <u>: The Control Mode is a flag set by the Asset Owner that indicates the status of</u> each Resource.

- **<u>Cooling Time</u>** <u>: Cooling Time represents how long it takes a Resource to cool from a state of</u> hot to intermediate or from a state of hot to cold. Both of these values are submitted by Market Participants as part of their offer parameters. The Cooling Time is used to determine the state of the Resource for the next start-up (and the related Start-up Cost).

- **<u>CP Start Time</u>** <u>: Call On time of the CP as defined by the SCUC instructions.</u>

- **<u>CP Stop Time</u>** <u>: Call Off time of the CP as defined by the SCUC instructions</u>

- **<u>Curtailment Cost</u>** <u>: Dollar amount representing the cost incurred by the Market Participant for</u> operating a Demand Response Resource-Type I at the Targeted Demand Reduction Level

as submitted via an Hourly Curtailment Offer. Synonymous with No-Load Cost, unless otherwise specified.

- **<u>Demand Response Tool</u>** : A software application that performs Demand Response Resource enrollment, settlement, measurement and verification.

- **<u>Dispatchable Intermittent Resources</u>** : A Generation Resource whose Economic Maximum Dispatch is dependent on forecast-driven fuel availability.

- **<u>Fixed Dispatch</u>** <u>: See Attachment D of the Energy and Operating Reserve Markets BPM.</u>

- **<u>Hourly Production Cost</u>** : Collectively refers to No-Load Cost, Incremental Energy Cost and Operating Reserve Cost.

- **Hourly Maximum Energy Storage Level:** The maximum amount of Energy than may be stored by an Electric Storage Resource in a sustained basis in MWh.

- **<u>Initial Commit Status</u>** : Indicates the original commitment status for the initial Commitment Block within a CP.

- **<u>Meter_After</u>** <u>: DRR Metered MW 10 minutes after the beginning of a given Contingency</u> Reserve Deployment event

- **<u>Meter_Before</u>** <u>: DRR Metered value at the beginning of a given Contingency Reserve</u> Deployment event.

- **<u>Minimum Run Time</u>** <u>: See the Energy and Operating Reserve Markets BPM.</u>

- **<u>Notification Deadline</u>** : Compensation requested by the Market Participant for operating an On-Line Resource at zero (0) MW.

- **<u>Notification Deadline</u>** : The cut-off time, four hours prior to the operating hour, by which schedule changes must be reported to the Transmission Provider to enable it to reflect such changes in the RAC process.

- **<u>Notification Period Start</u>** : The CP Start Time minus the Start-up time minus Notification Time.

- **<u>Notification Window</u>** : The period of time bounded by the Notification Period Start and the CP Start Time.

- **<u>Off-Line</u>** <u>: The Resource has a breaker status of open and/or has a zero RES_LP_VOL**.</u>

- **<u>Off Duration</u>** <u>: See “Start-Up and Shut-Down Cost” section of this document.</u>

- **<u>On-Line</u>** <u>: The Resource has a breaker status of closed and/or has a non-zero</u> RES_LP_VOL**.

- **<u>Price Volatility</u>** <u>: Price variations that can exist between ex-ante and ex-post prices and</u> Dispatch Interval ex-post to hourly ex-post prices.

- **<u>Regulation</u>** <u>: Deployed Regulating Reserve.</u>

- **<u>Regulating Mileage Offer</u>** : The price, in dollars per MW, at which a Regulating qualified Resource has agreed to provide Regulating Mileage.

- **<u>Regulating Reserve Capacity Offer</u>** : The price, in dollars per MW per Hour, at which a Regulating qualified Resource has agreed to sell Regulating Reserve

- **<u>Regulating Reserve Total Offer</u>** : The sum of Regulating Reserve Capacity Offer and the Regulating Mileage Offer adjusted by the Regulating Mileage Deploy Ratio (REG_MIL_DPL_RATIO).

- **<u>RSG Market Value</u>** <u>: Energy and Operating Reserve Revenue.</u>

- **<u>RT_ENERGY_DISP_STATUS</u>** : Represents Market Participant submitted Real-Time Energy Dispatch Status

- **<u>Shut-Down Cost</u>** <u>: Dollar amount representing all fixed costs incurred by the Market</u> Participant associated with fulfilling a MISO commitment associated with a Demand Response Resource-Type I as submitted via a Shut-Down Offer.

- **<u>Start Time Window</u>** <u>: The Start Time Window is the period between the CP Stop Time of the</u> first non-contiguous Commitment Block preceding the CP and the CP Stop Time of the CP.

- **<u>Start-Up Cost</u>** <u>: Dollar amount representing all fixed costs incurred by the Market Participant</u> associated with fulfilling a MISO commitment associated with a Generation Resource or Demand Response Resource-Type II as submitted via a Start-up Offer.

- **<u>Total Production Cost</u>** : Collectively refers to Hourly Production Costs and Start-up and/or Shut-Down Cost.

### **D. Calculations**

### **D.1 Resource Load Profiled Volume (RES_LP_VOL**)**

Resource Load Profiled Volume (RES_LP_VOL**) represents 5-minute Real-Time Metered Actual Volume (RT_ACT_MTR) or the Resource Dispatch Interval Telemetry Volume (TEL_VOL**) adjusted for hourly or 15-minute RT_ACT_MTR. If no RT_ACT_MTR is supplied for a given Resource, the Dispatch Interval RES_LP_VOL** will be equal to the TEL_VOL**. Please see the “Data Substitution Hierarchy” section in this document for more detail about the data substitution hierarchy.

**NOTE:** If no Telemetry Volume (TEL_VOL**) or other substituted data  exists except for the RT_ACT_MTR value or the absolute value of ATE is less than 0.5 MW, all Dispatch Interval RES_LP_VOL** will be equal to RT_ACT_MTR for the given time period.

##### **D.1.1 Calculation Overview**

If the RT_ACT_MTR is submitted on a 5-minute time interval, then  RES_LP_VOL** is calculated as follows:

1. RES_LP_VOL** = RT_ACT_MTR**

If the RT_ACT_MTR is submitted on a 15-minute timer interval, then RES_LP_VOL** is calculated according to the following steps:

1. Calculate the 15-minute Alternate Total Energy (ATE) for each Resource.

- 3

- ATE = (  TEL_VOL ) / 3 _i_ = 1

**Where** : i represents each Dispatch Interval in the 15-minute interval.

2. Calculate the difference between Real-Time Metered Billable Volume (RT_BLL_MTR*) and ATE (ACT_BLL_DIFF).

**IF** RT_ACT_MTR EXISTS **THEN**

RT_BLL_MTR = RT_ACT_MTR

###### **ELSE**

RT_BLL_MTR = ATE

###### **END IF**

ACT_BLL_DIFF = RT_BLL_MTR – ATE

_Note: If RT_ACT_MTR does not exist, ACT_BLL_DIFF = 0_

3. Calculate the positive Normalized Weighting Factor (NWFi) for each Dispatch Interval. The NWFi is calculated as the absolute value of each TEL_VOL**, divided by the average of the absolute value of the TEL_VOL** for every Dispatch Interval in the 15minute interval.

3 NWFi = ABS ( TEL_VOL ) / {  ABS (  TEL_VOL ) / 3 } _i_ = 1

4. Calculate the RES_LP_VOL** as the sum of (1) the TEL_VOL** and (2) the product of (a) the ACT_BLL_DIFF and (b) the NWFi.

RES_LP_VOL = TEL_VOL + ( ACT_BLL_DIFF × NWFi )

If the RT_ACT_MTR is submitted on an hourly time interval, then RES_LP_VOL** is calculated according to the following steps:

1. Calculate the hourly Alternate Total Energy (ATE) for each Resource.

12 ATE = (  TEL_VOL ) / 12 _i_ = 1

**Where** : i represents each Dispatch Interval in the Hour.

2. Calculate the difference between Real-Time Metered Billable Volume (RT_BLL_MTR*) and ATE (ACT_BLL_DIFF).

**IF** RT_ACT_MTR EXISTS **THEN**

RT_BLL_MTR = RT_ACT_MTR

###### **ELSE**

RT_BLL_MTR = ATE

###### **END IF**

ACT_BLL_DIFF = RT_BLL_MTR – ATE

_Note: If RT_ACT_MTR does not exist, ACT_BLL_DIFF = 0_

3. Calculate the positive Normalized Weighting Factor (NWFi) for each Dispatch Interval. The NWFi is calculated as the absolute value of each TEL_VOL**, divided by the average of the absolute value of the TEL_VOL** for every Dispatch Interval in the Hour.

12 NWFi = **ABS** ( TEL_VOL ) / { ABS (  TEL_VOL ) / 12 } _i_ = 1

4. Calculate the RES_LP_VOL** as the sum of (1) the TEL_VOL** and (2) the product of (a) the ACT_BLL_DIFF and (b) the NWFi.

RES_LP_VOL = TEL_VOL + ( ACT_BLL_DIFF × NWFi )

### **D.2 Hourly Net Regulation Adjustment Amount (RT_ASM_NRGA*)**

Hourly Net Regulation Adjustment Amount (RT_ASM_NRGA*) is calculated in each Dispatch Interval for Resources with Ramped Regulation Deployment (REG_DEPL**). For Dispatch Intervals in which the REG_DEPL** is equal to zero, Dispatch Interval NRGA (NRGAi) is not calculated, and is therefore assumed to be zero. For Dispatch Intervals in which RES_LP_VOL** is equal to zero, Dispatch Interval NRGA (NRGAi) is not calculated, and is therefore assumed to be zero. For more information on the REG_DEPL**, please see the “Ramped Regulation Deployment Calculation” section of this document.

Regulation is deployed in an upward or downward direction. For each Dispatch Interval, an average Regulation deployment above the Resource’s Average Basepoint (AVG_BP**) results in a positive REG_DEPL**, while an average Regulation deployment below the Resource’s AVG_BP** results in a negative REG_DEPL**.

In Dispatch Intervals with positive REG_DEPL** and a RT Offer Curve greater than the Dispatch Interval Real-Time Locational Marginal Price (RT_LMP_EN_INT**), the NRGAi is a payment to the Resource to ensure that the Resource receives full compensation for the Energy it produced. In Dispatch Intervals with positive REG_DEPL** and a RT Offer Curve less than the RT_LMP_EN_INT**, the NRGAi is a charge to the Resource to ensure that MISO does not overpay the Resource for Energy reserved and paid for in the Regulating Reserve Market.

In Dispatch Intervals with negative REG_DEPL** and a RT Offer Curve greater than the RT_LMP_EN_INT**, the NRGAi is a charge to the Resource to ensure that MISO does not overpay the Resource for Energy reserved and paid for in the Regulating Reserve Market. In Dispatch Intervals with a negative REG_DEPL** and a RT Offer Curve less than the RT_LMP_EN_INT**, the NRGAi is a payment to the Resource since it is being forced to buy out of its Day-Ahead position or is missing out on an opportunity to profit from producing Energy it otherwise would have produced but for the reduced downward Regulation deployment.

##### **D.2.1 Calculation Overview**

NRGAi with positive REG_DEPL** is the difference between (1) the result of (RAO_MW – AVG_BP**) × RT_LMP_EN_INT**, and (2) the RT Area Under the Offer Curve (AUC) from AVG_BP** to Regulation Actual Output (RAO_MW). NRGAi with negative REG_DEPL** is the difference between (1) the RT AUC from RAO_MW to AVG_BP **, and (2) the result of (AVG_BP** - RAO_MW) × RT_LMP_EN_INT**. The AUC is further described in the “Area Under the Offer Curve” section of this document.

NRGAi **= IF** REG_DEPL > 0 **THEN**

<!-- Start of picture text -->
RAO _ MW<br>NRGAi = (1/12) × ( (RAO_MW – AVG_BP) × RT_LMP_EN_INT - RT _ Offer _ Curve  )<br><br>AVG _ BP<br><!-- End of picture text -->

**ELSEIF** REG_DEPL < 0 **THEN**

<!-- Start of picture text -->
AVG _ BP<br>NRGAi = (1/12) × (  RT _ Offer _ Curve  - ( AVG_BP – RAO_MW ) × RT_LMP_EN_INT )<br><br>RAO _ MW<br><!-- End of picture text -->

###### **ELSE**

NRGAi = 0

**END IF Where:** RAO_MW =

**IF** REG_DEPL > 0 **THEN**

RAO_MW = MAX ( AVG_BP, MIN ( -RES_LP_VOL, AVG_SP ) )

**ELSEIF** REG_DEPL < 0 **THEN**

RAO_MW = MIN ( AVG_BP, MAX ( -RES_LP_VOL, AVG_SP ) )

###### **ELSE**

RAO_MW = AVG_BP

**END IF**

The Resource’s RT_ASM_NRGA* is calculated by summing the NRGAi amounts for the hour. 12 RT_ASM_NRGA = (  _NRGAi_ ) _i_ = 1

### **D.3 Excessive/Non-Excessive/Deficient Energy**

Dispatch Interval Excessive Energy (EXEi) and Dispatch Interval Deficient Energy (DFEi) are calculated whenever a Resource’s RES_LP_VOL** is outside of its Dispatch Interval Excessive Energy Threshold (EXE_Ti) or Dispatch Interval Deficient Energy Threshold (DFE_Ti). The Dispatch Interval Excessive Energy tolerance band or Dispatch Interval Deficient Energy tolerance band can be no less than 6 MW and no greater than 30 MW. A Generation Resource’s EXE_Ti and DFE_Ti are calculated around the Dispatch Interval Average Setpoint Instruction (AVG_SPi). The thresholds are also adjusted (RAMP_ADJ) for the ramp that is utilized and shared between the Basepoint Difference (BP_DIFF) and Ramped Regulation Deployment (REG_DEPL**).

The Real-Time Ramp Rate (RT_RRi) for a Dispatch Interval is determined by using the Bidirectional Ramp Rate (BI_RRi**), Up Ramp Rate (UP_RRi**), and Down Ramp Rate (DN_RRi**) which are the values used by the UDS for the given Dispatch Interval.  These values are determined based on the following hierarchy:

1. Ramp Rate override

2. Ramp Rate Curve enabled

3. Hourly Offer Ramp Rate

4. Default Offer Ramp Rate

DIRs which use the MISO Dispatch Interval forecast (DIR_FC set to ‘1’) will only be assessed Excessive Energy (EXE) and Deficient Energy (DFE) in the intervals in which the Resource is economically dispatched below the forecast or receives an Uninstructed Deviation Enhancement(UDE) Reason Code of 2, 3, or 6, otherwise DIRs which use their own forecast (DIR_FC set to ‘0’) will be assessed EXE and DFE the same as conventional Generation Resources. Hybrid Resources registered as DIRs must use their own forecast (DIR_FC set to ‘0’) and will be assessed EXE and DFE the same as conventional Generation Resources. Additional information regarding the UDE Reason Codes can be found in the Energy and Operating Reserve Markets BPM.

##### **D.3.1** Threshold Overview

**a. For a Generation Resource, Demand Response Resource – Type II,  and External Asynchronous Resource, the EXE_Ti and DFE_Ti are calculated as follows:**

**IF** DISP = 1 **AND** EEEF** = 0 **AND** ( RES_LP_VOL < 0 OR BP > 0 ) **THEN**

- EXE_Ti = AVG_SPi + **MIN** ( 30, **MAX** ( 6, ( **MIN** ( 5 × RT_RRi , 12% × AVG_SP ) ) ) ) – **MIN** ( RAMP_ADJ, 0 )

DFE_Ti = AVG_SPi - **MIN** ( 30, **MAX** ( 6, ( **MIN** ( 5 × RT_RRi , 12% × AVG_SP ) ) ) ) – **MAX** ( RAMP_ADJ, 0 )

###### **ELSE**

EXE_Ti = - RES_LP_VOL DFE_Ti = - RES_LP_VOL

###### **END IF**

###### **Where** : **AVG_SPi = AVG_BP + REG_DEPL**

RAMP_ADJ =

**IF** ( BP_DIFF > 0 AND REG_DEPL > 0 ) **THEN MIN** ( BP_DIFF , REG_DEPL ) **ELSEIF** ( BP_DIFF < 0 AND REG_DEPL < 0 ) **THEN MAX** ( BP_DIFF , REG_DEPL ) **ELSE** RAMP_ADJ = 0 **END IF**

RT_RRi = **IF** DISP = 0 **THEN** 0 **ELSEIF** ( RT_REG_MW > 0 AND REG_SS_MW > 0 ) **THEN** BI_RRi **ELSEIF** ( BP_DIFF > 0 ) **THEN** UP_RRi **ELSEIF** ( BP_DIFF < 0 ) **THEN** DN_RRi **ELSE** ( UP_RRi + DN_RRi) / 2 **END IF**

_Note: In the event that the Dispatch Interval EXE_Ti or DFE_Ti are negative and EEEF**=0, the EXE_Ti and/or DFE_Ti will be set equal to zero._

**b. For Dispatchable Intermittent Resources (DIRs), the EXE_Ti and DFE_Ti are calculated as follows:**

**IF** DISP = 1 **AND** EEEF** = 0 **AND** ( RES_LP_VOL < 0 OR BP > 0 ) **AND** [ DIR_FC = ”PARTICIPANT” **OR** ( DIR_FC = ”MISO” **AND** (UDE_REASON_CODE in (2, 3, 6)) ) ] **THEN**

EXE_Ti = AVG_SPi + **MIN** ( 30, **MAX** ( 6, ( **MIN** ( 5 × RT_RRi , 4% × AVG_SP ) ) ) ) – **MIN** ( RAMP_ADJ, 0 )

IF DISP = 1 AND EEEF** = 0 AND ( RES_LP_VOL < 0 OR BP > 0 ) AND [ DIR_FC = ”PARTICIPANT” OR ( DIR_FC = ”MISO” AND ( BP < ECO_MAX ) AND (UDE_REASON CODE = 3) AND ( MARG_COST >= RT_LMP_EN_INT ) ) ] THEN

DFE_Ti = AVG_SPi - **MIN** ( 30, **MAX** ( 6, ( **MIN** ( 5 × RT_RRi , 4% × AVG_SP ) ) ) ) – **MAX** ( RAMP_ADJ, 0 )

###### **ELSE**

EXE_Ti = - RES_LP_VOL DFE_Ti = - RES_LP_VOL

###### **END IF**

**Where** :

**IF** DIR_FC = “PARTICIPANT” **THEN** MP Forecast **IF** DIR_FC = “MISO” **THEN** MISO Forecast

AVG_SPi = AVG_BP + REG_DEPL

RAMP_ADJ =

**IF** ( BP_DIFF > 0 AND REG_DEPL > 0 ) **THEN MIN** ( BP_DIFF , REG_DEPL ) **ELSEIF** ( BP_DIFF < 0 AND REG_DEPL < 0 ) **THEN MAX** ( BP_DIFF , REG_DEPL ) **ELSE** RAMP_ADJ = 0 **END IF**

RT_RRi = **IF** DISP = 0 **THEN**

0 **ELSEIF** ( RT_REG_MW > 0 AND REG_SS_MW > 0 ) **THEN** BI_RRi **ELSEIF** ( BP_DIFF > 0) **THEN** UP_RRi **ELSEIF** ( BP_DIFF < 0) **THEN** DN_RRi **ELSE** ( UP_RRi + DN_RRi) / 2 **END IF**

_Note: In the event that the Dispatch Interval EXE_Ti or DFE_Ti are negative and EEEF**=0, the EXE_Ti and/or DFE_Ti will be set equal to zero._

**c. For a Demand Response Resource – Type I, the EXE_Ti and DFE_Ti are calculated as follows:**

**IF** EEEF** = 0 **AND** ( RES_LP_VOL < 0 OR BP > 0 ) **THEN** EXE_Ti = BPi + **MIN** ( 30, **MAX** ( 6, ( 12% × BP ) ) )

DFE_Ti = BPi - **MIN** ( 30, **MAX** ( 6, ( 12% × BP ) ) )

###### **ELSE**

EXE_Ti = - RES_LP_VOL DFE_Ti = - RES_LP_VOL

###### **END IF**

_Note: In the event that the Dispatch Interval EXE_Ti or DFE_Ti are negative and EEEF**=0, the EXE_Ti and/or DFE_Ti will be set equal to zero._

**d. For Electric Storage Resources, the EXE_Ti and DFE_Ti are calculated as follows:**

**IF** DISP = 1 **AND** EEEF** = 0 AND (BP <> 0 OR REG_DEPL <> 0 OR RES_LP_VOL <> 0) **THEN**

EXE_Ti = AVG_SPi + **MIN** ( 30, **MAX** ( **MIN** ( 6, 10% * Hourly Maximum Energy Storage Level ), **MIN** ( 5 × RT_RRi , 12% × AVG_SP ) ) ) ) – **MIN** ( RAMP_ADJ, 0 )

DFE_Ti = AVG_SPi - **MIN** ( 30, **MAX** ( **MIN** ( 6, 10% * Hourly Maximum Energy Storage Level ), **MIN** ( 5 × RT_RRi , 12% × AVG_SP ) ) ) ) – **MAX** ( RAMP_ADJ, 0 )

###### **ELSE**

EXE_Ti = - RES_LP_VOL DFE_Ti = - RES_LP_VOL

**END IF**

**Where** : **AVG_SPi = AVG_BP + REG_DEPL**

RAMP_ADJ = **IF** ( BP_DIFF > 0 AND REG_DEPL > 0 ) **THEN MIN** ( BP_DIFF , REG_DEPL ) **ELSE IF** ( BP_DIFF < 0 AND REG_DEPL < 0 ) **THEN MAX** ( BP_DIFF , REG_DEPL ) **ELSE** RAMP_ADJ = 0 **END IF**

RT_RRi = **IF** DISP = 0 **THEN** 0 **ELSE IF** ( RT_REG_MW > 0 AND REG_SS_MW > 0 ) **THEN** BI_RRi **ELSE IF** ( BP_DIFF > 0 ) **THEN** UP_RRi **ELSE IF** ( BP_DIFF < 0 ) **THEN** DN_RRi **ELSE** ( UP_RRi + DN_RRi) / 2 **END IF**

##### **D.3.2 Failure to Follow Dispatch Flag (FFDF):**

###### **a. Dispatch Interval EXE_INT** and DFE_INT****

An intermediate Dispatch Interval calculation of Excessive (EXE_INT**) and Deficient (DFE_INT**) Energy will occur within a given Hour to check for hourly Failure to Follow Dispatch Flag (FFDF_HRLY*) status.  The hourly FFDF_HRLY* is set to true (1 or “Y”) when there is EXE_INT, DFE_INT or any combination thereof in four (4) or more consecutive Dispatch Intervals within the Hour for resources other than DIRs. For DIRs, the hourly FFDF_HRLY* is set to true (1 or “Y”) when EXE_INT or DFE_INT is non-zero in one Dispatch Interval.  The Dispatch Interval EXE_INT and DFE_INT are calculated as follows:

EXE_INT = **MAX** ( **-** RES_LP_VOL – EXE_Ti ,0 ) DFE_INT = **MAX** ( DFE_Ti – MAX ( **-** RES_LP_VOL , 0 ) ,0 )

The Dispatch Interval EXEi** and DFEi** are then calculated as follows:

**IF** FFDF_HRLY = 1 **THEN** EXEi = EXE_INT DFEi = DFE_INT

###### **ELSE**

EXEi = 0 DFEi = 0

###### **END IF**

Dispatch Interval EXEi and DFEi are also integrated to arrive at the hourly EXE* and DFE* amounts when Failure to Follow Dispatch Flag (FFDF*) is set to true (1 or “Y”) for that Hour.

**IF** FFDF_HRLY = 1 **THEN**

<!-- Start of picture text -->
12<br>EXE_HRLY =  (  EXEi ) / 12<br>i = 1<br>12<br>DFE_HRLY =  (  DFEi ) / 12<br>i = 1<br><!-- End of picture text -->

###### **ELSE**

EXE_HRLY = 0 DFE_HRLY = 0

###### **END IF**

EXE_HRLY* and DFE_HRLY* are used in the calculation of Real-Time Revenue Sufficiency Guarantee charges.

###### **b. Dispatch Interval Non-Excessive Energy (NXEi)**

For a Generation Resource, Demand Response Resource – Type II, and External Asynchronous Resource, the NXEi is calculated as follows:

**IF** DISP = 1 **AND** EEEF** = 0 **AND** ( RES_LP_VOL < 0 OR BP > 0 OR REG_DEPL <> 0) **AND** FFDF_HRLY = 1 **THEN**

NXEi = MIN ( **-** RES_LP_VOL, EXE_Ti ) **ELSE**

NXEi = **-** RES_LP_VOL **END IF**

_For a Demand Response Resource – Type I, the NXEi is calculated as follows:_

**IF** EEEF** = 0 **AND** ( RES_LP_VOL < 0 OR BP > 0) **AND** FFDF_HRLY = 1 **THEN** NXEi = MIN ( **-** RES_LP_VOL, EXE_Ti )

**ELSE**

NXEi = **-** RES_LP_VOL **END IF**

For Electric Storage Resources, the NXEi is calculated as follows:

**IF** DISP = 1 **AND** EEEF** = 0 **AND** AVG_SP > 0 **AND** FFDF_HRLY = 1 **THEN** NXEi = MIN ( **-** RES_LP_VOL, EXE_Ti )

###### **ELSE IF**

DISP = 1 **AND** EEEF** = 0 **AND** AVG_SP <= 0 **AND** FFDF_HRLY = 1 **THEN** NXEi = MIN ( **-** RES_LP_VOL, DFE_Ti ) **ELSE** NXEi = **-** RES_LP_VOL **END IF**

###### **c. Dispatch Interval Excessive and Deficient Energy Withdrawal**

For Electric Storage Resources, an intermediate Dispatch Interval calculation Excessive Energy Withdrawal (EEW_INT) and Deficient Energy Withdrawal (DEW_INT) will occur within a given Hour to check for hourly Failure to Follow Dispatch Flag (FFDF_HRLY*) status.  The hourly FFDF_HRLY* is set to true (1 or “Y”) when there is EXE_INT, DFE_INT, EEW_INT, DEW_INT or

any combination thereof in four (4) or more consecutive Dispatch Intervals within the Hour.  The Dispatch Interval EEW_INT and DEW_INT are calculated as follows:

EEW_INT = **MAX** ( ( MIN (DFE_Ti, 0) – RES_LP_VOL*-1), 0) DEW_INT = **MAX** ( (RES_LP_VOL*-1 – MIN ( EXE_Ti, 0 )), 0)

The Dispatch Interval EEWi** and DEWi** are then calculated as follows:

**IF** FFDF_HRLY = 1 **THEN**

EEWi = EEW_INT DEWi = DEW_INT

###### **ELSE**

EEWi = 0

DEWi = 0

**END IF**

#### **D.3.3** Excessive Energy Price (EXP**)

Resource Excessive Energy (EXE**) is settled at the Excessive Energy Price (EXP**) as the Excessive Energy Amount (RT_ASM_EXE*).  EXP is calculated for each Dispatch Interval in which there is EXE based on the following calculations.

##### **D.3.3.1 Calculation Overview**

For a Generation Resource (except DIR) and External Asynchronous Resource, the Dispatch Interval EXPi** is calculated as follows:

**IF** EXEi > 0 **THEN**

EXPi = **MIN** ( RT_LMP_EN_INT , MAX ( Offer@AVG_BP, 0 ) )

###### **ELSE**

EXPi = 0

###### **END**

For a Dispatchable Intermittent Resource (DIR), the Dispatch Interval EXPi** is calculated as follows:

**IF** EXEi > 0 **THEN**

EXPi = **MIN** ( RT_LMP_EN_INT , Offer@AVG_BP )

**ELSE**

EXPi = 0

**END**

For a Demand Response Resource – Type I and Demand Response Resource – Type II, when the lesser of RT_LMP_EN_INT and Offer Price is equal to or greater than the Net Benefits Price Threshold, the Dispatch Interval EXPi** is calculated as follows:

**IF** EXEi > 0 **AND MIN (** RT_LMP_EN_INT, Offer@AVG_BP ) >= NBPT **THEN** EXPi = MIN ( RT_LMP_EN_INT, Offer@AVG_BP )

###### **ELSE**

EXPi = 0

**END**

##### **D.3.3.1.1** Offer@AVG_BP

The Offer@AVG_BP is calculated depending upon whether the Resource offer prices were submitted as piece-wise linear or block type. If the Offer Curve is piece-wise linear, the Offer@AVG_BP is determined by identifying the two Resource offer points that the AVG_BP** falls between, and then using a linear model (slope of line) to interpolate the corresponding Offer@AVG_BP between the two nearest generation offer points.

For example, on the Offer Curve below containing Price (P) and MW segments, the calculation of the Offer@AVG_BP is as follows:

Offer@AVG_BP = Slope × ( AVG_BP – MW3 ) + P3

**Where:**

Slope = ( P4 – P3 ) / ( MW4 – MW3 )

###### **EXPi Determination with a Piece-wise Linear Offer Curve**

<!-- Start of picture text -->
MW4, P4<br>Offer@AVG_BP<br>MW3, P3<br> $/MW (P)<br>MW2 ,P2<br>AVG_BP**<br>MW1, P1<br> MW<br><!-- End of picture text -->

If the offer curve is a block type, offer price Pn is considered valid up to MWn. Therefore, the AVG_BP** falling on block n will have an offer price of Pn.

For example, on the Offer Curve below containing Price (P) and MW segments, the calculation of the Offer@AVG_BP is as follows:

Offer@AVG_BP = P4

###### **EXPi Determination with a Block Offer Curve**

<!-- Start of picture text -->
MW5, P5<br>Offer@AVG_BP<br>MW4, P4<br>$/MW (P)  MW3, P3<br>AVG_BP**<br>MW2 ,P2<br>MW1, P1<br>MW<br><!-- End of picture text -->

#### **D.3.4** Excessive Withdrawal Price (EWP**)

Excessive Energy Withdrawal (EEW**) is settled at the Excessive Withdrawal Price (EWP**) as part of the Excessive Energy Amount (RT_ASM_EXE*).  EWP is calculated for each Dispatch Interval in which there is EEW based on the following calculations.

##### **D.3.4.1 Calculation Overview**

For a Electric Storage Resource, the Dispatch Interval EWPi** is calculated as follows:

**IF** EEWi > 0 **THEN**

EWPi = **MAX** ( **MAX** ( Offer@AVG_BP, 0 ), **MAX** ( RT_LMP_EN_INT, 0 ))

**ELSE**

EWPi = 0

**END**

#### **D.3.5 Failure to Follow Dispatch Charge (FFDF_CHi)**

When the Hourly Failure to Follow Dispatch Flag is 1, a charge will be calculated for all dispatch intervals a resource has Dispatch Interval Excessive Energy (EXEi), Dispatch Interval Deficient Energy (DFEi), Dispatch Interval Excessive Withdrawal (EEWi) and Dispatch Interval Deficient Energy (DEWi). The FFDF_CHi is calculated as follows:

IF FFDF_HRLY = 1 AND EXEi <> 0 THEN IF LMP_CC < 0 THEN -1 * LMP_CC * EXEi / 12 ELSE

IF FFDF_HRLY = 1 AND DFEi <> 0 THEN IF LMP_CC > 0 THEN LMP_CC * DFEi / 12 ELSE

IF FFDF_HRLY = 1 AND EEWi <> 0 THEN IF LMP_CC > 0 THEN LMP_CC * EEWi / 12 ELSE

IF FFDF_HRLY = 1 AND DEWi <> 0 THEN IF LMP_CC < 0 THEN -1 * LMP_CC * DEWi / 12 END IF

The dispatch interval amounts will be summed by the hour and included as a component of the Real Time Excessive Deficient Energy Deployment Charge Amount.

### **D.4 Real-Time Economic Minimum/Maximum Dispatch**

The Hourly Real-Time Maximum Dispatchable Volume (RT_MAX_DSP*) and Hourly Real-Time Minimum Dispatchable Volume (RT_MIN_DSP*) are inputs to the Real-Time Revenue Sufficiency Guarantee First Pass Distribution Amount (RT_RSG_DIST1*) calculation.

##### **D.4.1 Calculation Overview**

RT_MAX_DSP* and RT_MIN_DSP* are the integration of the Dispatch Interval Real-Time Maximum Dispatchable Volume (RT_MAX_DSP**) and Dispatch Interval Real-Time Minimum Dispatchable Volume (RT_MIN_DSP**), respectively. In general, if a given Resource is Dispatchable (DISP) and can be dispatched to within its economic limits, based on the Real-Time Ramp Rate (RT_RR), then the RT_MIN_DSP and RT_MAX_DSP are equal to the RT_ECON_MIN and RT_ECON_MAX, respectively. For Intermittent Resources, RT_MIN_DSP and RT_MAX_DSP is equal to the negative of the Resource Load Profile Volume (RES_LP_VOL**), with a minimum of zero. For Dispatchable Intermittent Resources, RT_MAX_DSP is equal to the DIR_FORECAST_MAX. In the event that a given Resource is not DISP and cannot be dispatched to within its economic limits, based on the RT_RR, then the

RT_MIN_DSP and RT_MAX_DSP are equal to the negative of the RES_LP_VOL**, with a minimum of zero. In the event that a given Resource submits a Real-Time Self-Schedule MW (ENERGY_SS_MW) greater than zero and its Real-Time energy dispatch status (RT_ENERGY_DISP_STATUS) is Self-Schedule (SS), the Adjusted Real-Time Economic Minimum (ADJ_RT_ECON_MIN) is equal to the greater of the ENERGY_SS_MW and the RT_ECON_MIN, and the Adjusted Real-Time Economic Maximum (ADJ_RT_ECON_MAX) is equal to the greater of the ENERGY_SS_MW and the RT_ECON_MAX.

The following shows how the RT_MIN_DSP and RT_MAX_DSP are calculated for each Dispatch Interval:

- **IF** ENERGY_SS_MW > 0 **AND** RT_ENERGY_DISP_STATUS = “SS" **THEN** ADJ_RT_ECON_MIN = **MAX** ( RT_ECON_MIN, ENERGY_SS_MW )

ADJ_RT_ECON_MAX = **MAX** ( RT_ECON_MAX, ENERGY_SS_MW )

###### **ELSE**

ADJ_RT_ECON_MIN = RT_ECON_MIN

ADJ_RT_ECON_MAX = RT_ECON_MAX

###### **END IF**

**IF** –RES_LP_VOL <= 0 MW **AND** DISP = FALSE **THEN**

RT_MIN_DSP = 0

RT_MAX_DSP = 0

**ELSE IF** RESOURCE TYPE = INTERMITTENT **THEN**

RT_MIN_DSP = **MAX** ( ( -RES_LP_VOL ) , 0 )

RT_MAX_DSP = **MAX** ( ( -RES_LP_VOL ) , 0 )

**ELSE IF** DISP = FALSE **THEN**

RT_MIN_DSP = **MAX** ( ( -RES_LP_VOL ) , 0 )

RT_MAX_DSP = **MAX** ( ( -RES_LP_VOL ) , 0 )

**ELSE IF** RESOURCE TYPE = DIR **THEN**

RT_MAX_DSP = DIR_FORECAST_MAX

RT_MIN_DSP = **MAX** ( ADJ_RT_ECON_MIN , 0 )

###### **ELSE**

RT_MIN_DSP = **MAX** ( ADJ_RT_ECON_MIN , 0 )

RT_MAX_DSP = **MAX** ( ADJ_RT_ECON_MAX , 0 )

###### **END IF**

**IF** RESOURCE TYPE = ESR AND RT_ENERGY_DISP_STATUS = “SS” **THEN** ADJ_RT_ECON_MIN = MAX (RT_ECON_MIN, ENERGY_SS_MW)

ADJ_RT_ECON_MAX = MAX (RT_ECON_MAX, ENERGY_SS_MW)

###### **ELSE**

ADJ_RT_ECON_MIN = RT_ECON_MIN

ADJ_RT_ECON_MAX = RT_ECON_MAX

###### **END IF**

**IF** RESOURCE TYPE = ESR AND DISP = FALSE **THEN**

RT_MIN_DSP = -RES_LP_VOL

RT_MAX_DSP = -RES_LP_VOL

###### **ELSE**

RT_MIN_DSP = ADJ_RT_ECON_MIN

RT_MAX_DSP = ADJ_RT_ECON_MAX

###### **END IF**

Once the RT_MAX_DSP** and RT_MIN_DSP** values are calculated for each Dispatch Interval, these values are integrated and transferred to Market Settlements as the RT_MAX_DSP* and RT_MIN_DSP*, respectively.

<!-- Start of picture text -->
12<br>RT_MAX_DSP =   ( RT_MAX_DSP ) / 12<br>i = 1<br>12<br>RT_MIN_DSP =  ( RT_MIN_DSP ) / 12<br>i = 1<br>n<br>RT_MAX_DSP_RR =   ( RT_MAX_DSP ) / n<br>i = 1<br>n<br>RT_MIN_DSP_RR =   ( RT_MIN_DSP ) / n<br>i = 1<br><!-- End of picture text -->

Where:

n is the number of committed intervals within the market hour.

### **D.5 Hourly Real Time Dispatch Target for Energy**

Hourly Real-Time Dispatch Target for Energy (RT_DSP_TARG_EN*) is input to the Real-Time Revenue Sufficiency Guarantee First Pass Distribution Amount (RT_RSG_DIST1*) calculation.

Real Time Dispatch Target for Energy is the hourly integration of average basepoint for a given Resource.

<!-- Start of picture text -->
12 <br>RT_DSP_TARG_EN =   AVG _ BP  /12<br> i = 1 <br><!-- End of picture text -->

### **D.6 Hourly Notification Deadline and As-Committed Economic Minimum/Maximum Volume Proration**

The Hourly Notification Deadline and As-Committed Economic Minimum Volume (NDL_ECON_MIN* and AC_ECON_MIN*) and Hourly Notification Deadline and As-Committed Economic Maximum Volume (NDL_ECON_MAX* and AC_ECON_MAX*) for a given Resource are set to zero if either the Resource is not committed or its Notification Deadline commitment status is Outage, Not Available, or Not Participate; otherwise they are prorated based on the number of committed minutes in the market hour.

For example, a resource has a Commitment Period of 7:45 – 9:00. The offered NDL_ECON_MIN* and RT_ECON_MIN* volume is 50 MW. The offered NDL_ECON_MAX* and RT_ECON_MAX volume is 150 MW. This would result in the following hourly volumes:

###### <u>HE 8</u>

NDL_ECON_MIN and AC_ECON_MIN = 50 MW × (15 min/60 min) = 12.5 MW NDL_ECON_MAX and AC_ECON_MAX = 150 MW × (15 min/60 min) = 37.5 MW

###### <u>HE 9</u>

NDL_ECON_MIN and AC_ECON_MIN = 50 MW × (60 min/60 min) = 50 MW NDL_ECON_MAX and AC_ECON_MAX = 150 MW × (60 min/60 min) = 150 MW

### **D.7 Day-Ahead and Real-Time Revenue Sufficiency Guarantee Make Whole Payment (DA_RSG_MWP* and RT_RSG_MWP*)**

Resources economically committed by MISO that receive SCUC instructions in the DA and RT Energy and Operating Reserve Markets are guaranteed recovery of their Total Production Costs, providing they meet specified eligibility criteria. A settlement calculation compares the Hourly Real-Time Market Energy Amount (RT_MKT_EN_VAL) and/or the Daily Day-Ahead Revenue Sufficiency Market Energy Amount (DA_RSG_EN_VAL_TOTAL) to the Total Production Cost during the relevant SCUC instructed hours of operation. In the DA Energy and Operating Reserve Market, the comparison occurs across all eligible hours within a single Operating Day (OD). In the RT Energy and Operating Reserve Market, the comparison occurs across the hours of each Commitment Period (CP) within a single OD.

##### **D.7.1 Calculation Overview**

For the DA Energy and Operating Reserve Market, if the DA_RSG_EN_VAL_TOTAL is less than the sum of the eligible Total Production Cost, the difference is credited to the Market Participant as a Day-Ahead As-Offered Make Whole Payment (DA_ASOF_MWP*). For the RT Energy and Operating Reserve Market, if the RT_RSG_EN_VAL_CP is less than the sum of the eligible Total Production Cost, the difference is credited to the Market Participant as Real-Time As-Offered Make Whole Payment (RT_ASOF_MWP*). In order to be eligible for full payment of RT_ASOF_MWP*, Resources must satisfy the Real-Time RSG Full Payment Criteria; otherwise, failure of the specified criteria may result in a reduced RT_ASOF_MWP*. For more information regarding the Hourly settlement calculations of DA_ASOF_MWP* and RT_ASOF_MWP* please see Market Settlements Calculation Guide.

The calculation for a DRR-I differs only in the name associated to each cost above. For a DRR I, Shut-Down Cost is equivalent to Start-up Cost and Curtailment Cost is equivalent to No-Load Cost. Furthermore, a DRR-I can only clear Energy, Spinning Reserve, Supplemental Reserve, and/or offline Short-Term Reserve, so for the purposes of DRR-I MWP, Regulating Reserve Costs are assumed to be zero.

##### **D.7.2 Start-up and Shut-Down Cost**

Start-Up Cost represents all costs associated with making a Resource available at the start of the CP. The Start-Up Cost should include all fixed costs associated with being available at the beginning of the CP.

Start-Up Cost is calculated using three sets of Market Participant submitted data: 1) Cooling Time, 2) Start-Up Time, and 3) Start-Up Offer. This data is organized into three states: cold, intermediate and hot. Only a single Shut-Down Time and Shut-Down Cost value may be submitted for a DRR I.

###### **Start-Up and Shut-Down Cost Submitted Data**

|**State**|**Cooling Time**|**Start-Up/Shut-**<br>**Down Time**|**Start-Up Cost**|**Shut-Down**<br>**Cost**|
|---|---|---|---|---|
|Cold|HottoColdTime|ColdStartupTime|ColdStartupCost|Not Applicable|
|Intermediate|HottoIntermediateTime|IntermediateStartupTime|IntermediateStartupCost|Not Applicable|
|Hot|Not Applicable|HotStartupTime|HotStartupCost|Not Applicable|
|DRR I|Not Applicable|Shutdowntime|Not Applicable|Shutdowncost|

The time value submitted by the Market Participant for Cooling Time represents how long it takes the Resource to cool from a state of hot to intermediate (HottoIntermediateTime) and from a state of hot to cold (HottoColdTime).

The time value submitted by the Market Participant for Start-Up Time represents how long it takes to make the Resource available from each of the three states (including ramp time).

The time value submitted by the Market Participant for Shut-Down Time represents the time required for a DRR-I to reduce consumption equal to its Targeted Demand Reduction Level.

The calculation for determining the appropriate Start-Up Cost is:

- _If (Off Duration) >= (HotToColdTime) + (ColdStartupTime) then (ColdStartupCost) Elseif (Off Duration) >= (HotToIntermediateTime) + (IntermediateStartupTime) then (IntermediateStartupCost) Else (HotStartupCost)_

For a DA CP, the Off Duration is the number of hours in the Operating Day (OD) up to the CP Start Time minus the lesser of InitialOnHours (IOH) or zero. The Off Duration is then evaluated against the sum of the Cooling Time and Start-up Time to determine the eligible Start-Up Cost. For a RT CP, the Off Duration is the time difference between (1) the Resource’s most recent Control Mode transition to OFF prior to the earliest Control Mode transition to ON within the Start Time Window and (2) the CP Start Time of the CP.

###### **Start-Up Cost Determination Examples**

|HottoColdTime<br>HottoIntTime|ColdStartupTime<br>IntStartupTime<br>HotStartupTime|Control Mode<br>transition to<br>OFF|CP Start Time|Result|
|---|---|---|---|---|
|24 hours<br>12 hours|12 hours<br>8 hours<br>5 hours|01/03/00 01:00|01/03/00 17:00|Hot|
|24 hours<br>12 hours|12 hours<br>8 hours<br>5 hours|01/02/00 10:00|01/03/00 17:00|Intermediate|
|24 hours<br>12 hours|12 hours<br>8 hours<br>5 hours|01/02/00 02:00|01/03/00 17:00|Cold|
|24 hours<br>12 hours|5 hours<br>4 hours<br>4 hours|01/03/00 02:00|01/03/00 17:00|Hot|
|24 hours<br>12 hours|5 hours<br>4 hours<br>4 hours|01/03/00 01:00|01/03/00 17:00|Intermediate|

##### **D.7.2.1 Eligibility Rules**

This section will address the eligibility rules for Start-Up Cost. Eligibility rules unique to the DA or RT Energy and Operating Reserve Markets will be discussed in their own subsection. An ESR with a Commitment Status of Emergency Charge or Emergency Discharge in the first commitment hour will be eligible for Start-Up Cost recovery.

**Resource must be committed by MISO:** A Resource CP with an Initial Commit Status of MustRun is not eligible for Start-Up Cost recovery.

As part of their offer, a Resource can submit the following commitment statues:

1. **_Outage_** : designates the Resource is not available for consideration in Energy and Operating Reserve Markets commitment because the Resource is on a Generator Planned Outage or Generator Forced Outage.

2. **_Emergency_** : designates the Resource is available for commitment in Emergency situations only.

3. **_Economic_** : designates the Resource is available for commitment by MISO. The default status for a Generation Resource or DRR-II is the Economic status.

4. **_Must-Run (self-commit)_** : designates the Resource as committed per MP request and is available for dispatch by MISO.

5. **_Not Participating:_** designates that the Resource will not participate in the Day-Ahead and/or Real-Time Energy and Operating Reserve Market but is otherwise available.

As part of their offer, a DRR-I can submit the following commitment statues:

1. **_Not Participating_** : designates the DRR-I is not available for Energy commitment in the Energy and Operating Reserve Markets for that Hour but could be available for Contingency Reserve and/or offline Short-Term Reserve clearing depending on the Spinning Reserve, Supplemental Reserve, or offline Short-Term Reserve Dispatch Status.

2. **_Emergency_** : designates the DRR-I is available for commitment for Energy in Emergency situations only.

3. **_Economic_** : designates the DRR-I is available for commitment for Energy by MISO. The default status for a DRR-I is the Economic status.

##### **D.7.2.1.1 Day-Ahead Eligibility**

A Resource economically committed by MISO in DA will be represented on the Settlement Statement by a Day-Ahead Revenue Sufficiency Guarantee Eligibility flag (DA_RSG_ELIGIBILITY*) of true (1 or “Y”).

The rules for Start-up Cost recovery eligibility in the DA are outlined below for Resources. DRR-I Resources are always eligible for Shut-Down Cost recovery in the DA Energy and Operating Reserve Market if the DRR-I is committed.

###### **DA Start-Up Cost Eligibility Summary for a Resource**

|**Commitment Period**|**Condition(s)**|**Eligibility**|
|---|---|---|
|Day-Ahead Schedule|||
|starts after HE1 and ends|Not adjacent to a Must-Run Commitment Period.|Eligible|
|before HE24|||
|Day-Ahead Schedule|||
|starts after HE1 and ends|Adjacent to a Must-Run Commitment Period.|Ineligible|
|before HE24|||
|Day-Ahead Schedule|InitialOnHours is greater than zero.|Ineligible|
|starts on HE1|InitialOnHours is less than zero.|Eligible|

|**Commitment Period**|**Condition(s)**|**Eligibility**|
|---|---|---|
|Day-Ahead Schedule ends|First hour of next Operating Day is forecasted to be<br>Must-Run.|Ineligible|
|on HE24|First hour of next Operating Day is forecasted not<br>to be Must-Run.|Eligible|

##### **D.7.2.1.2 Real-Time Eligibility**

A RT economic CP is represented on the Settlement Statement by the Real-Time Revenue Sufficiency Guarantee Eligibility flag (RT_RSG_ELIGIBILITY*) of true (1 or “Y”).

The rules for Start-up Cost recovery eligibility in RT are outlined below for Resources. Adjacent Commitment Blocks inherit the Start-Up Cost eligibility and Start-Up Cost of the oldest Commitment Block in the contiguous CP.

###### **Real-Time Start-Up Cost Eligibility Summary for Resources**

|**Commitment Period**|**Condition(s)**|**Eligibility**|
|---|---|---|
|RT CP adjacent/overlapping<br>DA CP|No other conditions are required.|Ineligible|
|RT CP adjacent/overlapping|RTMR CP pre-existing the initial CP.|Ineligible|
|RTMR CP|Must-Run added after RT CP.|Eligible|
|Real-Time CP in current OD|RT CP Start Time prior to the current OD.|Ineligible|
||RT CP Start Time in current OD.|Eligible|

_Note: Not Applicable to DRR I_

**Resource shall start within the specified Start Time Window:** Resources that do not have a Control Mode transition to ON within their Start Time Window will not be reimbursed their StartUp Cost. Resources that fail to properly set the Control Mode shall be deemed ineligible for StartUp Cost recovery. MISO will not grant exemptions for improperly set Control Mode instances. Control Mode transitions do not apply to DRR I.

###### **Exhibit D.2.2.2-2: Start Time Window**

|CP Start Time|CP Stop Time|CP Start Time|**CP**|CP Stop Time|
|---|---|---|---|---|
|**Non-Contiguous Co**|**mmitment Block**|**Start Time Window**|||

**Resource must be available and Injecting Energy during the CP:** Resources must inject energy during the CP as determined by having at least one Dispatch Interval within the CP with a RES_LP_VOL** representing energy injection. Special provisions apply to MISO initiated cancellations and are defined in the “Cancellations” subsection below.

**Timing of Must-Run designation impacts eligibility** : The timing of designating a Resource as Must-Run is a factor in determining Start-Up Cost eligibility. For example, a Resource is committed for two hours (HE4 – HE5) with a Must-Run status in the hour after the CP (HE6). If HE6 was offered as Must-Run before the CP was created, the Resource is not eligible to recover Start-Up Cost. If HE6 was designated as Must-Run after the CP was created, the Resource is eligible for Start-Up Cost.

##### **D.7.2.2 Offer Determination**

In general, two sets of offer data are used: 1) As-Dispatched Offer and 2) As-Committed Offer. The Start-Up Cost calculation uses As-Committed Offer data.

##### **D.7.2.3 Allocation Rules**

Start-Up Cost is allocated in the first hour of the CP. The costs are allocated independent of the Resource On-Line or Off-Line times.

##### **D.7.2.4 Cancellations**

In the event that the Resource is cancelled, a special set of rules to determine the awarded StartUp Cost.

###### **Common Cancellation Scenarios**

|**Event Time**|**MISO Initiated Cancel**|
|---|---|
|Before Commitment Period Start|Eligible for prorated Start-up Cost Award.|
|After Commitment Period Start|Eligible for full Start-up Cost Award.|

If MISO cancels the Resource prior to the CP Start Time, then the Start-Up Cost is prorated by applying the following formula:

**Prorated Start-Up Cost**

<!-- Start of picture text -->
(Cancel Time – CP Start Time)<br>Awarded Start-Up Cost = Full Start-Up Cost  ×  { 1 +  [ (Start-up Time + Notification Time )  ] }<br>Notification<br>Period Start  Begin Start-up  Cancel Time  CP Start Time<br>Notification Period  Executed Start  Remaining Start  Commitment Period<br>Notification Time + Start-Up Time<br><!-- End of picture text -->

When a Resource is cancelled by MISO after the start of the CP, the Resource is eligible for Total Production Costs providing it meets all other eligibility criteria. FRAC-committed Resources, cancelled by MISO before the close of the Day-Ahead Market for the Operating Day in which the Resource is committed, are eligible for full Start-Up Costs.

In the event a Resource is cancelled by MISO then issued a CP that overlaps with the original CP, the original CP is treated as if it never existed and the new CP is evaluated for Start-Up Cost eligibility just like any other CP.

##### **D.7.3 Real-Time Hourly Revenue Calculations**

For the RT Energy and Operating Reserve Market, revenue is calculated for each eligible Dispatch Interval in the Hour. In the calculations below, ‘n’ represents the number of eligible Dispatch Intervals within the Hour:

Hourly Real-Time Market Energy Amount (RT_RSG_ENER_REV*):

RT_RSG_ENER_REV* = Σinterval  ( RT_RSG_ELIG_MWH x RT_LMP_EN_INT  x  1/12 )

Where:

**IF** RT_SPIN_MWi > 0 **AND** CRD_DPL_VOLi > 0 **THEN**

RT_RSG_ELIG_MWH = ( NXEi - CRD_DPL_VOLi ) x MIN_IN_INT

###### **ELSE**

RT_RSG_ELIG_MWH = NXEi  x MIN_IN_INT

MIN_IN_INT = Committed minutes in Dispatch Interval / 5

Hourly Real-Time Mitigated Market Energy Amount (RT_RSG_ENER_MIT_REV*): This component exists only for hours of commitment periods that were mitigated by the IMM.

RT_RSG_ENER_MIT_REV* = Σinterval  ( RT_IMM_RSG_MWHi x RT_LMP_EN_INT  x 1/12 )

Hourly Real-Time Regulation Amount (RT_RSG_REG_REV*):

<!-- Start of picture text -->
n<br>RT_RSG_REG_REV* =    ( RT_SET_REG_MW  × RT_REG_MCP × MIN_IN_INT x<br>i = 1<br>n<br>    1/12 ) +   ( ADD_REG_MIL_VOL × RT_REG_MIL_MCP )<br>i = 1<br><!-- End of picture text -->

Hourly Real-Time Spinning Reserve Amount (RT_RSG_SPIN_REV*):

RT_RSG_SPIN_REV* =

**IF** DA_SET_SPIN_VOL = 0 **THEN**

_n_  ( RT_SET_SPIN_MW × RT_SPIN_MCP x MIN_IN_INT x 1/12 ) _i_ = _1_

**ELSE** 0

Hourly Real-Time Supplemental Reserve Amount (RT_RSG_SUPP_REV*):

RT_RSG_SUPP_REV* =

**IF** DA_SET_SUPP_VOL = 0 **THEN**

_n_  ( RT_SET_SUPP_MW × RT_SUPP_MCP x MIN_IN_INT x 1/12 ) _i_ = _1_

**ELSE**

0

Hourly Real-Time Short-Term Reserve Amount (RT_RSG_STR_REV*):

RT_RSG_STR_REV* =

**IF** DA_STR_VOL = 0 **THEN**

_n_  ( RT_STR_MW × RT_STR_MCP x MIN_IN_INT x 1/12 ) _i_ = _1_

###### **ELSE**

0

Real-Time Contingency Reserve Adjustment Amount (RT_RSG_CRADJ_REV*):

Revenue adjustment for a Resource that has only cleared Contingency Reserves in the Day-Ahead Market and has been subsequently economically committed by MISO in the Real-Time Market.  In the event a Resource meets the above conditions and Real-Time RSG eligibility requirements, any applicable Minimum Down Time requirement is taken into consideration when calculating the buyback of the Day-Ahead cleared volume of Contingency Reserves in the Real-Time Market.  All eligible Dispatch Intervals will be summed, and the total adjustment amount will be accounted for in the first hour of the eligible commitment period.

RT_RSG_CRADJ_REV* =

**IF** DA_SET_CR_VOL > RT_SET_CR_MW **THEN**

- _n_

- [  ( ( RT_SET_SUPP_MW – DA_SET_SUPP_VOL ) × _i_ = _1_

- ( RT_SUPP_MCP – DA_OFF_SUPP_AVOF ) × MIN_IN_INT × 1/12 ) +

_n_  ( ( RT_SET_SPIN_MW – DA_SET_SPIN_VOL ) × _i_ = _1_

- ( RT_SPIN_MCP – DA_SPIN_AVOF ) × MIN_IN_INT × 1/12 ) ]

**ELSEIF** DA_SET_CR_VOL > 0 **AND**

DA_SET_CR_VOL <= RT_SET_CR_MW **THEN**

_n_ [  ( ( RT_SET_SUPP_MW – DA_SET_SUPP_VOL ) × _i_ = _1_

( RT_SUPP_MCP ) × MIN_IN_INT × 1/12 )

+

_n_  ( ( RT_SET_SPIN_MW – DA_SET_SPIN_VOL ) × _i_ = _1_

( RT_SPIN_MCP ) × MIN_IN_INT × 1/12 ) ]

###### **ELSE**

0

Where:

DA_SET_CR_VOL = Day-Ahead Spinning or Supplemental Reserve Operational Volume

RT_SET_CR_MW = Real-Time Spinning or Supplemental Reserve Operational Volume

DA_OFF_SUPP_AVOF = Day-Ahead Offline Supplemental Offer

Real-Time Short-Term Reserve Adjustment Amount (RT_RSG_STRADJ_REV*):

Revenue adjustment for a Resource that has only cleared Short-Term Reserve in the Day-Ahead Market and has been subsequently economically committed by MISO in the Real-Time Market.  In the event a Resource meets the above conditions and Real-Time RSG eligibility requirements, any applicable Minimum Down Time requirement is taken into consideration when calculating the buyback of the Day-Ahead cleared volume of Short-Term Reserve in the Real-Time Market.  All eligible Dispatch Intervals will be summed, and the total adjustment amount will be accounted for in the first hour of the eligible commitment period.

RT_RSG_STRADJ_REV* =

**IF** DA_STR_VOL > RT_STR_MW **THEN**

_n_ 

_i_ = _1_ ( ( RT_STR_MW – DA_STR_VOL ) ×

( RT_STR_MCP – DA_OFF_STR_AVOF ) × MIN_IN_INT × 1/12 ) ]

**ELSEIF** DA_STR_VOL > 0 **AND**

DA_STR_VOL <= RT_STR_MW **THEN**

_n_ 

_i_ = _1_ ( ( RT_STR_MW – DA_STR_VOL ) × ( RT_STR_MCP ) × MIN_IN_INT × 1/12 ) ]

**ELSE**

0

Hourly Real-Time Ramp Capability Amount (RT_RSG_RC_REV*):

_n_ RT_RSG_DRC_REV =  ( RT_DRC_MW × RT_DRC_MCP × MIN_IN_INT x 1/12 ) _i_ = _1 n_ RT_RSG_URC_REV =  ( RT_URC_MW × RT_URC_MCP × MIN_IN_INT x 1/12 ) _i_ = _1_

#### **D.7.4 Hourly Production Costs**

Hourly Production Costs include No-Load Cost, Incremental Energy Costs, and Operating Reserve Cost. Incremental Energy Costs are based on the Resource Offer Curve and are calculated as the Area Under the Offer Curve (AUC). For Day-Ahead, the AUC is determined for each Hour as the integral of the Offer Curve from zero to the Day-Ahead Schedule (DA_SCHD*). For Real-Time, the AUC is determined for each Dispatch Interval as the integral of the Offer Curve from zero to the Dispatch Interval Non-Excessive Energy (NXEi) and then multiplied by the eligible minutes within a Dispatch Interval. Operating Reserve Cost is equal to the amount of Regulating Reserve, Regulating Reserve substituted for Spinning Reserve, Regulating Mileage, Spinning Reserve and/or Supplemental Reserve multiplied by that Resource’s Regulating Reserve Total Offer, Regulating Reserve Capacity Offer, Regulating Mileage Offer, Spinning Reserve Offer, and/or Supplemental Reserve Offer, respectively.  Note there are no offer costs associated with Up Ramp Capability, Down Ramp Capability and online Short-Term Reserve.  Offline Short-Term Reserve has an offer cost.  A resource with a Real-Time commit status (Economic in this case) can only clear online Short-Term Reserve, thus there are no offer costs for Short-Term Reserve in this calculation.  The Dispatch Interval No-Load Cost, Incremental Energy Cost, Operating Reserve Cost within the CP are integrated to determine the Hourly Production Costs.

Hourly Real-Time Incremental Energy Cost (*RT_RSG_IE):

**IF** RT_SPIN_MWi > 0 **AND** CRD_DPL_VOLi > 0 **THEN**

_n_ RT_RSG_IE =  ( (NXE- CRD_DPL_VOLi) x RT_Offer_Curve  x  MIN_IN_INT x 1/12 ) _i_ = _1 n_ **ELSE** RT_RSG_IE =  ( NXE x RT_Offer_Curve  x  MIN_IN_INT x 1/12 ) _i_ = _1_

Hourly Real-Time Regulation Availability Cost (*RT_REG_AC):

_n_ RT_REG_AC =  ( ( RT_SET_REG_MW × RT_TOTALREG_AVOF × MIN_IN_INT x 1/12 ) + _i_ = _1_ ( ( RT_REG_MW - RT_SET_REG_MW ) × RT_REG_OF × MIN_IN_INT x 1/12 ) + ( ADD_REG_MIL_MW × RT_MIL_OF × MIN_IN_INT ) )

Hourly Real-Time Spinning Reserve Availability Cost (*RT_SPIN_AC):

**IF** DA_SPIN_VOL >= RT_SPIN_MW **THEN**

RT_SPIN_AC = 0

###### **ELSE**

_n_ RT_SPIN_AC =  ( ( RT_SPIN _MW – DA_SPIN_VOL ) × RT_SPIN _AVOF × MIN_IN_INT _i_ = _1_ x 1/12 )

Hourly Real-Time Supplemental Reserve Availability Cost (*RT_SUPP_AC):

**IF** DA_SUPP_VOL >= RT_SUPP_MW **THEN**

RT_SUPP_AC = 0

###### **ELSE**

_n_ RT_SUPP_AC =  ( ( RT_SUPP_MW – DA_SUPP_VOL ) × RT_SUPP_AVOF × MIN_IN_INT _i_ = _1_ x 1/12 )

##### **D.7.4.1** Eligibility Rules

**Resource must be economically committed:** A Resource CP with an Initial Commit Status of Must-Run is not eligible for Hourly Production Costs. An ESR with a Commitment Status of Emergency will be eligible for Hourly Production Costs.

**Must-Run hours do not receive Hourly Production Costs:** Resources will not be eligible to recover Hourly Production Costs during Must-Run hours. Must-Run offers submitted after the initial commitment do not qualify for Hourly Production Costs. An ESR with a Commitment Status of Emergency will be eligible for Hourly Production Costs.

**RT Eligibility is based on DA Eligibility:** Hours in a RT CP that overlap with a DA CP are not eligible for Hourly Production Costs.

**Hourly Production Costs are calculated based on NXEi:** Hourly Production Costs are integrated within the CP when the Resource has a NXEi representing injection.

##### **D.7.4.1.1 Real-Time RSG Full Payment Criteria**

In order to be eligible for full payment of RT_RSG_MWP*, Resources, other than ESRs, must satisfy the following eligibility criteria:

- The Resource does not have the Failure to Follow Dispatch Flag (FFDF*) equal to true (1 or ‘Y’)

- The Resource’s RT Economic Minimum Dispatch must be less than or equal to the maximum of the following: (1) the As-Committed Hourly Economic Minimum Limit; (2) the As-Committed Self-Schedule MW (ENERGY_SS_MW) for instances where the Energy Dispatch Status is self-schedule; (3) the As-Committed Hourly Regulation Minimum for instances where the Resource is scheduled to potentially provide Regulating Reserve.

- For DRR-I Resources, the real-time Dispatch Target for Energy must be less than or equal to the As-Committed Targeted Demand Reduction Level.

- For Resources where all limits used within a specified Dispatch Interval have a dispatch range greater than 1 MW, the following criteria must be satisfied:

      - _Note: Not performed for DRR-I Resources._

   - The Resource is Dispatchable (DISP)

      - Eligibility failure occurs if the Resource fails this criterion in 4 or more consecutive Dispatch Intervals in an Hour.

   - The Real-Time Ramp Capability Dispatch Status must be Economic (EC).

   - The RT Ramp Rate (RT_RR) must be greater than 0.5 MW/minute.

   - The RT_RR must be greater than 0.5% of the RT_ECON_MAX and nondecreasing except in the instance that:

      - _Note: Not performed for Dispatchable Intermittent Resources._

      - ▪ The ACH_MW is greater than or equal to 90% of the RT_ECON_MAX, in which case the RT_RR must be greater than 0.5 MW/minute.

      - The ACH_MW is less than or equal to RT_ECON_MIN plus 10% of RT_ECON_MAX, in which case the RT_RR must be greater than 0.5 MW/minute.

- Eligibility failure occurs if the Resource fails any Ramp Rate criterion described above in 4 or more consecutive Dispatch Intervals in an Hour.

The above requirements are verified for each Dispatch Interval within the RT Economic CP sequentially. In the event that a Resource fails the above eligibility criteria in 4 or more consecutive Dispatch Intervals in an Hour, it will be subject to a RT_RSG_MWP* reduction in the Hour the failure occurs and all subsequent Hours of the RT Economic CP.

##### **D.7.4.1.2 RT_RSG_MWP Reduction**

In the event a Resource fails the above Real-Time RSG Full Payment Criteria, the potential RT_RSG_MWP* will be reduced during the affected Hours of the RT Economic CP. The reduction includes two phases: 1) a reduced Real-Time RSG Eligible MWh (RT_RSG_ELIG_MWH**) value and 2) the consideration of additional energy margin (RT_RSG_ADD_EN_MARGIN*) resulting from the RT_RSG_MWP* Reduction.

- The RT_RSG_ELIG_MWHi** will be equal to the lesser of the following: 1) NXEi minus Spinning Reserve Deployment volume 2) the As-Committed Hourly Economic Minimum Limit; 3) the As-Committed Self-Schedule MW (ENERGY_SS_MW) for instances where the Energy Dispatch Status is self-schedule; or (4) the As-Committed Hourly Regulation Minimum Limit for instances where the Resource is scheduled to potentially provide Regulating Reserve.

- The RT_RSG_ADD_EN_MARGIN* is calculated as the greater of the following: (1) the difference between (a) energy revenue associated with Actual Energy Injections between the RT_RSG_ELIG_MWHi** and NXEi; and (b) the Production Costs for the Energy associated with Actual Energy Injections between the RT_RSG_ELIG_MWH** and NXEi; and (2) zero.

**IF** NXEi > RT_RSG_ELIG_MWH **THEN**

<!-- Start of picture text -->
n<br>  ( MAX ( ( ( NXEi – RT_RSG_ELIG_MWHi ) * RT_LMP_EN_INT ) –<br>i = 1<br>NXE<br>(  RT _ Offer _ Curve ) , 0 ) ) x MIN_IN_INT x 1/12<br><br>RT _ RSG _ ELIG _ MWH<br><!-- End of picture text -->

**ELSE** 0

**END IF**

##### **D.7.4.2 Offer Determination**

##### **D.7.4.2.1 Real-Time**

In general, two sets of offer data are used: 1) As-Dispatched Offer and 2) As-Committed Offer.

Both As-Committed Offer and As-Dispatched Offer data are considered in determining RT Hourly Production Costs. The As-Dispatched Offer data may reflect changes that the Market Participant made to their offers between the time the Resource was committed and when the resource was dispatched. For each CP, the minimum of a Resource’s As-Committed Offer or As-Dispatched Offer Hourly Production Costs are used in the RT_RSG_MWP* calculation.

##### **D.7.4.2.2 Day-Ahead**

During a given Operating Day (OD), the DA_RSG_MWP* calculation will evaluate the DA Offer data from the prior OD and the DA Offer data for the current OD when all of the following conditions are true:

- The Resource has a non-zero DA_SCHD during the last Hour of the prior OD;

- The Resource has a non-zero DA_SCHD during the first Hour of the DA Economic CP in the current OD; and

- The Resource has a positive IOH value that is less than the Resource’s Minimum Run Time for the current OD.

In the event a Resource meets the above conditions, the minimum of the Resource’s DA Offer data for the prior OD and DA Offer data for the current OD will be used in Hourly Production Costs evaluation during the affected Hours of the current OD. The affected Hours are those Hours in the DA Economic CP that are impacted by the Minimum Run Time. For DRR I, the Minimum Interruption Duration will be used in lieu of Minimum Run Time. Electric Storage Resources are excluded from this DA Offer evaluation.

##### **D.7.4.3 Prorated CP Rules**

Hourly Production Costs are prorated if the CP does not start or end at the top of the Hour, if the Resource does not have RES_LP_VOL** representing injection at the CP Start Time, or does not have RES_LP_VOL** representing injection up to the CP Stop Time. Hourly Production Costs are based on when the Resource has RES_LP_VOL** representing injection. Market Participants can avoid prorated Hourly Production Costs by being On-Line prior to the CP Start Time and by going Off-Line after the CP Stop Time. Any Resource that comes On-Line, scheduled or unscheduled, will receive a Basepoint (BP), and if applicable, Ancillary Service Cleared Megawatts Volumes (RT_AS_MW**).

##### **D.7.4.4 Cancellations**

In the event that the Resource is cancelled, a special set of rules apply to determine the Hourly Production Costs, as follows:

###### **Cancellation Scenarios**

|**Event Time**|**MISO Initiated Cancel**|
|---|---|
|Before CP Start Time|Not Eligible for Hourly Production Costs|
|After CP Start Time|Eligible for Hourly Production Costs|

##### **D.7.5 ELMP Make Whole Payments**

The ELMP Make Whole Payment is a make whole payment for Day-Ahead Must-Run Resources (MR_ELMP_MWP*), Day-Ahead Virtual Transactions (VIRT_ELMP_MWP*), Day-Ahead Price Sensitive Demand Bids (DA_DB_ELMP_MWP*) including Day-Ahead External Asynchronous Resources Export Schedules, Day-Ahead Dispatchable Interchange Schedule (DISP_ELMP_MWP*), Day-Ahead “UP-to-TUC” Interchange Schedules (TUC_ELMP_MWP*), and Real-Time External Asynchronous Resources Export Schedules Price Sensitive Demand Bids (RT_DB_ELMP_MWP*).

The calculations of MR_ELMP_MWP*, VIRT_ELMP_MWP*, DA_DB_ELMP_MWP*, and RT_DB_ELMP_MWP* are explained in this Section, and the calculations of DISP_ELMP_MWP* and TUC_ELMP_MWP* are explained in the Market Settlements Calculation Guide (MSOP_029). The inclusion of these new make whole payments in the Day-Ahead RSG Make Whole Payment Amount (DA_RSG_MWP) Charge Type and Real-Time RSG Make Whole Payment Amount (RT_RSG_MWP) Charge Type are presented in the Market Settlements Calculation Guide.

##### **D.7.5.1 Day-Ahead Must-Run ELMP Make Whole Payment (MR_ELMP_MWP*)**

Resources that have a commit status of Must-Run (MR) in the Day-Ahead Market are eligible for ELMP MWP for a given Market Hour if its Day-Ahead cleared schedule is above its achievable minimum MW level for energy, or if any of its Day-Ahead Cleared Operating Reserves is above the corresponding DA Self-Schedule. Note that Up Ramp Capability, Down Ramp Capability and Short-Term Reserve cannot be self-scheduled. There are no offer costs associated with Up Ramp Capability, Down Ramp Capability and online Short-Term Reserve.  Offline Short-Term Reserve has an offer cost.  A resource with a Day-Ahead commit status (MR in this case) can only clear online Short-Term Reserve, thus there are no offer costs for Short-Term Reserve in this calculation.

MR_ELMP_MWP* is equal to the net positive difference between the MR Resource’s production cost and the operating revenue.

###### **1. Calculation Overview**

For each Market Hour, the calculation is as follows:

###### **a. Hourly Achievable Energy for Previous Market Hour (ACH_MW_PH)**

Calculate the Hourly Achievable Energy value for the previous Market Hour (ACH_MW_PH) within the Must-Run Commitment:

**IF** MARKET_HOUR <> FIRST_COMMITED_HR **THEN**

= DA_SCHD – (60 × DA_RR)

###### **ELSE**

= 0

###### **END IF**

Where DA_SCHD is the DA_SCHD* for previous Market Hour, and

FIRST_COMMITED_HR is the first Market Hour for a given MR Commitment Period.

_Note: Not performed for Electric Storage Resources._

###### **b. Hourly Day-Ahead Minimum Limit MW (DA_MIN_LIMIT)**

The Hourly Day-Ahead Minimum Limit Volume (DA_MIN_LIMIT) is equal to either the Day-Ahead Economic Minimum, or the Day-Ahead Regulation Minimum. This value is determined by the DayAhead Control Status, as described in the below logic:

**IF** DA_CONTROL_STATUS = 2 **THEN** = DA_REG_MIN

###### **ELSE**

= DA_ECON_MIN

###### **END IF**

Where DA_CONTROL_STATUS* is the Hourly Day-Ahead Unit Control Status: “0” represents Off-Line, “1” represents online not regulating, “2” represents online for Regulation; and, “3” represents online but off control.

###### **c. Hourly Achievable Minimum MW (ACH_MIN_MW)**

Calculate the Hourly Achievable Minimum MW (ACH_MIN_MW), which is the minimum achievable MW level at which a Must-Run Resource may be cleared for Energy in Day-Ahead Market:

**IF** <mark>DA_ENERGY_DISP_STATUS</mark> = “SS” **THEN**

= MAX ( DA_MIN_LIMIT, ENERGY_SS_MW, ACH_MW_PH )

###### **ELSE**

= MAX ( DA_MIN_LIMIT, ACH_MW_PH )

###### **END IF**

- Where DA_ENERGY_DISP_STATUS represents the Market Participant-submitted Dispatch Status as either Unavailable (UN), Economic (EC), Emergency (ME), SelfSchedule (SS), or Must Run (MR).

**IF** RESOURCE TYPE = ESR AND DA_ENERGY_DISP_STATUS = “SS”

**THEN IF** COMMITMENT STATUS = DISCHARGE OR CONTINOUS **THEN**

ACH_MIN_MW = MAX (DA_MIN_LIMIT, ENERGY_SS_MW)

**ELSE IF** COMMITMENT STATUS = CHARGE **THEN**

ACH_MIN_MW = MIN (DA_MIN_LIMIT, ENERGY_SS_MW)

###### **ELSE**

ACH_MIN_MW = DA_MIN_LIMIT

###### **END IF**

###### **d. Hourly Day-Ahead Must-Run ELMP MWP Eligibility Flag (MR_MWP_ELIG_FL*)**

The Hourly Day-Ahead Must-Run ELMP MWP Eligibility Flag (MR_MWP_ELIG_FL*) represents the Day-Ahead ELMP MWP eligibility for a given Market Hour for a Must-Run Resource. A value of “Y” represents that the Resource is eligible for DA ELMP MWP and a value of “N” represents that the Resource is ineligible for DA ELMP MWP.

**IF** COMMIT_STATUS = “MR” **AND**

[ DA_SCHD > ACH_MIN_MW O **R** DA_AS_VOL > DA_AS_SS_VOL ] **THEN** = “Y”

###### **ELSE**

= “N” **END IF**

###### **e. Hourly Day-Ahead Must-Run Incremental Energy Cost (MR_IE_COST)**

Calculate the Hourly Day-Ahead Must-Run Incremental Energy Cost (MR_IE_COST):

**IF** DA_SCHD > ACH_MIN_MW **THEN**

_DA_  SCHD_ = _DA_  Offer_  Curve_  _ACH_  MIN_  MW_

###### **ELSE**

= 0

###### **END IF**

Where DA_Offer_Curve is the Day-Ahead As-Committed Incremental Energy Offer.

###### **f. Hourly Day-Ahead Regulating Reserve Cost (MR_REG_COST)**

Calculate the Hourly Day-Ahead Regulating Reserve Cost (MR_REG_COST) for a Must-Run Resource:

= MAX ( 0, DA_SET_REG_VOL – DA_REG_SS_VOL ) × DA_TOTALREG_AVOF + MAX ( 0, DA_REG_VOL – DA_SET_REG_VOL – DA_REG_SS_VOL ) x DA_REG_AVOF

###### **g. Hourly Day-Ahead Spinning Reserve Service Cost (MR_SPIN_COST)**

Calculate the Hourly Day-Ahead Spinning Reserve Service Cost (MR_SPIN_COST) for a MustRun Resource:

- = MAX ( 0, DA_SPIN_VOL – DA_SPIN_SS_VOL ) × DA_SPIN_AVOF

###### **h. Hourly Day-Ahead Supplemental Reserve Service Cost (MR_SUPP_COST)**

Calculate the Hourly Day-Ahead Supplemental Reserve Service Cost (MR_SUPP_COST) for a Must-Run Resource:

**IF** DA_CONTROL_STATUS = 0 **THEN**

- = MAX ( 0, DA_SUPP_VOL – DA_SUPP_OFF_SS_VOL) × DA_SUPP_OFF_AVOF

**ELSE** = MAX ( 0, DA_SUPP_VOL – DA_SUPP_ON_SS_VOL) × DA_SUPP_ON_AVOF

**END IF**

###### **i. Hourly Day-Ahead Must-Run Incremental Energy Revenue (MR_IE_REV)**

Calculate the Hourly Day-Ahead Must-Run Incremental Energy Revenue (MR_IE_REV): = MAX (0, DA_SCHD – ACH_MIN_MW) × DA_LMP_EN

###### **j. Hourly Day-Ahead Regulating Reserve Amount (MR_REG_REV)**

Calculate the Hourly Day-Ahead Regulating Reserve Amount (MR_REG_REV) for a Must-Run Resource:

= MAX ( 0, DA_SET_REG_VOL ) × DA_REG_MCP.

###### **k. Hourly Day-Ahead Spinning Reserve Amount (MR_SPIN_REV)**

Calculate the Hourly Day-Ahead Spinning Reserve Amount (MR_SPIN_REV) for a Must-Run Resource:

= MAX ( 0, DA_SET_SPIN_VOL ) × DA_SPIN_MCP

###### **l. Hourly Day-Ahead Supplemental Reserve Amount (MR_SUPP_REV)**

Calculate the Hourly Day-Ahead Supplemental Reserve Amount (MR_SUPP_REV) for a MustRun Resource:

= MAX ( 0, DA_SET_SUPP_VOL ) × DA_SUPP_MCP

###### **m. Hourly Day-Ahead Ramp Capability Amount (MR_RC_REV)**

Calculate the total Hourly Day-Ahead Ramp Capability Amount (MR_RC_REV) for a Must-Run Resource:

- = ( DA_DRC_VOL * DA_DRC_MCP ) + ( DA_URC_VOL * DA_URC_MCP )

###### **n. Hourly Day-Ahead Short-Term Reserve Amount (MR_STR_REV)**

Calculate the Hourly Day-Ahead Short-Term Reserve Amount (MR_STR_REV) for a Must-Run Resource:

- = DA_STR_VOL × DA_STR_MCP

###### **2. Calculations for MR_ELMP_MWP***

The Hourly Day-Ahead Must-Run Resource ELMP MWP is calculated as follows: **IF** MR_MWP_ELIG_FL = “Y“ **THEN**

= MAX {0, [( MR_IE_COST + MR_REG_COST + MR_SPIN_COST + MR_SUPP_COST) - ( MR_IE_REV + MR_REG_REV + MR_SPIN_REV + MR_SUPP_REV + MR_RC_REV + MR_STR_REV )]}

**ELSE**

= 0

###### **END IF**

##### **D.7.5.2 Virtual Transaction ELMP Make Whole Payment (VIRT_ELMP_MWP*)**

The Virtual Transaction ELMP MWP for an Asset Owner (AO) at a given Commercial Pricing (CP) node is the sum of Virtual Offer MWP and Virtual Bid MWP. The Virtual Offer MWP is equal to the net positive difference between the Virtual Schedule Offer Production Costs and Virtual Schedule Offer Revenue. .The Virtual Bid MWP is equal to the net positive difference between the Virtual Schedule Bid Charge and the Virtual Schedule Bid Willingness-To-Pay.

###### **1. Calculation Overview**

For each Market Hour, the calculation is as follows:

###### **a. Hourly Virtual Schedule Offer Production Cost (VIRT_OFFER_COST)**

The Hourly Virtual Schedule Offer Production Cost (VIRT_OFFER_COST) is the cost for an AO offering virtual supply at a CP node for a given Market Hour. . Calculate the VIRT_OFFER_COST:

− _DA_  VSCHDSeller_ = _VIRT_  Offer_  Curve_  0

Where DA_VSCHDSeller is the Hourly cleared Virtual Schedule supply MWh (negative value) for an AO at a given CP node, and VIRT_Offer_Curve is the the offer curve supplied by the AO for its virtual supply at the CP node.

###### **b. Hourly Virtual Schedule Offer Revenue (VIRT_OFFER_REV)**

The Hourly Virtual Schedule Offer Revenue (VIRT_OFFER_REV) for an AO at a given CP node is calculated as the revenue the AO receives for its cleared virtual supply at a given CP node. = [(-1) × DA_VSCHDSeller] × DA_LMP_EN

###### **c. Hourly Virtual Offer ELMP MWP (VIRT_OFFER_ELMP_MWP)**

Calculate the Hourly Virtual Offer ELMP MWP for an AO at a given CP node:

- = MAX [ 0, (VIRT_OFFER_COST - VIRT_OFFER_REV)]

###### **d. Hourly Virtual Schedule Bid Willingness-To-Pay Amount (VIRT_BID_WTP)**

The Hourly Virtual Schedule Bid Willingness-To-Pay Amount (VIRT_DIB_WTP) is the amount an AO is willing to pay for a virtual demand bid at a given CP node and Market Hour. Calculate the VIRT_BID_WTP:

<!-- Start of picture text -->
DA _ VSCHDBuyer<br>=  VIRT _ BID _ Curve<br><br>0<br><!-- End of picture text -->

Where DA_VSCHDBuyer is the Hourly cleared Virtual Schedule demand MWh (positive value) for an AO at a given CP node, and VIRT_BID_Curve is the the bid curve supplied by the AO for its virtual demand bid at the CP node.

###### **e. Hourly Virtual Schedule Bid Charge Amount (VIRT_BID_CHARGE)**

The Hourly Virtual Schedule Bid Charge Amount (VIRT_BID_CHARGE) for an AO at a given CP node is the dollar amount charged to the AO for a cleared virtual demand bid MW at a given CP node for a given Market Hour.

= DA_VSCHDBuyer × DA_LMP_EN

###### **f. Virtual Bid MWP (VIRT_BID_ELMP_MWP*)**

Calculate the Hourly Virtual Bid ELMP MWP for an AO at a given CP node:

= MAX [ 0, (VIRT_BID_CHARGE - VIRT_BID_WTP)]

###### **2. Calculations for VIRT_ELMP_MWP***

Calculate the Hourly Virtual Transaction ELMP MWP Amount for an AO at a given CP node: = VIRT_OFFER_ELMP_MWP + VIRT_BID_ELMP_MWP

##### **D.7.5.3 Price Sensitive Demand Bid ELMP Make Whole Payment (DB_ELMP_MWP)**

The Day-Ahead Price Sensitive Demand Bid ELMP MWP (DA_DB_ELMP_MWP*) is a payment to an AO for its price sensitive demand bid when the Day-Ahead Charge Amount is greater than its Willingness-To-Pay.

The Real-Time Price Sensitive Demand Bid ELMP MWP (RT_DB_ELMP_MWP*) is a payment to an AO for its price sensitive demand bid when the Real-Time Charge Amount is greater than its Willingness-To-Pay.

_Note: Hours in which an Electric Storage Resource is charging, they are ineligible for this Make Whole Payment._

###### **1. Calculation Overview**

For each Market Hour, the calculation is as follows:

###### **a. Hourly Price Sensitive Demand Bid Willingness-To-Pay Amount (DB_WTP)**

The Hourly Price Sensitive Demand Bid Willingness-To-Pay Amount (DB_WTP) is the amount an AO is willing to pay for cleared Day-Ahead price sensitive demand bid MW including External Asynchronous Resources Export Schedule MW at a CP node for a given Market Hour. A more detailed explanation of this calculation is in the Section titled “ELMP MWP Production Cost or Willingness-to-Pay Calculation Examples” in this document.

In the Day-Ahead Market, the DA_DB_WTP is calculated as follows:

<!-- Start of picture text -->
DA _ SCHD _ DB<br>=  DB _ Curve<br><br>0<br><!-- End of picture text -->

Where DA_SCHD_DB is cleared Hourly Day-Ahead price sensitive demand bid MWh (positive value) including External Asynchronous Resources Export Schedule MWh, and DB_Curve is the Day-Ahead price sensitive demand bid curve supplied by the Market Participant.

In the Real-Time Market, for an External Asynchronous Resources Export Schedule, the RT_DB_WTP is calculated as follows:

<!-- Start of picture text -->
RT _ SCHD _ DB<br>=  MAX (  DB _ Curve 0,)<br>DA _ SCHD _ DB<br><!-- End of picture text -->

Where RT_SCHD_DB is the hourly Real-Time Export Schedule MWh, and DB_Curve is the Real-Time Price Sensitive Demand bid curve supplied by the Market Participant.

###### **b. Hourly Price Sensitive Demand Bid Charge Amount (DB_CHARGE)**

The Hourly Price Sensitive Demand Bid Charge Amount (DB_CHARGE) is calculated for the DayAhead and Real-Time Markets, respectively, using the following logic.

In the Day-Ahead Market, the DA_DB_CHARGE is calculated as follows:

= DA_SCHD_DB × DA_LMP_EN

In the Real-Time Market, the RT_DB_CHARGE is calculated as follows: = MAX (RT_SCHD_DB - DA_SCHD_DB, 0) x RT_LMP_EN

###### **2. Calculations for DB_ELMP_MWP***

Calculate the Day-Ahead Hourly Price Sensitive Demand Bid ELMP MWP (DA_DB_ELMP_MWP*): = MAX [ 0, (DA_DB_CHARGE – DA_DB_WTP)]

Calculate the Real-Time Hourly Price Sensitive Demand Bid ELMP MWP (RT_DB_ELMP_MWP*):

= MAX [ 0, (RT_DB_CHARGE – RT_DB_WTP)]

**D.7.5.4 ELMP MWP Production Cost or Willingness-to-Pay Calculation Examples**

The calculation of the ELMP_MWP for Virtual Supply, Virtual Demand, and Price-Sensitive Demand use a similar calculation that takes the integral from zero up to some MW quantity under a bid or offer curve:

<!-- Start of picture text -->
MW<br>Bid _ Curve<br><br>0<br><!-- End of picture text -->

The structure of a bid curve or a supply curve for virtual transactions differs from that of a traditional Resource supply curve, requiring a different approach to the calculation of the AreaUnder the Offer Curve (AUC). This Section will define the formulations for calculating the AUC for these types of transactions, and also provides some numerical examples.

###### **1. Calculation Overview**

All supply offers must be monotonically non-decreasing (the price for a given incremental MW quantity cannot decrease) and all demand bids at Loading Zone Commercial Pricing Node must be monotonically non-increasing (the price for a given incremental MW quantity cannot increase).

For a supply offer or demand bid at Loading Zone Commercial Pricing Node containing ‘n’ segments (SEGMENT) with an associated MW (BIDMW) and price (BIDPRICE) for each segment, the Hourly production cost or Willingness-to-Pay (COST) for a given Day-Ahead cleared Schedule MW (DA_SCHD) is calculated as follows:

COST = 0 CURMW = 0 USEDMW = 0 FOR SEGMENT = 1 TO n

CURMW = CURMW + BIDMW IF CURMW <= DA_SCHD TEHN

COST = COST + BIDMW × BIDPRICE USEDMW = USEDMW + BIDMW

ELSE COST = COST + (DA_SCHD – USEDMW) × BIDPRICE END LOOP

END IF LOOP

###### **2. Calculation Example for Virtual Demand or Price Sensitive Demand Bid at Loading Zone Commercial Price Node**

Consider the following Virtual Demand Bid for a market Hour:

###### **Virtual Demand Bid Curve**

<!-- Start of picture text -->
$/MWh 5MW,<br>$30/MW<br>h<br>40MW,<br>$25/MWh<br>20MW,<br>$20/MWh<br>SEGMENT 1 SEGMENT 2 SEGMENT 3 MW<br><!-- End of picture text -->

First, consider the Day-Ahead cleared Virtual Bid volume (DA_SCHD) of 3 MW for a Market Hour, which indicates only first Segment is considered because the DA_SCHD (3 MW) is less than the first segment BIDMW (5 MW). The logic used to calculate the Hourly Virtual Demand Bid Willingness-to-Pay Amount is outlined below.

DA_SCHD = 3 MW COST = 0; CURMW = 0; USEDMW = 0; FOR SEGMENT = I TO 3

_<u>(For SEGMENT 1)</u>_ CURMW = 0 + 5 = 5 IF 5 <= 3 THEN _<u>FALSE</u>_ ELSE

COST = 0 + (3 – 0) MWh × $30/MWh = $90

END LOOP _<u>(SEGMENT 2 and 3 are excluded)</u>_

END IF

LOOP

Therefore, the total Hourly Willing-to-Pay Amount is $90 for the cleared Virtual Demand Bid of 3 MW.

Consider the Virtual Demand Bid DA_SCHD of 60 MW for a Market Hour, which indicates all 3 segments are considered; however, Segment 3 is partially considered because DA_SCHD (60 MW) is less than the sum of the first three bid MWs (5 + 40 + 20), but larger than the sum of the first two bid MWs (5 + 40). The logic used to calculate the Virtual Demand Willingness-to-Pay Amount is outlined below.

DA_SCHD = 60 MW COST = 0; CURMW = 0; USEDMW = 0; FOR SEGMENT = I TO 3 _<u>(For SEGMENT 1)</u>_ CURMW = 0 + 5 = 5 IF 5 <= 60 THEN COST = 0 + 5MWh × $30/MWh = $150 USEDMW = 0 + 5 = 5 END IF _<u>(For SEGMENT 2)</u>_ CURMW = 5 + 40 = 45 IF 45 <= 60 THEN COST = $150 + 40 MWh × $25/MWh = $1150 USEDMW = 5 + 40 = 45 END IF _<u>(For SEGMENT 3)</u>_ CURMW = 45 + 20 = 65 IF 65 <= 60 THEN _<u>FALSE</u>_ ELSE COST = $1150 + (60 – 45) MWh × $20/MWh = $1450 END LOOP

END IF

LOOP

Therefore, the total Hourly Willingness-to-Pay Amount is $1450 for the cleared Virtual Demand Bid of 60 MW.

Finally, using a Virtual Demand Bid DA_SCHD of 65 MW for a Market Hour, all 3 Segments are considered because DA_SCHD (65 MW) is exact the sum of the three bid MWs (5 + 40 + 20). The logic used to calculate the Willingness-to-Pay Amount is outlined below.

DA_SCHD = 65 MW COST = 0; CURMW = 0; USEDMW = 0; FOR SEGMENT = I TO 3 _<u>(For SEGMENT 1)</u>_ CURMW = 0 + 5 = 5 IF 5 <= 65 THEN COST = 0 + 5MWh × $30/MWh = $150 USEDMW = 0 + 5 = 5 END IF _<u>(For SEGMENT 2)</u>_ CURMW = 5 + 40 = 45 IF 45 <= 65 THEN COST = $150 + 40 MWh × $25/MWh = $1150 USEDMW = 5 + 40 = 45 END IF _<u>(For SEGMENT 3)</u>_ CURMW = 45 + 20 = 65 IF 65 <= 65 THEN COST = $1150 + 20 MWh × $20/MWh = $1550 USEDMW = 45 + 20 = 65 END IF

LOOP

Therefore, the total Hourly Willingness-to-Pay Amount is $1550 for a cleared Virtual Demand Bid of 65 MW.

###### **3. Calculation Examples for Virtual Supply**

Consider the following Virtual Supply Offer for a market Hour:

###### **Virtual Supply Offer**

<!-- Start of picture text -->
$/MWh 40MW,<br>$25/MWh<br>20MW,<br>$20/MWh<br>SEGMENT 1 SEGMENT 2 MWh<br><!-- End of picture text -->

First, consider the Day-Ahead cleared Virtual offer supply volume (DA_SCHD) of 3 MW for a Market Hour, which indicates only Segment 1 is considered because the DA_SCHD (3 MW) is less than the first segment BIDMW (20 MW). The logic used to calculate the Hourly Virtual Supply Offer Cost Amount is outlined below.

DA_SCHD = 3 MW COST = 0; CURMW = 0; USEDMW = 0; FOR SEGMENT = I TO 2 _<u>(For SEGMENT 1)</u>_ CURMW = 0 + 20 = 20 IF 20 <= 3 THEN _<u>FALSE</u>_ ELSE COST = 0 + (3 – 0) MWh × $20/MWh = $60 END LOOP _<u>(SEGMENT 2 is excluded)</u>_ END IF

###### LOOP

Therefore, the total Hourly cost amount is $60 for cleared Virtual Supply Offer of 3 MW.

Second, consider the Virtual Supply Offer DA_SCHD of 35 MW for a Market Hour, which indicates all segments are considered; however, Segment 2 is partially considered because DA_SCHD (35 MW) is less than the sum of the two bid MWs (20 + 40). The logic used to calculate the Supply Cost Amount is outlined below.

DA_SCHD = 35 MW COST = 0; CURMW = 0; USEDMW = 0; FOR SEGMENT = I TO 2 _<u>(For SEGMENT 1)</u>_ CURMW = 0 + 20 = 20 IF 20 <= 35 THEN COST = 0 + 20MWh × $20/MWh = $400 USEDMW = 0 + 20 = 20 END IF _<u>(For SEGMENT 2)</u>_ CURMW = 20 + 40 = 60 IF 60 <= 35 THEN _<u>FALSE</u>_ ELSE COST = $400 + (35 – 20) MWh × $25/MWh = $775 END LOOP END IF LOOP

Therefore, the total Hourly cost amount is $775 for cleared Virtual Supply Offer of 45 MW.

**4. Calculation Example for External Asynchronous Resources (EAR) Commercial Price Node Export Schedule MWP**

The EAR Export Schedule Willingness-to-Pay calculation methodology is described in Section E.11.1 (Calculation Overview) in this document. This may apply to both Day-Ahead and RealTime ELMP_MWP.

<!-- Start of picture text -->
20<br>$/MWh<br>10 50 100 MW<br>-15<br>-30<br><!-- End of picture text -->

Consider the following bid curve:

First, the Export Schedule cleared is 45 MWh in Day-Ahead Market and 60MWh in Real-Time Market. The Willingness-to-Pay amount in Day-Ahead Market is calculated as follows: 10MWh * $20/MWh + (45-10) MWh * (-$15/MWh) = $200 - $525 = -$325. The negative amount of willing-to-pay represents the credit of the Asset Owner for exporting (buying) 45MW energy in Day-Ahead Market.

In Real-Time Market, the MWP is evaluated from Day-Ahead Cleared Export energy to the RealTime Cleared Export energy.

The Willingness-to-Pay amount in Real-Time Market is calculated as follows:

[10MWh * $20/MWh + (50-10) MWh * (-$15/MWh) + (60 – 50) MWh * (-$30/MWh)] - [10MWh * $20/MWh + (45-10) MWh * (-$15/MWh)]

= [$200 - $600 - $300] – [$200 - $525]

= -$700 + $325 = $375

This negative amount of Willingness-to-Pay represents the credit to the Asset Owner for exporting (buying) 15MW (60 – 45) net energy in Real-Time Market.

### **D.8 Real-Time Price Volatility Make Whole Payment (RT_PV_MWP*)**

The Real-Time Price Volatility Make-Whole Payment Charge Type is comprised of the Day-Ahead Margin Assurance Payment (DAMAP) amount and the Real-Time Offer Revenue Sufficiency Guarantee Payment amount (RT_ORSGP). The Day-Ahead Margin Assurance Payment amount is intended to compensate an eligible Resource for market conditions that would erode the margin earned in the Day-Ahead such as RT dispatch less than their DA schedule and/or adverse Energy or Operating Reserves pricing. Resources that are committed in the Day-Ahead or Real-Time Energy and Operating Reserve Markets and are not otherwise eligible for the RT RSG MakeWhole Payment can be eligible for the Real-Time Offer Revenue Sufficiency Guarantee Payment under certain circumstances.

##### **D.8.1 Real-Time Offer Revenue Sufficiency Guarantee Payment (RTORSGP*)**

Resources committed DA or RT and are not otherwise eligible for a RT_RSG_MWP* are guaranteed recovery of their Incremental Energy and Operating Reserve Costs, providing they meet specified eligibility criteria. Since these Resources are either committed DA or RT Must-Run (RTMR), they are not eligible for Start-Up Cost or No-Load Cost.

A settlement calculation compares the sum of the Resource's eligible Real-Time Hourly Energy Revenue (RTORSGP_EN_REV_HR), Real-Time Hourly Operating Reserve Revenue (RTORSGP_ASM_REV_HR), and Real-Time Ramp Capability Revenue (RTORSGP_RC_REV_HR) to the sum of the RTORSGP_NRGA, the eligible Incremental Energy Cost, and Operating Reserve Cost for each Hour. If the sum of RTORSGP_EN_REV_HR, RTORSGP_ASM_REV_HR, and RTORSGP_RC_REV_HR is less than the sum of the RT_ASM_NRGA*, Incremental Energy Cost, and Operating Reserve Cost, the difference is credited to the Market Participant as RTORSGP*. For more information regarding the Hourly settlement calculations of RTORSGP* please see Market Settlements Calculation Guide.

Resources are only eligible for RTORSGP* in Dispatch Intervals in which they:

- Have a DA CP and have SPi and NXEi greater than the DA_SCHD*; or

- Have been committed as a RTMR and have SPi and NXEi greater than their RT_ECON_MIN.

An EAR is only eligible for RTORSGP* in Dispatch Intervals where NXEi is greater than the DA_SCHD*.

##### **D.8.1.1 Calculation Overview**

On an hourly basis, the calculation is as follows. In the calculations below ‘n’ represents the number of eligible Dispatch Intervals within the Hour:

1. **Determine the Base Output (BOi):** For RTMR Resources, the BOi is equal to the RT_DISP_MIN of the Resource. For DA committed Resources with a Dispatch Status of Self Schedule, the BOi is equal to the greater of the DA_SCHD* and the RT_DISP_MIN of the Resource, otherwise BOi is equal to the DA_SCHD*.

**IF** RTMR **THEN**

BOi = RT_DISP_MIN

**ELSEIF** DA Committed Resource and Dispatch Status = SS **THEN** BOi = MAX(RT_DISP_MIN, DA_SCHD)

###### **END IF**

**2. Determine the Pay Output (POi):** For RTMR Resources and DA committed Resources, the POi is equal to the minimum of Dispatch Interval Setpoint (SP) or Non-Excessive Energy amount (NXE).

**IF** RT_SPIN_MWi > 0 **AND** CRD_DPL_VOLi > 0 **THEN**

POi = MIN ( SP, NXE ) – CRD_DPL_VOLi

###### **ELSE**

POi = MIN ( SP, NXE )

**IF** RESOURCE TYPE = ESR **AND** SP >= 0 **THEN** POi = MIN( SP, NXE)

###### **ELSE**

POi = MAX( SP, NXE)

###### **END IF**

Where: SP = BP + REG_DEPL

_Note: When MRD_FL* = 1, then the calculation for POi will use Manual Re-Dispatch Basepoint (MRD_BP**) in place of Basepoint (BP**) when determining SP._

### Post Operating Processor 5 Minute Calculation Guide MS-OP-031-r49 Effective Date: NOV-11-2026

3. **Calculate the Real-Time ORSGP Incremental Energy Cost (RT_ORSGP_IE*)** : For each eligible Dispatch Interval in the Hour, the Incremental Energy Cost is equal to the RT Area Under the Offer Curve (AUC) between the BOi and the POi. The Dispatch Interval costs are then integrated over the Hour to arrive at the RT_ORSGP_IE*.

<!-- Start of picture text -->
𝑛 𝑃𝑂𝑖<br>RT_ORSGP_IE =   ⁄<br>∑(𝑖=1 𝐵𝑂∫𝑅𝑇_𝑂𝑓𝑓𝑒𝑟_𝐶𝑢𝑟𝑣𝑒× 𝑖 1 12) × MIN_IN_INT<br><!-- End of picture text -->

4. **Calculate the Real-Time ORSGP Hourly Ancillary Services Cost (RT_AS_AC*):** For each eligible Dispatch Interval in the Hour, for each Ancillary Service (AS), the RT_AS_AC* is calculated as the positive imbalance for each AS between RT and DA, multiplied by the applicable RT Availability Offer (AVOF). The Dispatch Interval costs are then integrated over the Hour to arrive at the RT_AS_AC*. The Real-Time Regulation Reserve Ancillary Services Cost (RT_REG_AC) will also include the Additional Regulating Mileage (ADD_REG_MIL_VOL) multiplied by the RT Regulating Mileage Offer (MIL_OF). Note there are no offer costs associated with Up Ramp Capability, Down Ramp Capability and online Short-Term Reserve.  Offline Short-Term Reserve has an offer cost.  Since these Resources are either committed DA or RT Must-Run (RTMR), they can only clear online Short-Term Reserve, thus there are no offer costs for Short-Term Reserve in this calculation.

<!-- Start of picture text -->
n<br>RTORSGP_REG_AC =   ( MAX ( ( RT_SET_REG_MW –  DA_SET_REG_VOL ), 0 ) ×<br>i = 1<br>          RT_TOTALREG_AVOF  × MIN_IN_INT x 1/12 ) +<br>n<br>  ( MAX ( ( RT_REG_MW –  RT_SET_REG_MW ) –<br>i = 1<br>          ( DA_REG_VOL – DA_SET_REG_VOL ), 0 ) ×<br>RT_REG_OF   × MIN_IN_INT x 1/12 ) +<br>n<br>  ( ADD_REG_MIL_MW × RT_MIL_OF × MIN_IN_INT )<br>i = 1<br><!-- End of picture text -->

_n_ RTORSGP_SPIN_AC =  ( MAX ( RT_SPIN _MW – DA_ SPIN _MW, 0 ) × _i_ = _1_ RT_SPIN _AVOF × MIN_IN_INT x 1/12 )

<!-- Start of picture text -->
n<br><!-- End of picture text -->

RTORSGP_SUPP_AC =  ( MAX ( RT_SUPP _MW – DA_ SUPP _VOL, 0) × _i_ = _1_

RT_SUPP_AVOF × MIN_IN_INT x 1/12 )

RT_AS_AC = RT_REG_AC + RT_SPIN_AC + RT_SUPP_AC

5. **Calculate the Real-Time ORSGP Hourly Energy Revenue (RTORSGP_EN_REV):** The RTORSGP_EN_REV is calculated as the Real-Time ORSGP Eligible MWh (RT_ORSGP_ELIG_MWH**) times the RT_LMP_EN_INT**.

_n_ RTORSGP_EN_REV =  ( RT_LMP_EN_INT × RT_ORSGP_ELIG_MWH ) x _i_ = _1_ MIN_IN_INT x 1/12

Where:

RT_ORSGP_ELIG_MWH =  POi – BOi

6. **Calculate the Real-Time ORSGP Hourly Ancillary Services Revenue (RTORSGP_AS_REV*)** : For each applicable Dispatch Interval in the Hour, for each AS, the RTORSGP_AS_REV* is calculated as the positive imbalance for each AS between RT and DA, multiplied by the applicable Dispatch Interval Real-Time Ancillary Service Market Clearing Price (RT_AS_MCP*). The Dispatch Interval revenues are then integrated over the Hour to arrive at the RTORSGP_AS_REV*. The RTORSGP Regulating Reserve Revenue (RTORSGP_REG_REV) will also include the Additional Regulating Mileage (ADD_REG_MIL_VOL) multiplied by the Dispatch Interval Real-Time Regulating Mileage Market Clearing Price (RT_REG_MIL_MCP**)

<!-- Start of picture text -->
n<br>RT_REG_REV = {   ( MAX ( ( RT_SET_REG_MW – DA_SET_REG_VOL ) , 0 ) ×<br>i = 1<br>RT_REG_MCP ) × MIN_IN_INT x 1/12 } +<br>n<br>{   ( ADD_REG_MIL_VOL × RT_REG_MIL_MCP ) }<br>i = 1<br><!-- End of picture text -->

<!-- Start of picture text -->
n<br>      RT_SPIN_REV =   ( MAX ( (RT_SET_SPIN _MW – DA_SET_ SPIN _VOL ) , 0 )<br>i = 1<br> × RT_SPIN _MCP × MIN_IN_INT x 1/12 )<br><!-- End of picture text -->

_n_ RT_SUPP_REV =  (MAX ( ( RT_SET_SUPP_MW – DA_SET_SUPP_VOL ) ), 0) _i_ = _1_ × RT_SUPP _MCP) × MIN_IN_INT x 1/12

RTORSGP_AS_REV = RT_REG_REV + RT_SPIN_REV +

RT_SUPP_REV

7. **Calculate the Real-Time ORSGP Hourly Short-Term Reserve Revenue (RTORSGP_STR_REV*)** : For each applicable Dispatch Interval in the Hour, the RTORSGP_STR_REV* is calculated as the positive imbalance between RT and DA, multiplied by the applicable Dispatch Interval Real-Time Short-Term Reserve Market Clearing Price (RT_STR_MCP*). The Dispatch Interval revenues are then integrated over the Hour to arrive at the RTORSGP_STR_REV*.

_n_ RT_STR_REV =  ( MAX ( (RT_STR_MW – DA STR VOL ) , 0 ) _i_ = _1_ × RT_STR_MCP × MIN_IN_INT x 1/12 )

RTORSGP_STR_REV = RT_STR_REV

8. **Calculate the Real-Time ORSGP Hourly Ramp Capability Revenue (RTORSGP_RC_REV*)** : For each applicable Dispatch Interval in the Hour, for both Down Ramp Capability, and Up Ramp Capability, the RTORSGP_RC_REV* is calculated as the positive imbalance between RT and DA, multiplied by the applicable Dispatch Interval RealTime Ramp Capability Market Clearing Price (RT_DRC_MCP* or RT_URC_MCP*). The Dispatch Interval revenues are then integrated over the Hour.

_n_ RT_DRC_REV =  ( MAX ( ( RT_DRC_MW – DA_DRC_VOL ) , 0 ) × _i_ = _1_ RT_DRC_MCP ) × MIN_IN_INT x 1/12

_n_ RT_URC_REV =  ( MAX ( ( RT_URC_MW – DA_URC_VOL ) , 0 ) × _i_ = _1_ RT_URC_MCP ) × MIN_IN_INT x 1/12

RTORSGP_RC_REV = RT_DRC_REV + RT_URC_REV

9. **Calculate the Real-Time ORSGP Net Regulation Guarantee Amount (RTORSGP_NRGA):** For Dispatch Intervals in which a resource is not eligible for RTORSGP, the Resource will not be assessed RTORSGP_NRGA.

**IF** RT_ORSGP_ELIG_MWHi > 0 **THEN**

_n_ RTORSGP_NRGA =  RT_NRGA_5MIN _i_ = _1_

**ELSE** ORSGP_NRGA = 0 **END IF**

10. **Calculate the Real-Time Hourly Offer Revenue Sufficiency Guarantee Payment (RTORSGP*)** : The RTORSGP* is the calculated as the minimum of (1) the difference between (a) the sum of (i) the RTORSGP_EN_REV, the (ii) RT_AS_REV*, and the (iii) RTORSGP_RC_REV* and (b) the sum of (i) RT_ORSGP_IE* and (ii) the RTORSGP_AS_AC* and (i) RT_ASM_NRGA* and (2) zero.

RTORSGP = MIN { [ ( RTORSGP_EN_REV + RT_AS_REV + RTORSGP_RC_REV + RTORSGP_STR_REV ) – (RT_ORSGP_IE + RTORSGP_AS_AC + RTORSGP_NRGA ) ], 0}

##### **D.8.1.2 Eligibility Rules**

Resources may be eligible for RTORSGP* provided they satisfy the specified eligibility criteria. The following subsections describe the eligibility criteria for a Day-Ahead Commitment Period and a Real-Time Must-Run Commitment Period.

##### **D.8.1.2.1 Eligibility for a DA CP**

A Resource, except DRR-I, is eligible for the RTORSGP* during a DA CP, providing that:

- The RT Offer Curve must be equal to the DA Offer Curve for each Hour in the CP

- The RT Economic, Emergency and Regulation Minimum Limits must be equal to the DA Economic, Emergency and Regulation Minimum Limits, respectively

- The RT Regulating Capacity, Regulating Mileage, Spinning and Supplemental Availability Offers must be equal to the DA Regulating Capacity, Regulating Mileage, Spinning and Supplemental Availability Offers

- The Resource is Dispatchable (DISP) for the applicable dispatch interval

      - Eligibility failure occurs if the Resource fails this criterion in 4 or more consecutive Dispatch Intervals in an Hour.

- The DA Ramp Capability Dispatch Status must be Economic (EC).

   - _Note: Not performed for Dispatchable Intermittent Resources._

- The RT Ramp Capability Dispatch Status must be Economic (EC).

   - _Note: Not performed for Dispatchable Intermittent Resources._

- The DA Short-Term Reserve Online Dispatch Status must be Economic (EC).

   - _Note: Not performed for Dispatchable Intermittent Resources._

- The RT Short-Term Reserve Online Dispatch Status must be Economic (EC).

   - _Note: Not performed for Dispatchable Intermittent Resources._

The above requirements are verified for each Dispatch Interval within the DA CP sequentially. In the event that a Resource fails the above eligibility criteria, it is ineligible for RTORSGP* in the Hour the failure occurs.

In addition, the DA Offer must satisfy the following conditions, if there is a non-zero DA_SCHD in the prior Hour. These conditions will be evaluated for each Hour of the CP, as long as it is not the first Hour of the CP:

- The offer price for the DA_SCHD in the current Hour must not increase by more than ten percent (10%) from the offer price for the DA_SCHD in the prior Hour.

- The DA Economic Maximum Limit (DA_ECON_MAX) in the current Hour must not decrease, by more than five (5) times the DA_RR, from the minimum of DA_SCHD or DA_ECON_MAX in the prior Hour.

In the event that a Resource fails the above DA Offer eligibility criteria, it is ineligible for RTORSGP* in the given failure Hour.

The following logic details the eligibility criteria listed above regarding prior Hour and current Hour comparisons for DA Offers:

- **IF** ( IE_OFFER_PRICE _CurrentHour_ – IE_OFFER_PRICE _PrioHour_ ) > **ABS** ( IE_OFFER_PRICE _PriorHour_ × 10 % )

**THEN** RT_ORSGP_FL*= 0

###### **END IF**

**IF** DA_ECON_MAX _CurrentHour_ <

[ **MIN** ( DA_SCHD _PriorHour_ , DA_ECON_MAX _PriorHour_ ) - ( DA_RR × 5 ) ] **THEN** RT_ORSGP_FL*= 0

**END IF**

##### **D.8.1.2.2 Eligibility for a RTMR CP**

A Resource, except DRR-I, is eligible for the RTORSGP* during a RTMR CP, providing that:

- The following Offer parameters must be the same as the prior Hour for each Hour in the RTMR CP, as long as it is not the first Hour of the RTMR CP:

   - Offer Curve

`o` Regulating, Spinning and Supplemental Availability Offers

`o` Hourly Economic, Emergency and Regulation Minimum Limits

- The offer data of the first Hour of the RTMR CP must be the same as the previous hour if there is a CP in the previous hour

- The Resource is Dispatchable (DISP) for the applicable dispatch interval

   - Eligibility failure occurs if the Resource fails this criterion in 4 or more consecutive Dispatch Intervals in an Hour.

- The RT Ramp Capability Dispatch Status must be Economic (EC).

_Note: Not performed for  Dispatchable Intermittent Resources._

   - Eligibility failure occurs if the Resource fails this criterion in 4 or more consecutive Dispatch Intervals in an Hour.

- The RT Short-Term Reserve Online Dispatch Status must be Economic (EC).

   - _Note: Not performed for Dispatchable Intermittent Resources._ Eligibility failure occurs if the Resource fails this criterion in 4 or more consecutive Dispatch Intervals in an Hour.

The above requirements are verified for each Dispatch Interval within RTMR CP sequentially. In the event that a Resource fails the above eligibility criteria, it is ineligible for RTORSGP* in the Hour the failure occurs.

_Note: The eligibility requirements outlined in Section D.8.1.2 will not apply in hours where the MRD_FL* = 1._

##### **D.8.1.3 Offer Determination**

For RTORSGP* the RT As-Dispatched Offer data is used exclusively.

#### **D.8.2 Day-Ahead Margin Assurance Payment (DA_MAP*)**

Resources with a DA CP may be dispatched in RT below their DA Schedule (DA_SCHD*) and settled at an RT_LMP_EN_INT** or Real-Time Ancillary Service Market Clearing Price (RT_AS_MCP*), eroding their DA margin. This may be caused by different market factors, including but not limited to, Manual Re-dispatch and Price Volatility. If a Resource is derated in RT, the DA_SCHD*, Day-Ahead Ancillary Services Volume (DA_AS_VOL*), Day-Ahead ShortTerm Reserve (DA_STR_VOL*) and Day-Ahead Up Ramp Capability Volume (DA_URC_VOL*) are adjusted based on the logic defined below. For more information regarding the Hourly settlement calculations of DA_MAP* please _s_ ee Market Settlements Calculation Guide. **D.8.2.1 Calculation Overview**

For each Dispatch Interval, the calculation is as follows:

Where:

DA_AS_VOL =

DA_REG_VOL for Regulation Reserve

DA_REG_SPIN_VOL for Regulation Reserve for Spinning Reserve Substitution

DA_SPIN_VOL for Spinning Reserve

DA_SUPP_VOL for Supplemental Reserve

RT_AS_MW =

RT_REG_MW for Regulation Reserve

RT_REG_SPIN_MW for Regulation Reserve for Spinning Reserve Substitution RT_SPIN_MW for Spinning Reserve

RT_SUPP_MW for Supplemental Reserve

1. **Calculate the Adjusted Day-Ahead Energy Volume (ADJ_DA_ENi), the Adjusted DayAhead Ancillary Services Volume (ADJ_DA_ASi), the Adjusted Day-Ahead Short-Term Reserve Volume (ADJ_DA_STRi) and the Adjusted Day-Ahead Up Ramp Capability Volume (ADJ_DA_URCi) in the event of a de-rate:**

   - a. **Calculate the Reduction Total (RED_TOTi):** The RED_TOTi is the maximum of (1) the difference between (a) the maximum of (i) the sum of the DA_SCHD*, DA_AS_VOL*, and DA_URC_VOL and (ii) the sum of the DA_SCHD* and DA_STR_VOL* and (b) the RT_DISP_MAX or (2) zero. If the RED_TOTi is zero (no de-rate), then the ADJ_DA_ENi, the ADJ_DA_ASi, and the ADJ_DA_URCi are equal to the DA_SCHD*, the DA_AS_VOL*, and the DA_URC_VOL*, respectively; skip to the “Calculate Dispatch Interval Day-Ahead Margin Assurance Payment Energy

Contribution (DAMAP_EN_CONi)” step:

**IF** MRD_FL = 1 **THEN**

RED_TOTi = MAX ( MAX ( DA_SCHD + DA_AS_VOL + DA_URC_VOL , DA_SCHD + DA_STR_VOL ) – MIN ( MAX ( DA_SCHD + DA_AS_VOL + DA_URC_VOL , DA_SCHD + DA_STR_VOL) , RT_ECON_MAX ) , 0 )

###### **ELSE**

RED_TOTi = MAX ( MAX ( DA_SCHD + DA_AS_VOL + DA_URC_VOL , DA_SCHD + DA_STR_VOL ) - RT_DISP_MAX, 0 )

**END IF**

- b. **Calculate the Potential Reduction of Energy (POT_RED_ENi), Potential Reduction of Ancillary Services (POT_RED_ASi), Potential Reduction of ShortTerm Reserve (POT_RED_STRi),_Potential Reduction of Up Ramp Capability (POT_RED_URCi), and Potential Reduction Total (POT_RED_TOTi):** The POT_RED_ENi, POT_RED_ASi for each ancillary product, POT_RED_STRi, and POT_RED_URCi is the maximum of (1) the difference between (a) the DA_SCHD*, DA_AS_VOL*, DA_STR_VOL*, or DA_URC_VOL and (b) the AVG_BP**, RT_AS_MW**, or RT_STR_MW**,  RT_URC_MW** or (2) zero. The POT_RED_TOTi is equal to the sum of the POT_RED_ENi, the POT_RED_ASi, the POT_STR_VOLi, and the POT_RED_URCi. These calculations are defined as follows:

POT_RED_ENi = MAX ( DA_SCHD - AVG_BP , 0 ) POT_RED_REGi = MAX ( DA_SET_REG_VOL - RT_SET_REG_MW, 0 ) POT_RED_REG_SPINi = MAX ( ( DA_REG_VOL – DA_SET_REG_VOL ) – ( RT_REG_MW – RT_SET_REG_MW ), 0 ) POT_RED_SPINi = MAX ( DA_SPIN_VOL - RT_SPIN_MW, 0 ) POT_RED_SUPPi = MAX ( DA_SUPP_VOL - RT_SUPP_MW, 0 ) POT_RED_STRi = MAX ( DA_STR_VOL – RT_STR_MW , 0 ) POT_RED_URCi = MAX ( DA_URC_VOL – RT_URC_MW , 0 ) POT_RED_TOTi = POT_RED_ENi + POT_RED_ASi + POT_RED_STRi + POT_RED_URCi

POT_RED_ASi = POT_RED_REGi + POT_RED_REG_SPINi + POT_RED_SPINi + POT_RED_SUPPi

- c. **Calculate the Reduction of Energy (RED_ENi), Reduction of Ancillary Service**

**(RED_ASi), Reduction of Short-Term Reseve (RED_STRi), and Reduction of Up Ramp Capability (RED_URCi):** If the POT_RED_ENi, POT_RED_ASi for each ancillary product, POT_RED_STRi, or POT_RED_URCi is zero, then the RED_ENi, RED_ASi, RED_STRi, or RED_URCi is zero. Otherwise, the RED_ENi, RED_ASi for each product, RED_STRi, and RED_URCi is the RED_TOTi multiplied by the applicable POT_RED_ENi, POT_RED_ASi, POT_RED_STRi, or POT_RED_URCi value, divided by the POT_RED_TOTi:

RED_ENi = **IF** POT_RED_ENi = 0 **THEN** RED_ENi = 0

###### **ELSE**

RED_ENi = RED_TOTi × ( POT_RED_ENi / POT_RED_TOTi ) **END IF**

RED_REGi = **IF** POT_RED_REGi = 0 **THEN** RED_REGi = 0

###### **ELSE**

RED_REGi = RED_TOTi × (POT_RED_REGi / POT_RED_TOTi ) **END IF**

RED_REG_SPINi =

**IF** POT_RED_REG_SPINi = 0 **THEN** RED_REG_SPINi = 0

###### **ELSE**

RED_REG_SPINi = RED_TOTi × (POT_RED_REG_SPINi / POT_RED_TOTi ) **END IF**

RED_SPINi =

**IF** POT_RED_SPINi = 0 **THEN** RED_SPINi = 0

###### **ELSE**

RED_SPINi = RED_TOTi × (POT_RED_SPINi / POT_RED_TOTi ) **END IF**

RED_SUPPi =

**IF** POT_RED_SUPPi = 0 **THEN** RED_SUPPi = 0

###### **ELSE**

RED_SUPPi = RED_TOTi × (POT_RED_SUPPi / POT_RED_TOTi )

###### **END IF**

RED_STRi = **IF** POT_RED_STRi = 0 **THEN** RED_STRi = 0

**ELSE**

RED_STRi = RED_TOTi × (POT_RED_STRi / POT_RED_TOTi ) **END IF**

RED_URCi = **IF** POT_RED_URCi = 0 **THEN** RED_URCi = 0

**ELSE** RED_URCi = RED_TOTi × (POT_RED_URCi / POT_RED_TOTi ) **END IF**

RED_ASi = RED_REGi + RED_REG_SPINi + RED_SPINi + RED_SUPPi

- d. **Calculate the ADJ_DA_ENi, ADJ_DA_ASi, ADJ_DA_STRi, and ADJ_DA_URCi values:** The ADJ_DA_ENi, ADJ_DA_ASi for each product, ADJ_DA_STRi, and ADJ_DA_URCi is the applicable DA_SCHD*, DA_AS_VOL*, DA_STR_VOL*, or DA_URC_VOL value less the applicable RED_ENi, RED_ASi for each product, RED_STRi, or RED_URCi value:

ADJ_DA_ENi = MAX ( DA_SCHD - RED_ENi , 0 )

ADJ_DA_REGi = MAX ( DA_SET_REG_VOL - RED_REGi , 0 )

ADJ_DA_REG_SPINi = MAX ( ( DA_REG_VOL – DA_SET_REG_VOL ) - RED_REG_SPINi , 0 )

ADJ_DA_SPINi = MAX ( DA_SPIN_VOL - RED_SPINi , 0 ) ADJ_DA_SUPPi = MAX ( DA_SUPP_VOL - RED_SUPPi , 0 ) ADJ_DA_STRi = MAX ( DA_STR_VOL - RED_STRi , 0 ) ADJ_DA_URCi = MAX ( DA_URC_VOL - RED_URCi , 0 )

ADJ_DA_ASi = ADJ_DA_REGi + ADJ_DA_REG_SPINi + ADJ_DA_SPINi + ADJ_DA_SUPPi

2. **Calculate the Dispatch Interval Day-Ahead Margin Assurance Payment Energy Contribution (DAMAP_EN_CONi):**

   - a. If the Dispatch Interval Basepoint (BP**) and Dispatch Interval Non-Excessive Energy (NXEi), are less than the ADJ_DA_ENi then the DAMAP_EN_CONi(a.) is equal to the difference between 1) the as-offered deviation charge and 2) the charge of settling at the BP**. The as-offered deviation charge is equal to the greater of (I) the difference between 1) the DA Area Under the Offer Curve (AUC) from zero to the ADJ_DA_ENi and 2) the DA AUC zero to the greater of a) the NXEi and b) the Dispatch Interval Basepoint (BP**) and (II) the difference between 1) the RT Area Under the Offer Curve (AUC) from zero to the ADJ_DA_ENi and 2) the RT AUC zero to the greater of a) the NXEi and b) the Dispatch Interval Basepoint (BP**). The charge of settling at the BP** is equal to the product of 1) the difference between a) the ADJ_DA_ENi and b) the maximum of the i) NXEi and ii) the BP** and 2) the RT_LMP_EN_INT**.

DAMAP_EN_CONi(a.) =

**IF** BP < ADJ_DA_ENi **AND** NXEi < ADJ_DA_ENi **THEN** DAMAP_EN_CONi(a.) =

<!-- Start of picture text -->
𝐴𝐷𝐽_𝐷𝐴_𝐸𝑁𝑖 𝑀𝐴𝑋(𝑁𝑋𝐸,𝐵𝑃)<br>MAX [<br>𝐷𝐴_𝑂𝑓𝑓𝑒𝑟_𝐶𝑢𝑟𝑣𝑒− 𝐷𝐴_𝑂𝑓𝑓𝑒𝑟_𝐶𝑢𝑟𝑣𝑒<br>∫ ∫<br>( 0 0 ) ,<br>𝐴𝐷𝐽_𝐷𝐴_𝐸𝑁𝑖 𝑀𝐴𝑋(𝑁𝑋𝐸,𝐵𝑃)<br>𝑅𝑇_𝑂𝑓𝑓𝑒𝑟_𝐶𝑢𝑟𝑣𝑒− 𝑅𝑇_𝑂𝑓𝑓𝑒𝑟_𝐶𝑢𝑟𝑣𝑒 ] –<br>∫ ∫<br>( 0 0 )<br> [ ( ADJ_DA_ENi – MAX (NXEi, BP ) ) × RT_LMP_EN_INT ]<br>END IF<br><!-- End of picture text -->

_Note: If the BP is less than the ADJ_DA_ENi, but the NXEi is greater than the ADJ_DA_ENi, the DAMAP_EN_CONi(a.) is zero._

_Note: When MRD_FL* = 1, the calculation for DAMAP_EN_CONi(a) will use the Manual Re-Dispatch Basepoint (MRD_BP**) in  place of the Basepoint (BP**)._

_Note: When MRD_FL* = 0 and RES_LP_VOL = 0, DAMAP_EN_CONi(a.) is zero._

- **b.** If the BP** and NXEi are greater than or equal to the ADJ_DA_ENi then the DAMAP_EN_CONi(b.) is equal to greater of 1) the difference between a) the charge of settling at the BP** and b) the as-offered deviation charge and 2) zero. The charge of settling at the BP** is equal to the product of 1) the difference between a) the NXEi and b) the ADJ_DA_ENi multiplied by 2) the RT_LMP_EN*. The as-offered deviation charge is equal to the difference between 1) RT AUC from zero to the NXEi and 2) RT AUC from zero to the ADJ_DA_ENi.

DAMAP_EN_CONi(b.) =

**IF** BP >= ADJ_DA_ENi **AND** NXEi >= ADJ_DA_ENi **THEN** DAMAP_EN_CONi(b.) =

MAX { [ ( NXEi – ADJ_DA_ENi ) × RT_LMP_EN_INT ] –

<!-- Start of picture text -->
NXEi ADJ _ DA _ ENi<br>(  RT _ Offer _ Curve  –   RT _ Offer _ Curve ) , 0 }<br>0 0<br><!-- End of picture text -->

###### **END IF**

_Note: If BP is greater than the ADJ_DA_ENi, but the NXEi is less than the ADJ_DA_ENi, the DAMAP_EN_CONi(b.) is zero._

_Note: When MRD_FL* = 0 and RES_LP_VOL = 0, DAMAP_EN_CONi(b.) is zero._

3. **Calculate the Dispatch Interval Day-Ahead Margin Assurance Payment Ancillary Service Contribution (DAMAP_AS_CONi):**

   - a. If the RT Ancillary Service Cleared MW Volume (RT_AS_MW**) for a given AS is less than the ADJ_DA_ASi for that same product, then the DAMAP_AS_CONi(a.) is equal to the difference between 1) the as-offered deviation charge and 2) the charge of settling at the RT_AS_MW**. The as-offered deviation charge is equal to the product of 1) the difference between a) the ADJ_DA_ASi and b) the RT_AS_MW** and 2) the DA Availability Offer or DA Availability Regulating Reserve Capacity Offer for Regulating Reserve substituted for Spinning Reserve (AVOF). The charge of settling at the RT_AS_MW** is equal to the product of 1) the difference between a) the ADJ_DA_ASi and b) the RT_AS_MW** and 2) the Ancillary Service Market Clearing Price (RT_AS_MCP**). Regulating Reserve substituted for Spinning Reserve (REG_SPIN_VOL**) is paid the Spinning Reserve Market Clearing Price

(SPIN_MCP**).

DAMAP_REG_CONi(a.) =

**IF** RT_SET_REG_MW < ADJ_DA_REGi **THEN** DAMAP_REG_CONi(a.) = MAX [ ( ADJ_DA_REGi – RT_SET_REG_ MW ) × DA_TOTALREG_AVOF, ( ADJ_DA_REGi – RT_SET_REG_ MW ) × RT_TOTALREG_AVOF ] – [ ( ADJ_DA_REGi – RT_SET_REG_ MW ) × RT_REG_MCP ] **END IF**

DAMAP_SPIN_CONi(a.) =

**IF** RT_SPIN_MW < ADJ_DA_SPINi **THEN** DAMAP_SPIN_CONi(a.) = MAX [ ( ADJ_DA_SPINi – RT_SPIN_ MW ) × DA_SPIN_AVOF, ( ADJ_DA_SPINi – RT_SPIN_ MW ) × RT_SPIN_AVOF ] – [ ( ADJ_DA_SPINi – RT_SPIN_ MW ) × RT_SPIN_MCP ] **END IF**

DAMAP_REG_SPIN_CONi(a.) =

**IF** ( RT_REG_MW – RT_SET_REG_MW ) < ADJ_DA_REG_SPINi **THEN** DAMAP_REG_CONi(a.) = MAX [ ( ADJ_DA_REG_SPINi – ( RT_REG_ MW – RT_SET_REG_MW ) ) × DA_REG_AVOF, ( ADJ_DA_REG_SPINi – ( RT_REG_ MW – RT_SET_REG_MW ) ) × RT_REG_AVOF ] – [ ( ADJ_DA_REG_SPINi – ( RT_REG_ MW – RT_SET_REG_MW ) × RT_SPIN_MCP ]

**END IF**

DAMAP_SUPP_CONi(a.) =

**IF** RT_SUPP_MW < ADJ_DA_SUPPi **THEN** DAMAP_SUPP_CONi(a.) = MAX [ ( ADJ_DA_SUPPi – RT_SUPP_ MW ) × DA_SUPP_AVOF, ( ADJ_DA_SUPPi – RT_SUPP_ MW ) × RT_SUPP_AVOF ] – [ ( ADJ_DA_SUPPi – RT_SUPP_ MW ) × RT_SUPP_MCP ] **END IF**

_Note: When MRD_FL* = 0 and RES_LP_VOL = 0, DAMAP_AS_CONi(a.) is zero._

- b. If the RT_AS_MW** for a given AS is greater than or equal to the ADJ_DA_ASi for that same product then the DAMAP_AS_CONi(b.) is equal to the greater of 1) the difference between a) the charge of settling at the RT_AS_MW** and b) the as-offered deviation charge and 2) zero. The charge of settling at the RT_AS_MW** is equal to the product of 1) the difference between a) the RT_AS_MW** and b) the ADJ_DA_ASi and 2) the RT_AS_MCP**. The as-offered deviation charge is equal to the product of 1) the difference between a) the RT_AS_MW** and b) the ADJ_DA_ASi and 2) the RT AVOF.

DAMAP_REG_CONi(b.) =

**IF** RT_SET_REG_MW >= ADJ_DA_REGi **THEN**

DAMAP_REG_CONi(b.) =

MAX { [ ( RT_SET_REG_ MW  - ADJ_DA_REGi ) × RT_REG_MCP ]  -

[ ( RT_SET_REG_ MW - ADJ_DA_REGi ) × RT_TOTALREG_AVOF ], 0 } **END IF**

DAMAP_SPIN_CONi(b.) =

**IF** RT_SPIN_MW >= ADJ_DA_SPINi **THEN**

DAMAP_SPIN_CONi(b.) =

MAX { [ ( RT_SPIN_ MW  - ADJ_DA_SPINi ) × RT_SPIN_MCP ]  -

[ ( RT_SPIN_ MW - ADJ_DA_SPINi ) × RT_SPIN_AVOF ], 0 }

###### **END IF**

DAMAP_REG_SPIN_CONi(b.) =

- **IF** ( RT_REG_MW – RT_SET_REG_MW ) >= ADJ_DA_REG_SPINi **THEN** DAMAP_REG_SPIN_CONi(b.) =

MAX { [ ( ( RT_REG_ MW – RT_SET_REG_MW ) - ADJ_DA_REG_SPINi ) × RT_SPIN_MCP ] - [ ( ( RT_REG_ MW – RT_SET_REG_MW ) - ADJ_DA_REG_SPINi ) × RT_REG_AVOF ], 0 }

###### **END IF**

DAMAP_SUPP_CONi(b.) =

**IF** RT_SUPP_MW >= ADJ_DA_SUPPi **THEN**

DAMAP_SUPP_CONi(b.) =

MAX { [ ( RT_SUPP_ MW  - ADJ_DA_SUPPi ) × RT_SUPP_MCP ]  - [ ( RT_SUPP_ MW - ADJ_DA_SUPPi ) × RT_SUPP_AVOF ], 0 }

###### **END IF**

_Note: When MRD_FL* = 0 and RES_LP_VOL = 0, DAMAP_AS_CONi(b.) is zero._

4. **Calculate the Dispatch Interval Day-Ahead Margin Assurance Payment Short-Term Reserve Contribution (DAMAP_STR_CONi), except for DRR-I:**

   - a. If the RT Short-Term Reserve Cleared MW Volume (RT_STR_MW**) is less than the ADJ_DA_STRi, then the DAMAP_STR_CONi(a.) is equal to the charge of settling at the RT_STR_MW**. There is no consideration of an as-offered deviation charge since the resource has a Day-Ahead commitment and could only have cleared online ShortTerm Reserve which has no offer cost.  The charge of settling at the RT_STR_MW** is equal to the product of 1) the difference between a) the ADJ_DA_STRi and b) the RT_STR_MW** and 2) the Short-Term Reserve Market Clearing Price (RT_STR_MCP**).

DAMAP_STR_CONi(a.) =

**IF** RT_STR_MW < ADJ_DA_STRi **THEN**

DAMAP_STR_CONi(a.) =

- ( RT_STR_MW - ADJ_DA_STRi   ) × RT_STR_MCP

- **END IF**

_Note: When MRD_FL* = 0 and RES_LP_VOL = 0, DAMAP_STR_CONi(a.) is zero._

- b. If the RT_STR_MW** is greater than or equal to the ADJ_DA_STRi then the DAMAP_STR_CONi(b.) is equal to the charge of settling at the RT_STR_MW**. There is no consideration of an as-offered deviation charge since the resource has a DayAhead commitment and could only have cleared online Short-Term Reserve which has no offer cost.  The charge of settling at the RT_STR_MW** is equal to the product of 1) the difference between a) the RT_STR_MW** and b) the ADJ_DA_STRi and 2) the RT_STR_MCP**.

DAMAP_STR_CONi(b.) =

**IF** RT_STR_MW >= ADJ_DA_STRi **THEN**

DAMAP_STR_CONi(b.) =

- MAX [ ( RT_STR_MW - ADJ_DA_STRi ) × RT_STR_MCP, 0 ]

- **END IF**

_Note: When MRD_FL* = 0 and RES_LP_VOL = 0, DAMAP_STR_CONi(b.) is zero._

Note: Short-Term Reserve is not a Contingency Reserve product. DRR-Is are only eligible for offline Short-Term Reserve and therefore are not evaluated for the STR portion of DAMAP.

5. **Calculate the Dispatch Interval Day-Ahead Margin Assurance Payment Up Ramp Capability Contribution (DAMAP_URC_CONi):**

   - a. If the RT Up Ramp Capability Cleared MW Volume (RT_URC_MW**) is less than the ADJ_DA_URCi, then the DAMAP_URC_CONi(a.) is equal to the product of 1) the difference between a) the ADJ_DA_URCi and b) the RT_URC_MW** and 2) the RT Up Ramp Capability Market Clearing Price (RT_URC_MCP**).

DAMAP_URC_CONi(a.) =

**IF** RT_URC_MWi < ADJ_DA_URCi **THEN**

DAMAP_URC_CONi(a.) =

- ( RT_URC_ MWi – ADJ_DA_URCi ) × RT_URC_MCP

###### **END IF**

_Note: When MRD_FL* = 0 and RES_LP_VOL = 0, DAMAP_URC_CONi(a.) is zero._

- b. If the RT_URC_MW** is greater than or equal to the ADJ_DA_URCi, then the DAMAP_URC_CONi(b.) is equal to the greater of 1) the difference between a) the RT_URC_MW** and b) the ADJ_DA_URCi, multiplied by the RT_URC_MCP** and 2) zero.

DAMAP_URC_CONi(b.) =

**IF** RT_URC_MWi >= ADJ_DA_URCi **THEN** DAMAP_URC_CONi(b.)=

MAX [ ( RT_URC_ MWi - ADJ_DA_URCi ) × RT_URC_MCP , 0 ] **END IF**

_Note: When MRD_FL* = 0 and RES_LP_VOL = 0, DAMAP_URC_CONi(b.) is zero._

6. **Calculate the Dispatch Interval Day-Ahead Margin Assurance Payment Down Ramp Capability Contribution (DAMAP_DRC_CONi):**

- a. If the RT Down Ramp Capability Cleared MW Volume (RT_DRC_MW**) is less than the DA_DRC_VOL, then the DAMAP_DRC_CONi(a.) is equal to the product of 1) the difference between a) the DA_DRC_VOL and b) the RT_DRC_MW** and 2) the RT Down Ramp Capability Market Clearing Price (RT_DRC_MCP**).

DAMAP_DRC_CONi(a.) =

**IF** RT_DRC_MWi < DA_DRC_VOL **THEN** DAMAP_DRC_CONi(a.) =

( RT_DRC_ MWi – DA_DRC_VOL) × RT_DRC_MCP **END IF**

_Note: When MRD_FL* = 0 and RES_LP_VOL = 0, DAMAP_DRC_CONi(a.) is zero._

- b. If the RT_DRC_MW** is greater than or equal to the ADJ_DA_URCi, then the DAMAP_URC_CONi(b.) is equal to the greater of 1) the difference between a) the RT_DRC_MW** and b) the DA_DRC_VOL, multiplied by the RT_DRC_MCP** and 2) zero.

DAMAP_DRC_CONi(b.) =

**IF** RT_DRC_MWi >= DA_DRC_VOL **THEN** DAMAP_DRC_CONi(b.)=

MAX [ ( RT_DRC_ MWi - DA_DRC_VOL ) × RT_DRC_MCP , 0 ] **END IF**

_Note: When MRD_FL* = 0 and RES_LP_VOL = 0, DAMAP_DRC_CONi(b.) is zero._

7. **Calculate the DA_MAP* for the Hour:**

   - a. The Hourly Day-Ahead Margin Assurance Payment Energy Contribution (DAMAP_EN_CON_HR*) is equal to the sum of the DAMAP_EN_CONi(a.) and DAMAP_EN_CONi(b.) for each eligible Dispatch Interval in the Hour, divided by 12.

_n_

DAMAP_EN_CON_HR =  [ ( DAMAP_EN_CONi(a.) + DAMAP_EN_CONi(b.) ) ] × 1/12 _i_ = _1_

_Note: In the calculation above ‘n’ represents the number of eligible Dispatch Intervals within the Hour._

- b. The Hourly Day-Ahead Margin Assurance Payment Ancillary Service Contribution (DAMAP_AS_CON_HR*) is equal to the sum of the DAMAP_AS_CONi(a.) and DAMAP_AS_CONi(.b) for each AS, for each eligible Dispatch Interval in the Hour, divided by 12. The DAMAP_REG_CON_HR also includes the margin from Additional Regulating Mileage. The margin from Additional Regulating Margin is equal to the product of 1) the maximum of a) the difference between i) the RT_REG_MIL_MCPi and ii) MIL_OFh and b) zero and 2) the ADD_REG_MIL_VOLi. The DAMAP_SPIN_CON_HR also includes the contribution from Regulating Reserve substituted for Spinning Reserve.

_n_ DAMAP_REG_CON_HR = {  [ DAMAP_REG_CONi(.a) + DAMAP_REG_CONi(b.) ] × _i_ = _1 n_ 1/12 } + {  MAX ( RT_REG_MIL_MCPi – MIL_OFh, 0 ) x ADD_REG_MIL_VOLi } _i_ = _1 n_ DAMAP_SPIN_CON_HR = {  [ DAMAP_SPIN_CONi(.a) + DAMAP_SPIN_CONi(b.) ] × _i_ = _1_

<!-- Start of picture text -->
n<br>1/12 } + {  [ DAMAP_REG_SPIN_CONi(.a) + DAMAP_REG_SPIN_CONi(b.) ] × 1/12 }<br>i = 1<br><!-- End of picture text -->

<!-- Start of picture text -->
n<br>DAMAP_SUPP_CON_HR =  [ DAMAP_SUPP_CONi(.a) + DAMAP_SUPP_CONi(b.) ] ×<br>i = 1<br><!-- End of picture text -->

###### 1/12

_Note: In the calculations above ‘n’ represents the number of eligible Dispatch Intervals within the Hour._

- c. The Hourly Day-Ahead Margin Assurance Payment Short-Term Reserve Contribution (DAMAP_STR_CON_HR*) is equal to the sum of the DAMAP_STR_CONi(a.) and DAMAP_STR_CONi(b.) for each eligible Dispatch Interval in the Hour, divided by 12.

   - _n_

   - DAMAP_STR_CON_HR = {  [ DAMAP_STR_CONi(.a) + DAMAP_STR_CONi(b.) ] × 1/12} _i_ = _1_

- d. The Hourly Day-Ahead Margin Assurance Payment Ramp Capability Contribution (DAMAP_RC_HR*) is equal to the sum of the DAMAP_RC_CONi(a.) and DAMAP_RC_CONi(.b) for each Ramp Capability product, for each eligible Dispatch Interval in the Hour, divided by 12.

_n_

DAMAP_URC_CON_HR = {  [ DAMAP_URC_CONi(.a) + DAMAP_URC_CONi(b.) ] × 1/12 _i_ = _1_

}

_n_ DAMAP_DRC_CON_HR = {  [ DAMAP_DRC_CONi(.a) + DAMAP_DRC_CONi(b.) ] × _i_ = _1_

1/12 }

_Note: In the calculations above ‘n’ represents the number of eligible Dispatch Intervals within the Hour._

- e. DA_MAP* is equal to the minimum of (1) the sum of (a) the DAMAP_EN_CON_HR* and (b) the DAMAP_REG_CON_HR* and (c) the DAMAP_SPIN_CON_HR* and (d) the DAMAP_SUPP_CON_HR* and (e) DAMAP_STR_CON_HR* and (f) the DAMAP_URC_CON_HR* and (g) the DAMAP_DRC_CON_HR*, or (2) zero.

DA_MAP = MIN [ ( DAMAP_EN_CON_HR + DAMAP_REG_CON_HR + DAMAP_SPIN_CON_HR + DAMAP_SUPP_CON_HR + DAMAP_STR_CON_HR + DAMAP_URC_CON_HR + DAMAP_DRC_CON_HR ), 0 ]

A negative DA_MAP* indicates the DA margin was eroded and the Market Participant will receive a DA_MAP* credit in that Hour. A positive DA_MAP* indicates the DA margin was not eroded and the Market Participant will not receive a DA_MAP* in that Hour.

##### **D.8.2.2 Eligibility Rules**

Resources, except for DRR-I, are only eligible for DA_MAP* in Dispatch Intervals in which all of the following apply:

- The Resource has a DA CP.

- The DA Ramp Capability Dispatch Status must be Economic (EC).

- The RT Ramp Capability Dispatch Status must be Economic (EC).

      - Eligibility failure occurs if the Resource fails this criterion in 4 or more consecutive Dispatch Intervals in an Hour.

- The Resource is Dispatchable (DISP) for the applicable dispatch interval

      - Eligibility failure occurs if the Resource fails this criterion in 4 or more consecutive Dispatch Intervals in an Hour.

- The DA Short-Term Reserve Online Dispatch Status must be Economic (EC).

   - _Note: Not performed for Dispatchable Intermittent Resources._

- The RT Short-Term Reserve Online Dispatch Status must be Economic (EC).

      - Eligibility failure occurs if the Resource fails this criterion in 4 or more consecutive Dispatch Intervals in an Hour.

   - _Note: Not performed for Dispatchable Intermittent Resources._

- For Electric Storage Resources, the Day-Ahead Commitment Status must be equal to the Real-Time Commitment Status.

      - Eligibility failure occurs if the ESR fails this criterion in one Dispatch Intervals in an Hour.

- For DRR-I, the resource must have a Day Ahead Schedule for Contingency Reserves.

- For DRR-I, the RT Offer Curve and Dispatch Status must be equal to the DA Offer Curve and Dispatch Status for each Hour in the CP.

The above requirements, except DRR-I, are verified for each Dispatch Interval within the Hour. In the event that a Resource fails any these eligibility criteria in an Hour, it is ineligible for DA_MAP* in that Hour.

In addition, except for DRR-I, the DA Offer must satisfy the following conditions, if there is a nonzero DA_SCHD in the prior Hour. These conditions will be evaluated for each Hour of the CP, as long as it is not the first Hour of the CP:

- The offer price for the DA_SCHD in the current Hour must not decrease by more than ten percent (10%) from the offer price for the DA_SCHD in the prior Hour.

- The maximum of the following current Hour values: 1) DA_ECON_MIN, or 2) the AsCommitted Self-Schedule MW for instances where the Energy Dispatch Status is selfschedule, must not increase by more than five (5) times the DA_RR, from the maximum of the following prior Hour values: 1) DA_SCHD, 2) DA_ECON_MIN, or 3) As-Committed SS MW for instances where the Energy Dispatch Status is selfschedule.

_Note: This is not performed for Electric Storage Resources._

In the event that a Resource fails the above DA Offer eligibility criteria, it is ineligible for DA_MAP* in the given failure Hour.

_Note: The eligibility requirements outlined in Section D.8.2.2 will not apply in hours where the MRD_FL* = 1._

The following logic details the eligibility criteria listed above regarding prior Hour and current Hour comparisons for DA Offers:

**IF** ( IE_OFFER_PRICE _PriorHour_ – IE_OFFER_PRICE _CurrentHour_ ) >

**ABS** ( IE_OFFER_PRICE _PriorHour_ × 10 % )

**THEN** DA_MAP_FL* = 0

**END IF**

**IF** DA_MIN_LIMIT _CurrentHour_ >

- [ **MAX** ( DA_MIN_LIMIT _PriorHour_ , DA_SCHD _PriorHour_ ) + ( DA_RR × 5 ) ]

- **THEN** DA_MAP_FL* = 0

**END IF**

_Where:_

DA_MIN_LIMIT = **MAX** ( DA_ECON_MIN, **IF** ( DA_ENERGY_DISP_STATUS = ‘SS’, THEN ENERGY_SS_MW, **ELSE** 0 ) )

##### **D.8.2.3 Manual Re-Dispatch to Zero MW**

When a Resource has been Manually Re-Dispatched to zero MW (decommitted), the Manual ReDispatch Flag (MRD_FL) will be set to “1” or “Y” for the Manual Re-Dispatch period plus any additional hours to fulfill the Resource’s As-Committed minimum down time requirement. In the event that a Resource injects energy in an hour prior to the end of the minimum down time, the Manual Re-Dispatch Flag will be set to “1” or “Y” in that hour but will not be set in any subsequent hours. During the time period of the Manual Re-dispatch to zero plus any additional minimum down time hours, DAMAP eligibility requirements will be waived.

In addition to DAMAP compensation, a Resource that has been Manually Re-Dispatched to zero MW (decommitted) may recover Start-Up Costs incurred to return to online status following the event. In order to receive Start-Up Costs in this situation, the following requirements must be met:

- Resource returns to online status following the Manual Re-dispatch period.

- Resource does not remain online for a subsequent commitment period in which it receives Start-Up cost recovery.

   - MISO will not grant exemptions for improperly set Control Mode instances.

- The calculation for determining the appropriate Start-Up Cost will be the same as described in section D.7.2 of this document.

##### **D.8.3 Performance Factor (PERF_FCT*)**

The Performance Factor (PERF_FCT*) is calculated each hour to determine the eligible percentage of Hourly Real-Time Price-Volatility Make Whole Payment Amount (RT_PV_MWP_HR).  The PERF_FCT is an Energy mileage-based calculation that measures how closely a Resource follows dispatch instructions across a market hour based on its offered Ramp Rate.

For purposes of determining the eligible percentage for DA_MAP and/or RT_ORSGP make-whole payments, the Performance Ratio (PERF_RATIO) is first calculated.  The PERF_RATIO will then determine the applicable PERF_FCT based on the predefined tolerances applied to the PERF_RATIO.  The PERF_FCT can be a value no less than 0 or no greater than 1.  This calculation is not performed for DRR-I. For more information regarding the hourly settlement calculations of RT_PV_MWP, please see Market Settlements Calculation Guide.

The Real-Time Ramp Rate (RT_RRi) for a Dispatch Interval is determined by using the Bidirectional Ramp Rate (BI_RRi**), Up Ramp Rate or Discharge Ramp Rate for ESRs (UP_RRi**), and Down Ramp Rate or Charge Ramp Rate for ESRs (DN_RRi**) which are the values used by the UDS for the given Dispatch Interval.  These values are determined based on the following hierarchy:

1. Ramp Rate override

2. Ramp Rate Curve enabled

3. Hourly Offer Ramp Rate

4. Default Offer Ramp Rate

##### **D.8.3.1 Calculation Overview**

On an hourly basis, the calculation is as follows. In the calculations below ‘n’ represents the number of eligible Dispatch Intervals within the Hour:

###### 1. **Determine the Hourly Performance Ratio (PERF_RATIO):**

PERF_RATIO = ( RT_RR - AVG_DEV ) / RT_RR

Where:

_n_ RT_RR =  ( RT_RRi x 10 ) / n _i_ = _1_

_n_ AVG_DEV =  ABS( AVG_SPi – ABS( RES_LP_VOLi ) ) / n _i_ = _1_

Where:

n is the number of committed intervals in the market hour

RT_RRi = **IF** DISP = 0 **THEN** 0 **ELSEIF** ( RT_REG_MW > 0 AND RT_REG_SS_MW > 0 ) **THEN** BI_RRi **ELSEIF** ( BP_DIFF > 0 ) **THEN** UP_RRi **ELSEIF** ( BP_DIFF < 0 ) **THEN** DN_RRi **ELSE** ( UP_RRi + DN_RRi) / 2 **END IF**

###### 2. **Determine the Hourly Performance Factor (PERF_FCT*):**

The hourly PERF_FCT is a value no less than 0 and no greater than 1 that is determined by the following PERF_RATIO threshold levels:

**IF** MRD_FL* = 1 **THEN** PERF_FCT = 1 **ELSE IF** PERF_RATIO > 80% **THEN** PERF_FCT = 1 **ELSEIF** PERF_RATIO < 20% **THEN** PERF_FCT = 0 **ELSE** PERF_FCT = MAX (0, MIN (1, ( PERF_RATIO – 0.2 ) / ( 0.8 – 0.2 ) ) )

##### **D.8.4 Ramp Rate Factor (RR_FCT*)**

The Ramp Rate Factor (RR_FCT*) is calculated each hour to determine the eligible percentage of Hourly Real-Time Price-Volatility Make Whole Payment Amount (RT_PV_MWP_HR).  The RR_FCT is used to determine the ratio that the time-weighted Real-Time Ramp Rate (RT_TW_RR) deviates from the Day-Ahead Ramp Rate.  The RR_FCT can be a value no less than 0 or no greater than 1.  For more information regarding the hourly settlement calculations of RT_PV_MWP please see Market Settlements

Calculation Guide.

##### **D.8.4.1 Calculation Overview**

1. **Determine the Time-Weighted Sum (TW_SUM):** The Time-Weighted Sum (TW_SUM) is calculated only when a Resource provides a Real-Time Ramp Rate Curve, and it’s enabled for a given hour by determining the time is takes the Resource to ramp from the Real-Time Minimum Dispatch Limit (RT_MIN_DSP_RR) and the Real-Time Maximum Dispatch Limit (RT_MAX_DSP_RR) using the submitted ramp rate curve.

The following example using a RT_MIN_DSP_RR of 90 MW and a RT_MAX_DSP_RR of 150 MW with 0 RT_REG_MW and RT_REG_SS_MW for a given hour illustrates how TW_SUM is determined.

###### **Ramp Rate Curve Submitted Data**

|**Segment**|**MW**|**Up**<br>**Ramp**<br>**Rate**|**Down**<br>**Ramp**<br>**Rate**|**Bidirectional**<br>**Ramp Rate**|
|---|---|---|---|---|
|1|55|2|2|1|
|2|100|5|5|4|
|3|130|3|3|2|
|4|160|2|2|1|

###### **Time-Weighted between RT_MIN_DSP and RT_MAX_DSP**

|**Start**<br>**MW**|**End**<br>**MW**|**Ramp**<br>**Rate**|**Time**|
|---|---|---|---|
|90|100|5|2|
|100|130|3|10|
|130|150|2|10|

TW_SUM = 22.000

Calculation Notes:

   - If the RT_REG_MW > 0 and RT_REG_SS_MW > 0 in any Dispatch Interval within the market hour, then the ramp rate used to determine the time-weighted sum is the average of the Up, Down, and Bidirectional ramp rates.

   - If the RT_MIN_DSP_RR is less than the MW of the first segment of the Ramp Rate curve, then the Ramp Rate of the first segment will be used from the RT_MIN_DSP_RR up to the  next segment MW.

   - If the RT_MAX_DSP_RR is greater than the MW of the last segment of the Ramp Rate curve, then the Ramp Rate of the last segment will be used from the start MW of the last segment up to the RT_MAX_DSP_RR.

2. **Determine the Time Weighted Real Time Ramp Rate (RT_TW_RR):** The Time-Weighted Real Time Ramp Rate (RT_TW_RR) is determined by the enabled flag of the submitted Ramp Rate curve. If enabled, RT_TW_RR is calculated as the difference between the RT_MAX_DSP_RR and the hourly RT_MIN_DSP_RR divided by the calculated time to ramp from RT_MIN_DSP_RR and RT_MAX_DSP_RR. If disabled, RT_TW_RR is calculated using the hourly Bi-Directional Ramp Rate, Up Ramp Rate and Down Ramp Rate.

**IF** RT_MIN_DSP_RR = RT_MAX_DSP_RR **THEN** 0

**ELSEIF** RR_CURVE_EN = 1 AND RR_OVRDE = 0 **THEN** ( RT_MAX_DSP_RR – RT_MIN_DSP_RR ) / TW_SUM

<!-- Start of picture text -->
ELSEIF  ( RT_REG_MW > 0 and RT_REG_SS_MW > 0 in the market hour )  THEN<br>n n n<br>       ( ( BI_RRi / n ) + ( DN_RRi / n ) + ( UP_RRi / n ) ) / 3<br>i = 1 i = 1 i = 1<br><!-- End of picture text -->

###### **ELSE**

<!-- Start of picture text -->
n n<br>        ( DN_RRi / n ) + ( UP_RRi / n ) ) / 2<br>i = 1 i = 1<br><!-- End of picture text -->

**END IF**

###### Where:

n is the number of committed intervals within the hour.

RR_CURVE_EN is Ramp Rate Curve Enable.  This value is set to 1 if the Ramp Rate Curve is enable in the RT Offer.  Otherwise the value is set to 0.

RR_OVRDE is Ramp Rate Override.  This value is set to 1 if there is a ramp rate override in place for 4 or more consecutive  intervals.  Otherwise the value is set to 0.

3. **Determine the Ramp Rate Factor (RR_FCT*):** RR_FCT is calculated using the TimeWeighted Ramp Rate and the Day Ahead Ramp Rate.

**IF** MRD_FL* = 1 **THEN**

RR_FCT = 1

**ELSE** RR_FCT = MIN ( MAX  ( RT_TW_RR / DA_RR, 0 ), 1 )

##### **D.8.5 Manual Re-Dispatch Basepoint (MRD_BP*)**

When a Resource is Manually Re-Dispatched, the Manual Re-Dispatch Flag (MRD_FL*) will be set to “1” for the Manual Re-Dispatch period. The MRD_BPi will be used to calculate RTORSGP and/or DAMAP until the MRD_BPi reaches the Disptatch Target for Energy (BPi) or the end of Manual Re-Dispatch period, whichever condition occurs first. When the prior interval is within an hour where the MRD_FL = 0, the calculation below will use BP(i-1) in place of MRD_BP(i-1).

**WHILE** MRD_FL* = 1

**IF** BPi > MRD_BP(i-1) + ( 5 * UP_RRi )

**THEN** MRD_BPi = MRD_BP(i-1) + ( 5 * UP_RRi )

**ELSE IF** BPi < MRD_BP(i-1) - ( 5 * DN_RRi )

**THEN** MRD_BPi = MRD_BP(i-1) - ( 5 * DN_RRi )

**ELSE** MRD_BPi = BPi

**END IF END**

### **D.9** Regulating Mileage Payment and Measurement

Regulation Mileage is the amount of up and down movement from a Resource in response to Regulation Deployment. This section will provide the formulations for how Regulation Mileage is paid and how it is measured both for payment and for performance.

##### **D.9.1 Dispatch Interval Stepped Contingency Reserve Deployment Volume (CRD_DPL_VOL**)**

The Contingency Reserve Deployment Volume (CRD_DPL_VOL) is the average of the 4-second Stepped Contingency Reserve Deployment instruction in a given Dispatch Interval. It is used to calculate the Instructed Energy Mileage. The default value is zero.

_n_ CRD_DPL_VOLi =  ( CRD_DPL_VOLj ) × 1 / n _j_ = _1_

Where:

n = the number of 4-second intervals in a given Dispatch Interval

- j = the given 4-second interval

i = the given Dispatch Interval

##### **D.9.2 Dispatch Interval Begin Control Mode (CMODE**)**

The Dispatch Interval Begin Control Mode is the Control Mode at the beginning of each Dispatch Interval for a Resource derived from the 1-minute ICCP samples. If it does not exist, it is replaced with the next available sample within the Dispatch Interval, otherwise, a default value of 2 is used. This value is used in the determination of the Failure Mileage Performance Test Flag (FMPTF).

##### **D.9.3 ICCP Delay**

In order to account for the delay between the time that MISO sends out an ICCP signal and the time that MISO sees the movement from a Resource in response to the ICCP signal, certain Regulating Mileage calculations need to account for the delay by using a time offset.

When MISO sends out an ICCP signal, there will be an amount of time before the sampled TEL_VOL would reflect the ICCP signal. This delay could differ by LBA, Resource, or Day, but should be relatively constant for each Resource for each Operating Day. The time offset, or ICCP Delay, will be applied to those calculations that use the TEL_VOL, specifically the calculation of Desired Mileage (DESIRED_MIL) and Actual Mileage (ACT_MIL).

In order to determine the appropriate ICCP Delay for each Resource for each Operating Day, MISO will compare the difference between the DESIRED_MIL and ACT_MIL using 3 different ICCP Delay values of 4 seconds, 8 seconds, 16 seconds and 24 seconds.

<!-- Start of picture text -->
d<br>DESIRED_ACT_MIL_DIFFd(∆) =  ABS  ( DESIRED_MILi(∆) – ACT_MILi(∆) )<br>i = 1<br><!-- End of picture text -->

###### Where:

i = the given Dispatch Interval in the Operating Day d = the given Operating Day

∆ = the given ICCP Delay

The ICCP Delay value that results in the minimum difference between the DESIRED_MIL and ACT_MIL for a given Operating Day will be used in the calculation of the DESIRED_MIL and ACT_MIL for use in all subsequent calculations.

ICCP_DELAYd = **MIN** ( DESIRED_ACT_MIL_DIFFd(4), DESIRED_ACT_MIL_DIFFd(8), DESIRED_ACT_MIL_DIFFd(16), DESIRED_ACT_MIL_DIFFd(24) )

Where:

d = the given Operating Day

4, 8, 16, 24 = the given ICCP Delay (in seconds)

##### **D.9.4 Dispatch Interval Desired Mileage (DESIRED_MIL**)**

The DESIRED_MIL** is the amount of mileage a Resource is expected to provide in each Dispatch Interval in response to the Setpoint. DESIRED_MIL** is only calculated in those Dispatch Intervals that a Resource is committed to provide Regulation Reserve, as determined by the Mileage Qualify Flag (MQF**).

The Desired Setpoint (DESIRED_SP) is set equal to the TEL_VOL of the Resource at the beginning of each Dispatch Interval. This provides the Resource with an opportunity to provide the requested amount of mileage in each Dispatch Interval, regardless of how well the Resource had followed its setpoint in the prior Dispatch Interval.

Because the DESIRED_SP is set equal to the TEL_VOL for the first 4-second interval in the Dispatch Interval, the DESIRED_MIL calculation will considered the ICCP Delay by adjusting the TEL_VOL by the ICCP Delay. Please refer to the ‘ICCP Delay’ section of this document for more information.

The DESIRED_MIL is calculated as:

**IF** MQFi = “Y” **THEN**

**IF** _no ICCP data exits for more than ½ of a given Dispatch Interval_ **THEN** DESIRED_MILi = 5 x MIN ( RT_BI_RRi , (0.5 x (RT_REG_MAXi-RT_REG_MINi) x 60/4) )

**ELSEIF** j = _the first 4-second interval in the Dispatch Interval_ **THEN** DESIRED_SPj = TEL_VOLj+∆

**ELSEIF** STEPPED_SPj+1 >= DESIRED_SPj **THEN**

DESIRED_SPj+1 = **MIN** ( DESIRED_SPj + 4 × RT_BI_RRi / 60, STEPPED_SPj+1 )

###### **ELSE**

DESIRED_SPj+1 = **MAX** ( DESIRED_SPj – 4 × RT_BI_RRi / 60, STEPPED_SPj+1 )

**END IF END IF**

Where:

j = the given 4-second interval

j + 1 = the next 4-second interval

∆ = the ICCP Delay

i = the given Dispatch Interval

If the 4-second STEPPED_SPj or/and DESIRED_SPj is missing, replace it with the corresponding TEL_VOLj, otherwise, use a default zero.

The DESIRED_MIL i is equal to the sum of the net positive value of the difference between the DESIRED_SPj in the next 4-second interval minus the DESIRED_SPj in the current 4- second interval for all 4-second intervals in a given Dispatch Interval.

_n_ DESIRED_MILi =  **ABS** ( DESIRED_SPj+1 – DESIRED_SPj ) _j_ = _1_

Where:

n = the number of 4-second intervals is a given Dispatch Interval

j = the given 4-second interval

##### **D.9.5 Dispatch Interval Instructed Total Mileage (INST_TOT_MIL**)**

The Dispatch Interval Instructed Total Mileage is total amount of up and down movement from a Resource in a given Dispatch Interval calculated as:

**IF** MQF = “Y” **THEN**

**IF** _no ICCP data exits for more than ½ of a given Dispatch Interval_ **THEN** INST_TOT_MIL = DESIRED_MILi

**ELSE**

_n_ INST_TOT_MILi = **ABS** ( RAMPED_SPj+1 – RAMPED_SPj ) _j_ = _1_

###### **END IF**

###### **END IF**

###### Where:

j = the given 4-second interval

i = the given Dispatch Interval

n = the number of available 4-second RAMPED_SP values in the Dispatch Interval If an adjacent 4-scond RAMPED_SPj value is missing, then it is replaced with the corresponding TEL_VOLj.

##### **D.9.5.1 Dispatch Interval Instructed Energy Mileage (INST_ENG_MIL**)**

The Dispatch Interval Instructed Energy Mileage is equal to the amount of up and down movement by a Resource in response to the Resource’s Dispatch Target for Energy (i.e., Basepoint) or a Contingency Reserve Deployment, calculated as:

**IF** MQF = “Y” **THEN**

**IF** _no ICCP data exits for more than ½ of a given Dispatch Interval_ **THEN** INST_ENG_MIL = ABS (Ei – E0 ) **ELSEIF** E1 >= S0 **THEN IF** S0 > E0 THEN EXP_ENG_MIL = Ei – S0 **ELSE** EXP_ENG_MIL = **MAX** ( E1– E0, 0 ) **END IF** INST_ENG_MIL = **MIN** ( EXP_ENG_MIL, MAX [ RAMPED_SPj in i ] – S0 ) **ELSE IF** E0 > S0 **THEN** EXP_ENG_MIL =S0 – E1 **ELSE** EXP_ENG_MIL = **MAX** ( E0 – E1, 0 ) **END IF** INST_ENG_MIL = **MIN** ( EXP_ENG_MIL, S0 –MIN [ RAMPED_SPj in i ] ) **END IF**

**END IF**

Where:

E0 = BP + CRD_DPL_VOL for the previous Dispatch Interval E1 = BP + CRD_DPL_VOL for the current Dispatch Interval S0 = the RAMPED_SP at the end of previous Dispatch Interval or, if missing, TEL_VOL

EXP_ENG_MIL = the expected energy mileage for the current Dispatch Interval i = the given Dispatch Interval

j = the given 4-seoncd interval

##### **D.9.6 Dispatch Interval Instructed Regulating Mileage (INST_REG_MIL)**

The Dispatch Interval Instructed Regulating Mileage is the amount of up and down movement from a Resource in response to Regulation Deployment, calculated as the difference between the Instructed Total Mileage and the Instructed Energy Mileage.

INST_REG_MILi = **MAX** ( INST_TOT_MILi – INST_ENG_MILi, 0 )

##### **D.9.7 Dispatch Interval Actual Mileage (ACT_MIL**)**

The Dispatch Interval Actual Mileage (ACT_MIL) is the accumulation of the MW movement toward the Stepped Setpoint in a given Dispatch Interval. The MW movement toward the Stepped Setpoint is positive mileage and the MW movement away from the Stepped Setpoint is negative mileage. This value is used to determine the Failure Mileage Performance Test Flag (FMPTF**).

The ACT_MIL calculation will consider the ICCP Delay by adjusting each TEL_VOL value by the ICCP Delay. Please refer to the ‘ICCP Delay’ section of this document for more information.

The ACT_MIL is calculated as:

**IF** MQF = “Y” **THEN**

**IF** _no ICCP data exits for more than ½ of a given Dispatch Interval_ **THEN** ACT_MILi = DESIRED_MILi

**ELSEIF** STEPPED_SPj+1 >= TEL_VOLj+∆ **AND** STEPPED_SPj+1 >= TEL_VOL(j+1)+∆ **THEN** ACT_MILi = ACT_MILi + TEL_VOLj+1+∆ – TEL_VOLj+∆

**ELSEIF** STEPPED_SPj +1 < TEL_VOLj+∆ **AND** STEPPED_SPj +1 < TEL_VOL(j+1)+∆ **THEN** ACT_MILi = ACT_MILi + TEL_VOLj+∆ – TEL_VOL(j+1)+∆

**ELSEIF** STEPPED_SPj +1 >= TEL_VOLj+∆ **AND** STEPPED_SPj +1 < TEL_VOL(j+1)+∆ **THEN** ACT_MILi = ACT_MILi+ (STEPPED_SPj +1 – TEL_VOLj+∆) –

(TEL_VOL(j+1)+∆ - STEPPED_SPj +1)

**ELSE**

ACT_MILi = ACT_MILi+ ( TEL_VOLj+∆ – STEPPED_SPj +1 ) –

( STEPPED_SPj +1 – TEL_VOL(j+1)+∆ )

###### **END IF**

**END IF**

Where:

i = the given Dispatch Interval

j = the given 4-seoncd interval j + 1 = the next 4-second interval

∆ = the given ICCP Delay

##### **D.9.8 Dispatch Interval Failure Mileage Performance Test Flag (FMPTF**) and Follow Percent (FOLLOW_PER**)**

The Dispatch Interval FMPTF is the determination of whether or not a Resource has adequately responded to its Setpoint Instruction. The FOLLOW_PER is the measurement of what percentage a Resource has followed its Setpoint Instruction.

**IF** MQF = “Y” **THEN**

**IF** { ACT_MILi > [ 70% × DESIRED_MILi ] } **OR**

{ ACT_MILi > [ DESIRED_MILi – MIL_TOL ] } **THEN** FMPTF = 0 **AND** FOLLOW_PER = 1

###### **ELSE**

FMPTF = 1

**IF** DESIRED_MIL >= 0.01 **AND** ACT_MIL > 0 **THEN** FOLLOW_PER = **MAX** { **MIN** ( ACT_MIL / DESIRED_MIL , 1), 0 } **ELSE** FOLLOW_PER = 0

###### **END IF**

###### **END IF**

###### **ELSE**

FMPTF = 0 FOLLOW_PER = 0

###### **END IF**

Where:

MIL_TOL = **MIN** {1.5 × RT_BI_RR, MAX ( 4MW, 1% x AVG_BP ) }

##### **D.9.9 Hourly Failure Mileage Performance Test Flag (FMPTF*)**

The hourly FMPTF is determined from the Dispatch Interval FMPTF** and Dispatch Target for Regulating Reserve.

**IF** 4 or more consecutive Dispatch Interval FMPTF = 1 **AND** RT_SET_REG_MW0 > 0 **THEN** FMPTF = 1

###### **ELSE**

FMPTF = 0

**END IF**

Where: RT_SET_REG_MW0 = the RT_SET_REG_MW in the first Dispatch Interval of the Dispatch Intervals in question

##### **D.9.10 Dispatch Interval Target Regulating Mileage (TARGET_REG_MIL)**

The Dispatch Interval Target Regulating Mileage (TARGET_REG_MIL) is the Instructed Regulating Mileage adjusted to reflect the TEL_VOL at the beginning of a Dispatch Interval, calculated as:

**IF** MQF = “Y” **THEN**

**IF** RT_SET_REG_MW > 0 **THEN** TARGET_REG_MIL = **MIN** ( INST_REG_MIL, DESIRED_MIL )

**ELSE**

TARGET_REG_MIL = 0 **END IF**

**END IF**

##### **D.9.11 Market-Wide Regulating Mileage Deploy Ratio (REG_MIL_DPL_RATIO)**

The Market-wide Regulating Mileage Deployment Ratio (REG_MIL_DPL_RATIO) is the ratio of the Target Regulating Mileage and the Real-Time cleared Regulating Reserve.

The REG_MIL_DPL_RATIO is studied each month for the upcoming month to reflect changes in actual regulating deployment. The study will use data from the 15th day of the previous month to the 15th day of the current month to calculate the Market-wide REG_MIL_DPL_RATIO that is effective starting the first day of the upcoming month for calculation of Additional Regulating Mileage and Undeployed Regulating Mileage volumes.

This Ratio shall be published on MISO website and notification shall be sent to Market Participants when it is ready.

REG_MIL_DPL_RATIO is equal to the average of the ratio between the Target Regulating Mileage (TARGET_REG_MILi) in a Dispatch Interval and the Real-Time Regulating Reserve (RT_SET_REG_MWi) in that Dispatch Interval for all Resources for all Dispatch Intervals with non-zero Real-Time Regulating Reserves.

_n_ REG_MIL_DPL_RATIO* = (1/n) × [ (TAGRET_REG_MILi/RT_SET_REG_MW**i)] _i_ = 1

Where:

i = the given Dispatch Interval

n = the number of Dispatch Intervals having RT_SET_REG_MW**i greater than zero (0) for a given month

##### **D.9.12 Additional Regulating Mileage (ADD_REG_MIL_VOL)**

The Dispatch Interval Additional Regulating Mileage (ADD_REG_MIL_VOL) is the Target Regulating Mileage above the Real Time Regulation Reserve (RT_SET_REG_MW**) adjusted by the Regulating Mileage Deploy Ratio (REG_MIL_DPL_RATIO).

**IF** MQF = “Y” **THEN**

ADD_REG_MIL_VOLi = **MAX** (TARGET_REG_MIL – RT_SET_REG_MW** × REG_MIL_DPL_RATIO, 0 )

###### **END IF**

Where:

i = the given Dispatch Interval

##### **D.9.13 Self Schedule Regulating Reserve substituted for Spinning Reserve (REG_SPIN_SS_MW)**

The Self Schedule Regulating Reserve substituted for Spinning Reserve (REG_SPIN_SS_MW) is the amount of Regulating Reserve that was substituted for Spinning Reserve that is considered self scheduled.

REG_SPIN_SS_MW = **MIN** [ REG_SPIN_MW, **MAX** ( REG_SS_MW – RT_SET_REG_MW, 0 ) ]

Where:

REG_SS_MW = the corresponding Day Ahead or Real-Time Self Schedule for Regulating Reserve

REG_SPIN_MW = the Regulating Reserve substituted for Spinning Reserve MW RT_SET_REG_MW = the corresponding Day Ahead or Real Time Regulation Reserve MW

##### **D.9.14 Hourly Undeployed Regulating Mileage Volume (REG_MIL_UNDP_VOL*)**

The Hourly Undeployed Regulating Mileage Volume (REG_MIL_UNDP_VOL) is equal to the sum of the Dispatch Interval Regulating Mileage Undeployed Volumes (REG_MIL_UNDP_VOLi). The REG_MIL_UDPL_VOLi is the positive difference between 1) the product of Real-Time Regulating Reserve Volume (RT_SET_REG_MWi) and Regulating Mileage Deploy Ratio (REG_MIL_DPL_RATIO), and 2) the Target Regulating Mileage (TARGET_REG_MILi) for any Dispatch Interval where the Mileage Qualify Flag is true.

###### **IF** MQF = “Y” **THEN**

REG_MIL_UNDP_VOLi = **MAX** (RT_SET_REG_MWi × REG_MIL_DPL_RATIO – TARGET_REG_MILi, 0)

###### **END IF**

Where:

i = the given Dispatch Interval

The hourly Regulating Mileage Undeployed Volume (REG_MIL_UNDP_VOL *) is sum of the Dispatch Interval Regulating Mileage Undeployed Volumes.

12 REG_MIL_UNDP_VOL =  REG_MIL_UNDP_VOLi _i_ = 1

Where:

i = the given Dispatch Interval

##### **D.9.15 Real Time Hourly Undeployed Regulating Mileage Amount (REG_MIL_UNDP_AMT*)**

The Regulating Mileage Undeployed Amount is a charge to a Regulating qualified Resource based on Regulating Mileage Marginal Clearing Price (RT_REG_MIL_MCP).

<!-- Start of picture text -->
n<br>REG_MIL_UNDP_AMT =  ( RT_REG_MIL_MCPi × REG_MIL_UNDP_VOLi )<br>i = 1<br><!-- End of picture text -->

Where:

i = the given Dispatch Interval

n = the number of Dispatch Intervals in the Hour

##### **D.9.16 Mileage Charge Amount (MIL_CHARGE_AMT*)**

The Mileage Charge Amount (MIL_CHARGE_AMT) is the dollar amount charged to a Regulating qualified Resource that fails the Mileage Performance Test. The Dispatch Interval Mileage Charge Amount (MIL_CHARGE_AMTi) is calculated as:

**IF** FMPTFi = 1 **THEN**

MIL_CHARGE_AMT =

RT_REG_MIL_MCP × ADD_REG_MIL_VOL × ( 1 - FOLLOW_PER )

###### **END IF**

The Hourly Mileage Charge Amount (MIL_CHARGE_AMT*) is the sum of the Dispatch Interval Mileage Charge Amounts (MIL_CHARGE_AMTi) for all the Dispatch Intervals in an Hour.

<!-- Start of picture text -->
12<br><!-- End of picture text -->

<!-- Start of picture text -->
MIL_CHARGE_AMT =   MIL_CHARGE_AMTi<br>i = 1<br><!-- End of picture text -->

##### **D.9.17 Real Time Regulating Mileage Total Make Whole Payment (RT_MIL_TOT_MWP)**

This Real-Time Regulating Mileage Total Make Whole Payment (RT_MIL_TOT_MWP) ensures that Resource with undeployed Regulating Mileage are kept whole to their offer costs when they charge the Regulating Mileage MCP for undeployed Regulating Mileage. Day Ahead and Real Time costs, revenues and margins are evaluated independently and then summed to determine the RT_MIL_TOT_MWP.

##### **D.9.17.1 Calculated the Day Ahead Undeployed Mileage (DA_UNDP_MIL_VOL) and Real-Time Undeployed Mileage (RT_UNDP_MIL_VOL)**

The first step in calculating the RT_MIL_TOT_MWP is to determine the amount of undeployed Regulating Mileage associated with the Day Ahead Market (DA_UNDP_MIL_VOL) and the Real Time Market (RT_UNDP_MIL_VOL). This determination is calculated as:

DA_UNDP_MIL_VOLi =

**MIN** { **MAX** ( DA_SET_REG_VOL – DA_REG_SS_VOL , 0 ) , DA_UNDP_MIL_NOSS_VOLi}

RT_UNDP_MIL_VOLi =

**MIN** { **MAX** [ RT_SET_REG_VOLi – REG_SS_VOL , 0 ] ,

[ REG_MIL_UNDP_VOLi – DA_UNDP_MIL_NOSS_VOLi ] }

Where:

DA_UNDP_MIL_NOSS_VOLi =

**MAX** { REG_MIL_UNDP_VOLi – **MAX** ( RT_SET_REG_VOLi – DA_SET_REG_VOL , 0 ) , 0 } i = the given Dispatch Interval

**D.9.17.2 Calculate the Day Ahead Potential Make Whole Payment (DA_MIL_POT_MWP*)**

The Hourly Day Ahead Potential Make Whole Payment (DA_MIL_POT_MWP) is equal to the sum of the Dispatch Interval difference between the Regulating Mileage MCP and Regulating Mileage Offer times the Day Ahead Undeployed Mileage, calculated as:

DA_MIL_POT_MWP =

12  MAX [ { ( RT_REG_MIL_MCPi – MIL_OF ) × DA_UNDP_MIL_VOLi }, 0 ] _i_ = 1

Where:

i = the given Dispatch Interval

##### **D.9.17.3 Calculate the Day Ahead Unused Net Positive Margin (DA_UNUSED_MARGIN*)**

The Hourly Day Ahead Net Positive Margin is equal to the sum of the net positive margin a Resource receives for Energy and Operating Reserves in any Dispatch Interval with Day Ahead Undeployed Mileage, calculated as:

**IF** DA_UNDP_MIL_VOLi > 0 **THEN**

DA_UNUSED_MARGINi =

**MAX** { [ ( DA_SCHD × DA_LMP ) + ( DA_AS_VOL × DA_AS_MCP ) ] –

𝐷𝐴_𝑆𝐶𝐻𝐷 [ ∫0 𝐷𝐴_𝑂𝑓𝑓𝑒𝑟_𝐶𝑢𝑟𝑣𝑒 ] + ( DA_AS_VOL × DA_AS_AVOF ) + NL_COST + SU_COST ] , 0 } / 12

###### **ELSE**

DA_UNUSED_MARGINi = 0

**END IF**

<!-- Start of picture text -->
12<br>DA_UNUSED_MARGIN =  DA_UNUSED_MARGINi<br>i = 1<br><!-- End of picture text -->

Where:

i = the given Dispatch Interval

NL_COST = the Hourly No Load Cost for Resources with a DA_RSG_ELIGIBILITY = 1 SU_COST = the Hourly pro-rated Start Up Cost for Resources with a DA_RSG_ELIGIBILITY = 1

_* Note: The Commitment Period Start Up Costs will be pro-rated to each Hour based on the number of hours in the Commitment Period_

##### **D.9.17.4 Calculate the Day Ahead Mileage Make Whole Payment (DA_MIL_MWP)**

The Hourly Day Ahead Mileage Make Whole Payment (DA_MIL_MWP) is equal to the net positive difference between the Day Ahead Mileage Potential Make Whole Payment (DA_MIL_POT_MWP) and the Day Ahead Net Positive Margin (DA_UNUSED_MARGIN).

DA_MIL_MWP = **MAX** ( DA_MIL_POT_MWP – DA_UNUSED_MARGIN , 0 )

##### **D.9.17.5 Calculate the Real Time Potential Make Whole Payment (RT_MIL_POT_MWP*)**

The Hourly Real Time Potential Make Whole Payment (RT_MIL_POT_MWP) is equal to the sum of the Dispatch Interval difference between the Regulating Mileage MCP and Regulating Mileage Offer times the Real Time Undeployed Mileage, calculated as:

RT_MIL_POT_MWP =

12  MAX [ { ( RT_REG_MIL_MCPi – MIL_OF ) × RT_UNDP_MIL_VOLi }, 0 ] _i_ = 1

##### **D.9.17.6 Calculate the Real Time Net Positive Margin (RT_UNUSED_MARGIN*)**

The Hourly Real Time Net Positive Margin is equal to the sum of the net positive margin a Resource receives for the Real Time imbalance of Energy and Operating Reserves in any Dispatch Interval with Real Time Undeployed Mileage, calculated as:

**IF** RT_UNDP_MIL_VOLi > 0 **THEN**

RT_UNUSED_MARGINi =

( **MAX** { [ ( NXE – DA_SCHD ) × RT_LMP_EN ] + ( ( RT_AS_VOL – DA_AS_VOL ) × 𝑁𝑋𝐸 RT_AS_MCP ) } – [ ∫𝐷𝐴_𝑆𝐶𝐻𝐷 𝑅𝑇_𝑂𝑓𝑓𝑒𝑟_𝐶𝑢𝑟𝑣𝑒 + ( ( RT_AS_VOL – DA_AS_VOL ) × RTN_AS_AVOF ) + NL_COST + SU COST ] , 0 } / 12 )

**ELSE**

RT_UNUSED_MARGINi = 0

**END IF**

<!-- Start of picture text -->
12<br>RT_UNUSED_MARGIN =  RT_UNUSED_MARGINi<br>i = 1<br><!-- End of picture text -->

Where:

i = the given Dispatch Interval

NL_COST = the pro-rated No Load Cost for Resources with a RT_RSG_ELIGIBILITY = 1 SU_COST = the pro-rated Start Up Cost for Resources with a RT_RSG_ELIGIBILITY = 1

_* Note: The No Load Costs will be pro-rated based on the number of minutes the Resource is committed in the Hour. The Commitment Period Start Up Costs will be pro-rated to each hour_

_based on the number of hours in the Commitment Period, adjusted for partial Hour commitments._

##### **D.9.17.7 Calculate the Real Time Mileage Make Whole Payment (RT_MIL_MWP)**

The Hourly Real Time Mileage Make Whole Payment (RT_MIL_MWP) is equal to the net positive difference between the Real Time Mileage Potential Make Whole Payment (RT_MIL_POT_MWP) and the Real Time Net Positive Margin (RT_UNUSED_MARGIN).

RT_MIL_MWP = **MAX** ( RT_MIL_POT_MWP – RT_UNUSED_MARGIN , 0 )

##### **D.9.17.8 Calculate the Real Time Mileage Total Make Whole Payment (RT_MIL_TOT_MWP)**

The Hourly Real Time Mileage Total Make Whole Payment (RT_MIL_TOT_MWP) is equal to the sum of the Day Ahead Mileage Make Whole Payment (DA_MIL_MWP) and the Real Time Mileage Make Whole Payment (RT_MIL_MWP), calculated as:

RT_MIL_TOT_MWP = DA_MIL_MWP + RT_MIL_MWP

### **E. Special Topics**

### **E.1 Failure to Follow Dispatch Flag (FFDF*)**

The Failure to Follow Dispatch Flag (FFDF*) is an hourly flag which is set for any Resource that has Dispatch Interval Excessive Energy (EXEi) or Dispatch Interval Deficient Energy (DFEi) in four or more consecutive Dispatch Intervals in a given Hour, for resources other than DIRs. For DIRs, the FFDF* is set based on one Dispatch Interval in an Hour with either EXEi or DFEi. T. The flag is also set for Electric Storage Resources that have Dispatch Interval Excessive Withdrawal (EEWi) or Dispatch Interval Deficient withdrawal (DEWi), along with EXEi and DFEi in four or more consecutive Dispatch Intervals in a given Hour.

Market Interval Begin in Eastern Standard Time (MKT_INT_BEG_EST**) 00:00:00 (hh24:mi:ss) through MKT_INT_BEG_EST** 00:55:00 (hh24:mi:ss) are considered to be the Dispatch Intervals associated to Market Hour Ending 1. Dispatch Interval(s) in which the Excessive Energy Exemption Flag (EEEF*/**) is set to true will result in zero EXE*/’, DFE*/i , EEW*/i, or DEW*/i  and will be treated accordingly by the determination of the FFDF*.

### **E.2 Excessive Energy Exemption Flag (EEEF*/**) and Hourly Real Time RSG Distribution Exemption Flag (RSG_XMPT*)**

The EEEF*/** is set for all the Dispatch Intervals in the hour for the following reasons:

- If a Resource has an Intermittent classification

- Emergencies

- Test mode of a Resource

- Start-Up or Shut-Down mode of the Resource

- The hour when a Resource trips and goes Off-Line

- Market-wide exemption due to significant electric grid anomalies such as disturbances from major storms or blackouts, or when the availability of RT Resource instruction data is questionable,

- Manual Re-Dispatch

Please see document _RTO-OP-010 Generator Operator Communication with MISO_ , for more information.

When a Resource has the EEEF*/** set for the reasons listed above, it will result in the EEEF*/** being set to true for both the applicable Dispatch Intervals in the Hour, and at the hourly level.

The EEEF** is set for the affected Resource(s) / Dispatch Intervals for the following reason:

- A Contingency Reserve Deployment (CRD).

The Real Time RSG_XMPT* flag is set for the affected Resource(s) / Market Hours for the following reasons:

- Emergencies;

- Market-Wide exemption;

- Manual Re-Dispatch;

- A Contingency Reserve Deployment (CRD)

### **E.3 Common Bus Substitution**

For the purposes of calculating Dispatch Interval Excessive Energy (EXEi), Dispatch Interval Deficient Energy (DFEi), Dispatch Interval Excessive Withdrawal (EEWi) and Dispatch Interval Deficient withdrawal (DEWi), Excessive/Deficient Energy Deployment Charge (EDEDC*), and Contingency Reserve Deployment Failure Charge (RT_ASM_CRDFC*), all Resources owned by a specific Market Participant and located at the same electrical bus can be registered as a Common Bus. Common Buses will be registered as part of the Network Model update process. These Resources will not be aggregated for any other purpose, including, but not limited to, offering, commitment, clearing, dispatching, pricing, and instructing.

##### **E.3.1 Contingency Reserve Deployment Failure Charge (RT_ASM_CRDFC*)**

If one or more Resources at a Common Bus fails the RT_ASM_CRDFC* tests for a specific event, the output of all Resources deploying Spinning Reserve and/or Supplemental Reserve at the Common Bus for a specific event will be aggregated together and the test will be re-executed based on the aggregated values. If the aggregated Resources pass, all Resources associated to the applicable Common Bus shall pass. If the aggregated calculation at the Common Bus fails, then the pre-aggregation pass/fail status and, if applicable, calculated shortfalls and caps will apply.

##### **E.3.2 Excessive / Deficient Energy Calculation**

In a given Dispatch Interval, if one or more Resources at a Common Bus has EXEi, DFEi, EEWi or DEWi, the Excessive Energy Threshold (EXE_T) and Deficiency Energy Threshold (DFE_T) for all Resources associated to a given Common Bus with EEEF* set to false will be aggregated to determine the EXEi, DFEi, EEWi or DEWi based on the aggregate RES_LP_VOL. The Excessive Energy Threshold (EXE_T) and Deficiency Energy Threshold (DFE_T) for each Resource will be calculated by applying the logic defined in the “Excessive/NonExcessive/Deficient Energy” section of this document. If the aggregated Resource calculation at

the Common Bus has EXEi, DFEi, EEWi or DEWi for the Dispatch Interval, then the preaggregation EXEi, DFEi, EEWi and DEWi will apply.

##### **E.3.3 Excessive / Deficient Energy Deployment Charge (EDEDC*)**

The Hourly Failure to Follow Dispatch Flag (FFDF*) is set based on four or more consecutive Dispatch Intervals in an Hour with either EXEi or DFEi for resources other than DIRs and includes EEWi or DEWi for Electric Storage Resources. For DIRs, the Hourly Failure to Follow Dispatch Flag (FFDF*) is set based on one Dispatch Intervals in an Hour with either EXEi or DFEi. The EXEi,DFEi, EEWi and DEWi as calculated in the section above shall be used to determine the FFDF*. Therefore, should the Common Bus check yield EXEi equal to zero and DFEi equal to zero, and EEWi equal to zero and DEWi equal to zero for Electric Storage Resources,then EXEi and DFEi for every Resource, and EEWi and DEWi for Electric Storage Resources, associated to the Common Bus shall be equal to zero, and as such, the applicable Dispatch Interval does not count toward the appropriate Dispatch Interval check for any of the Resource associated to the Common Bus. Should the Common Bus check yield a non-zero EXEi and DFEi, or a non-zero EEWi and DEWi for Electric Storage Resources, the pre-aggregation EXEi, DFEi, EEWi and DEWi will apply, with the appropriate Dispatch Interval check determined for each individual Resource.

### **E.4 Expected Output**

The Expected Output (EO) is a calculated value that is an input into the determination of Contingency Reserve Deployment Compliance (CRDC). For a detailed overview of the determination of CRDC please see the BPM 002 Energy and Operating Reserve Markets BPM.

The EO is an input into two of the CRDC checks. The EO is set equal to the actual output of a given Resource at the start of a Contingency Reserve Deployment (CRD) event. The EO is then calculated every four seconds during the CRD event. The four second calculation of EO is as follows:

#### **E.4.1 Calculation Overview**

**IF** SP(t'') < EO(t') **THEN**

EO(t") = MAX { EO(t') - ((t" - t') / 60) × (ApplicableDownRampRate(t)) , SP(t'') } **ELSEIF** {SP(t'') > EO(t')} **THEN** EO(t") = MIN { EO(t') + ((t" - t') / 60) × (ApplicableUpRampRate(t)) , SP(t'')} **ELSE**

EO(t") = SP(t'')

**END IF**

Where: SP = AVG_SP + CRD

##### **E.4.2 Calculation Example**

The following is an example of how the EO is calculated during a CRD event for a given Resource.

###### **Beginning assumptions:**

- CRD event start time = 10:15:15

- CRD event stop time = 10:25:15

- The Resource has an up, down, and bi-directional ramp rate of 2 MW/Minute (reference as ‘RR’ in the following diagrams)

- During the CRD event the Resource is not cleared for Regulating Reserve and is therefore not deployed for Regulation

##### **E.4.2.1 Dispatch Interval begin 10:15**

###### **Assumptions:**

- At 10:15:15 the Resource actual output is 100 MW

- The Resource has 2 MW of CRD

- At 10:15:00 the BP is 97

- Therefore at 10:15:15, after applying the 2 MW of CRD, the SP = 99

- So, applying the logic above, the EO is as follows:

###### **Expected Output Calculation Example Dispatch Interval begin 10:15**

##### **E.4.2.2 Dispatch Interval begin 10:20**

###### **Assumptions:**

- The UDS issues a BP at 10:20:00 with a target time of 10:25:00 of 104

- Therefore the SP from 10:20:00 until 10:25:00 is 106 (104 + 2 MW of CRD)

- So, applying the logic above, the EO is as follows:

###### **Expected Output Calculation Example Dispatch Interval begin 10:20**

##### **E.4.2.3 Dispatch Interval begin 10:25**

###### **Assumptions:**

- The UDS issues a BP at 10:25:00 with a target time of 10:30:00 of 102

- Therefore the SP from 10:25:00 until 10:25:15 is 104 (102 + 2 MW of CRD)

So, applying the logic above, the EO is as follows:

###### **Expected Output Calculation Example Dispatch Interval begin 10:25**

##### **E.4.2.4 Expected Output Result and CRDC Impact**

Therefore the EO at the end of the CRD event is = 105.4667. The change in the EO across the CRD event is equal to 5.4667, which is calculated as the difference between the EO at the end of the event (105.4667) minus the EO at the beginning of the event (100).

### **E.5 Ramped Regulation Deployment (REG_DEPL**)**

Resources cleared for Regulating Reserve may be deployed for Regulation. A Resource can be deployed for Regulation in either an upward or downward direction by MISO in order to maintain frequency and reliable operations. Ramped Regulation Deployment (REG_DEPL**) is an input into the determination of the Excessive Energy Threshold (EXE_T) and Deficiency Energy Threshold (DFE_T), and is also an input into the calculation of the Net Regulation Adjustment Amount (RT_ASM_NRGA*).

Since Regulation signals are provided by MISO in a ‘stepped’ manner, it is necessary to calculate a Ramped Regulation Deployment value, so as to avoid undue charges for Resources that follow MISO signals.

##### **E.5.1 Calculation Overview**

The description below explains the way in which REG_DEPL** is calculated.

###### **REG_DEPL** Calculation and Variable Definition**

|UDS_DTP|The intended UDS deployment time interval for Regulating Reserve<br>(the expected value for this variable is 5 minutes)|
|---|---|
|REG_CLRi|The current Dispatch Interval cleared Regulating Reserve|
|REG_RDt|Ramped Regulation Deployment value|
|REG_RDt-1|Ramped Regulation Deployment value of the prior time interval’s<br>calculation|
|REG_TRD|Current Target Regulation Deployment|
|REG_CLRi-1|The previous Dispatch Interval cleared Regulation Reserve|
|RR|Ramp Rate used in the calculation of REG_RD|
|SCAN_RATE|Time interval duration between calculations. This value is currently set<br>to 4 seconds|

The logic and calculations below are calculated every four seconds. The resultant REG_RDt is then scanned every 3 seconds and averaged over each Dispatch Interval from HH:00:00 (not inclusive) to HH:05:00 (inclusive) to determine the Dispatch Interval REG_DEPL**.

The first step is to determine the Ramp Rate (RR) that will be used to calculate the REG_RD. For a given Resource the following logic is used to calculate the RR:

**IF** REG_CLRi < ABS( REG_RDt-1 ) **THEN**

RR = REG_CLRi-1 / UDS_DTP

###### **ELSE**

RR = REG_CLRi / UDS_DTP

###### **END IF**

Once the RR has been determined, the following logic is used to calculate REG_RD t: **IF** RR = 0 **THEN**

REG_RDt = 0

###### **ELSE**

**IF** REG_TRD > REG_RDt-1 **THEN**

REG_RDt = MIN { REG_TRD , [ REG_RDt - 1 + (SCAN_RATE × RR / 60) ] } **ELSEIF** REG_TRD < REG_RDt – 1 **THEN**

REG_RDt = MAX { REG_TRD , [ REG_RDt - 1 – (SCAN_RATE × RR / 60) ] } **ELSE**

REG_RDt = REG_RDt - 1

**END IF**

###### **END IF**

##### **E.5.2 Calculation Example**

The following is an example that depicts the REG_DEPL** calculation for a given Resource.

**E.5.2.1 Dispatch Interval begin 15:35**

###### **Assumptions:**

- The Resource has a REG_RDt of zero at the beginning of the Dispatch Interval

- The Resource clears zero MW of Regulating Reserve

- Therefore REG_RDt for the entire Dispatch Interval = 0 and the Dispatch Interval REG_DEPL** = 0

##### **E.5.2.2 Dispatch Interval begin 15:40**

###### **Assumptions:**

- The Resource has a REG_RDt of zero at the beginning of the Dispatch Interval

- The Resource clears 10 MW of Regulating Reserve for the Dispatch Interval

- The UDS_DTP is 5 (Minutes)

- The Resource has a REG_TRD of -2 MW for the first 3 minutes and a REG_TRD of +10 MW for the remaining 2 minutes of the Dispatch Interval.

So, applying the logic above, the RR for the Dispatch Interval is as follows:

**IF** 10 < 0 **THEN**

RR = 0 / 5

**ELSE** RR = 10 / 5

**END IF**

In this case, the **ELSE** clause applies so the RR = 2.

Now that the RR has been determined for the Dispatch Interval, we will calculate the REG_RDt:

###### **REG_DEPL** Calculation Example Dispatch Interval begin 15:40**

In this example, the REG_DEPL** for Dispatch Interval begin 15:40 is equal to -0.9316.

##### **E.5.2.3 Dispatch Interval begin 15:45**

###### **Assumptions:**

- The Resource has a REG_RDt of 2 at the beginning of the Dispatch Interval

- The Resource clears 0 MW of Regulating Reserve for the Dispatch Interval

- The UDS_DTP is 5 (Minutes)

- The Resource has a REG_TRD of 0 MW for the entire Dispatch Interval.

So, applying the logic above, the RR for the Dispatch Interval is as follows: **IF** 0 < 2 **THEN**

RR = 10 / 5

###### **ELSE**

RR = 0 / 5

###### **END IF**

In this case, the REG_CLRi < ABS( REG_RDt-1 ) so the RR = 2.

Now that the RR has been determined for the Dispatch Interval, we will calculate the REG_RDt:

###### **REG_DEPL**Calculation Example Dispatch Interval begin 15:45**

In this example, the REG_DEPL** for Dispatch Interval begin 15:45 is equal to 0.2133.

The following is a graphical representation of the REG_DEPL** over the 3 Dispatch Intervals addressed above:

###### **REG_DEPL** Calculation Example Graphical Representation of the 3 Dispatch Intervals**

### **E.6 Energy Management System (EMS) Data Sampling and Integration**

The POP samples and integrates a number of different data points from the EMS that are used as an input into different POP calculations. The sampled and integrated data points are:

###### **EMS Data Sample Frequency and Overview**

|**Value**|**Quality Codes**|**Scan Frequency**|
|---|---|---|
|Telemetry (IN)|YES|4 Seconds|
|EMS BP (OUT)|YES|10 Seconds|
|EMS State Estimator|NO|1 Minute|
|REG_DEPL**|NO|4 Seconds|

##### **E.6.1 Quality Codes**

The EMS State Estimator and Ramped Regulation Deployment (REG_DEPL**) do not have Quality Codes because they are calculated by the EMS. The EMS evaluates the different inputs into each calculation, including the quality of each input, and determines the best possible result. Therefore, there is no need to determine if these values are “GOOD” or “BAD”, they are simply sampled and integrated over each Resource / Dispatch Interval.

Telemetry and Dispatch Target for Energy both have Quality Codes associated to them. The Quality Codes are used to determine if a given Resource / Dispatch Interval value is “GOOD” or “BAD”. Each scan of these two data elements includes a timestamp, MW value, and four EMS quality codes (GOOD, REPLACED, GARBAGE, and SUSPECT). Scan-level data is associated to a given Dispatch Interval, such that if it’s greater than HH:00:00 and less than or equal to HH:05:00, it is associated to Market Interval Begin 00 for the given Hour (HH).

Of the four EMS quality codes, GOOD and REPLACED represent “GOOD” values and GARBAGE and SUSPECT represent “BAD” values. For a given scan of data, it is only possible to have one and only one of the four EMS quality codes set equal to true.

In order for a given Resource/Dispatch Interval to be considered “GOOD”, it must have at least 50% of the scans be either GOOD or REPLACED. In the event that at least 50% of the applicable scans are either GOOD or REPLACED, the MW values associated only to those scans with GOOD or REPLACED quality codes are integrated, and the Dispatch Interval is considered “GOOD”.

In the event that more than 50% of the applicable scans are either GARBAGE or SUSPECT, the Dispatch Interval is considered “BAD”, and therefore, the MW value is replaced using the Data Substitution Hierarchy, defined below.

The following is an example of the logic above:

###### **EMS Data Dispatch Interval Quality Code Determination and Integration**

##### **E.6.2 Data Substitution Hierarchy**

In the event that a given Resource / Dispatch Interval is “BAD” (which is also the case if it is missing), the “BAD” value is replaced with the next best value in the data substitution hierarchy for that data element. The following explains the data substitution hierarchy for each data element.

##### **E.6.2.1 Telemetry Volume (TEL_VOL**)**

**IF** Telemetry Quality = “GOOD” **THEN**

TEL_VOL = Telemetry

**ELSEIF** EMS State Estimator Quality = “GOOD” **THEN**

TEL_VOL = EMS State Estimator

###### **ELSE**

TEL_VOL = LMP State Estimator **END IF**

_Note: The LMP State Estimator is the State Estimator value as an input into the LMP Case for a given Dispatch Interval. This data is received from the DART system, not the EMS, and is therefore not discussed further in this section._

_In addition, since a DRR-I resource does not have EMS data available, the SCADA Basepoint Value is substituted by the Hourly Targeted Demand Reduction MW, and its Regulation Deployment MW is always assumed to be 0._

_For Combined Cycle (CC) aggregate Resources, since there is no EMS data available, both the BP and REG_DEPL** at the aggregate level is the sum of corresponding values of its CC child Resources._

##### **E.6.2.2 Basepoint (BP**)**

**IF** EMS BP Quality = “GOOD” **THEN**

BP = EMS BP

**ELSE**

BP = UDS BP

**END IF**

_Note: The UDS BP is the BP that cleared in the UDS in the DART. This data is received from the DART system, not the EMS, and is therefore not discussed further in this section._

_In the event that both the EMS BP and UDS BP are missing, the BP** is substituted with the prior interval EMS  BP** value. Furthermore, in the event that UDS cases are not being approved, the EMS BP and UDS BP will persist with the last approved case value until a new case is approved. While the BP** is sampled from the EMS and has a data substitution hierarchy, the concept of using the last GOOD BP** value and/or the persistence of the BP** in the event that values are missing or cases are not being approved, also applies to the cleared AS volumes; RT_AS_VOL._

### **E.7 Combined Cycle Resources**

Combined Cycle Resources require special logic associated to the calculations in this document. The following information details the special logic used in each applicable calculation contained in this document.

##### **E.7.1 Resource Load Profiled Volume**

The Resource Load Profiled Volume (RES_LP_VOL**) of a Combined Cycle (CC) aggregate Resource is calculated as the sum of the RES_LP_VOL** of the CC child Resources. The RES_LP_VOL** of the CC child Resources is calculated using the difference between the Alternate Total Energy (ATE) and Real-Time Metered Billable Volume (RT_BLL_MTR*) of the CC aggregate Resource. Each CC child Resource Dispatch Interval Telemetry Volume (TEL_VOL**) is adjusted based on a Normalized Weighting Factor (NWF) of the applicable CC child Resource TEL_VOL** compare to the sum of the CC child Resources TEL_VOL** for a given CC aggregate Resource multiplied by the difference between the ATE and RT_BLL_MTR* of the CC aggregate Resource.

### Post Operating Processor 5 Minute Calculation Guide MS-OP-031-r49 Effective Date: NOV-11-2026

##### **E.7.2 Real-Time Ancillary Service Volumes (RT_AS_VOL*) and Real-Time Ancillary Service Market Clearing Prices (RT_AS_MCP*)**

If a CC Resource is committed as a CC aggregate Resource, the Ancillary Service Cleared Megawatt Volume (RT_AS_MW**) of the CC aggregate Resource is used in settlement calculations. If the CC Resource is committed as a set of CC child Resources, the RT_AS_MW** of the CC aggregate Resource is equal to the sum of the CC child Resources’ cleared RT_AS_MW**.  In addition, the CC aggregate Resource Ancillary Services Market Clearing Price (RT_AS_MCP**) is used for settlement calculations. CC Resources can only be committed as either a CC aggregate Resource or set of CC child Resources in both the DA and RT Energy and Operating Reserve Market for a given Operating Day (OD).

##### **E.7.3 Hourly Net Regulation Adjustment Amount (RT_ASM_NRGA*)**

For a CC Resource committed as a CC aggregate Resource, the calculation of Hourly Net Regulation Adjustment Amount (RT_ASM_NRGA*) is the same as for all other Resources. For a CC Resource committed as a CC child Resource, all eligible CC child Resources will be evaluated based on the steps in the “Hourly Net Regulation Adjustment (RT_ASM_NRGA*)” of the “Calculations” section in this document , but using CC aggregate Resource RT_LMP_EN_INT**. The RT_ASM_NRGA* for the CC aggregate Resource is the sum of the eligible CC child Resources.

##### **E.7.4 Excessive/Non-Excessive/Deficient Energy**

For CC Resources, Dispatch Interval Excessive Energy (EXEi) and Dispatch Interval Deficient Energy (DFEi) are calculated at the CC aggregate Resource level. For a CC Resource committed as aggregate, the aggregate ramp rates will be used to determine EXE_Ti and DFE_Ti.  For a CC Resource committed as children, EXE_Ti and DFE_Ti will be calculated for each committed child node and then summed together to derive the aggregate thresholds.

##### **E.7.5 Excessive Energy Price (EXP*)**

For a CC Resource committed as a CC aggregate Resource, the calculation of the EXP* is the same as all other Resources. For CC Resources committed as a CC child Resource, the Offer@AVG_BP is determined for each committed CC child Resource. Then the Offer@AVG_BP of each committed CC child Resource is quantity-weighted by the AVG_BP** of each CC child Resource. Then the quantity-weighted Offer@AVG_BP is summed to determine the Offer@AVG_BP of the CC aggregate Resource. The EXPi of the CC aggregate Resource is equal to the lesser of the RT_LMP_EN_INT** of the CC aggregate Resource and the maximum of either the quantity weighted Offer@AVG_BP of the CC aggregate Resource or zero.

##### **E.7.6 Failure to Follow Dispatch Flag**

For a CC Resource, the Failure to Follow Dispatch (FFDF*) is first calculated at the aggregate level. Then both the CC aggregate and/or CC child Resources inherit the FFDF* of the CC aggregate Resource.

##### **E.7.7 Excessive Energy Exemption Flag**

For a CC Resource, an EEEF*/** at either the CC aggregate Resource or CC child Resource level will result in both the CC aggregate Resource and CC child Resource receiving EEEF*/** for the applicable Dispatch Intervals and/or Hours.

##### **E.7.8 Day-Ahead Revenue Sufficiency Guarantee Make Whole Payment (DA_RSG_MWP*)**

DA_RSG_MWP* is calculated the same for a CC aggregate Resource as any other Resource outlined in the “Day-Ahead and Real-Time Revenue Sufficiency Guarantee” section of this document. If a CC Resource is committed as a set of CC child Resources, then the Total Production Costs for the CC aggregate Resource is the sum of the Total Production Costs of all eligible CC child Resources plus the market value of all ineligible CC child Resources.

##### **E.7.9 Real-Time Revenue Sufficiency Guarantee Make Whole Payment (RT_RSG_MWP*)**

RT_RSG_MWP* is calculated the same for a CC aggregate Resource as any other Resource as outlined in the “Day-Ahead and Real-Time Revenue Sufficiency Guarantee” section of this document. If a CC Resource is committed as a set of CC child Resources, then the Total Production Costs for the CC aggregate Resource is the sum of the Total Production Costs of the eligible CC child Resources. The market value of an ineligible CC child Resources is not factored into the Total Production Costs of the CC aggregate Resource for RT_ASOF_MWP*. The summed Total Productions Costs of the eligible CC child Resources are evaluated against the market value of the CC aggregate Resource using the RT_RSG_ELIG_MWHi**. If the Total Production Costs are greater than the market value, then the CC aggregate Resource will receive a RT_ASOF_MWP*.

##### **E.7.10 Real-Time Offer Revenue Sufficiency Guarantee Payment (RTORSGP*)**

RTORSGP* is calculated the same for a CC aggregate Resource as any other Resource as outlined in the “Real-Time Offer Revenue Sufficiency Guarantee Payment (RTORSGP*)” section of this document. If a CC Resource is committed as a CC child Resource, then Energy Cost and Operating Reserve Cost for the CC aggregate Resource is the sum of Energy Cost and Operating Reserve Cost of the eligible CC child Resources. The market value of an ineligible CC child

Resource is not factored into the Energy Cost and Operating Reserve Cost of the CC aggregate Resource for RTORSGP*. The summed Energy Cost and Operating Reserve Cost of the eligible CC child Resources are evaluated against the market value of the CC aggregate Resource using the RT_ORSGP_ELIG_MWH** volume. If the Energy Cost and Operating Reserve Cost are greater than the market value, then the CC aggregate Resource will receive a RTORSGP*.

##### **E.7.11 Day-Ahead Margin Assurance Payment (DA_MAP*)**

DA_MAP* is calculated the same for a CC aggregate Resource as any other Resource as outlined in the “Day-Ahead Margin Assurance Payment (DA_MAP*)” section of this document. If a CC Resource is committed as a CC child Resource, then the contribution costs for the CC aggregate Resource is the sum of the contribution costs of the eligible CC child Resources.

##### **E.7.12 Performance and Ramp Rate Factor**

For a CC Resource committed as aggregate, the aggregate data will be used to determine PERF_FCT and RR_FCT.  For a CC Resource committed as children, the PERF_FCT and RR_FCT will be calculated for each committed child node.  The child node PERF_FCT and RR_FCT will then be averaged to derive the aggregate PERF_FCT and RR_FCT.

##### **E.7.13 Hourly Real Time Economic Minimum and Maximum Dispatch**

If a CC Resource is committed as a CC aggregate Resource, the calculation of the CC aggregate Resource RT Dispatch Interval Economic Minimum/Maximum dispatch is the same as all other Resources. If a CC Resource is committed as a CC Child Resource, the CC aggregate Resource RT Dispatch Interval Economic Minimum/Maximum dispatch are equal to the sum of the committed CC child Resources' corresponding results.

##### **E.7.14 Hourly Real Time Economic Minimum/Maximum Limit at Notification**

##### **Deadline**

If a CC Resource is committed as a CC aggregate Resource, the CC aggregate Resource NDL_ECON_MAX* and NDL_ECON_MIN* are set to its own values, respectively. If a CC Resource is committed as CC child Resource, the CC aggregate Resource NDL_ECON_MAX* and NDL_ECON_MIN* are calculated as the sum of committed children’s NDL_ECON_MAX* and NDL_ECON_MIN*, respectively.

### **E.8 Product Substitution**

Product substitution is a mechanism that allows the substitution of a given higher quality Ancillary Service (AS) product for a lower quality AS product in order to meet the Operating Reserve

requirements in a least cost manner for a given Interval (both Day-Ahead Hourly and Real-Time 5-minute). Product substitution happens in both the Day-Ahead and Real-Time Markets.

Regulating Reserve can be substituted for Spinning Reserve and/or Supplemental, and Spinning Reserve can be substituted for Supplemental. Pre-substitution values are referred to as “cleared” quantities while post-substitution values are referred to as “operation” quantities.

A difference between “cleared” and “operation” quantities represents an occurrence of Product Substitution. For instance, for a given Resource Interval, if the “cleared” Regulating Reserve is 10 MW, and the corresponding “operation” Regulating Reserve is 6 MW, then the 4 MW (10 – 6) of Regulating Reserve is substituted for Spinning Reserve and/or Supplemental Reserve. If the “cleared” Spinning Reserve is 5 MW, and the corresponding “operation” Spinning Reserve is 4 MW, then the 1 MW (5 – 4) of Spinning Reserve is substituted only for Supplemental Reserve.

In general, for a given Resource Interval, if the “operation” AS quantity is not equal to zero and the difference between the “cleared” and the corresponding “operation” quantities for either Regulating Reserve or Spinning Reserve is not equal to zero, product substitution occurred for that Resource Interval.

###### **1) Real Time Dispatch Interval Product Substitution (RT_PROD_SUBST_FL**)**

**IF** ( RT_REG_MW <> RT_SET_REG_MW ) OR

- ( RT_SPIN_MW <> RT_SET_SPIN_MW ) **THEN** RT_PROD_SUBST_FL = 1

###### **ELSE**

RT_PROD_SUBST_FL = 0

**END IF**

###### **2) Day-Ahead Hourly Product Substitution (DA_PROD_SUB_FL*)**

**IF** ( DA_REG_VOL <> DA_SET_REG_VOL ) OR

- ( DA_SPIN_VOL <> DA_SET_SPIN_VOL ) **THEN** DA_PROD_SUB_FL = 1

###### **ELSE**

DA_PROD_SUB_FL = 0

**END IF**

### **E.9** Area Under the Offer Curve (AUC)

<!-- Start of picture text -->
Throughout this document multiple calculations call for the calculation of the Area Under the<br>MWi .  Certain<br>Offer _ Curve<br>Offer Curve (AUC). AUC has a common calculation annotation of <br>0<br>MW _1 i MW _1 i MW _ 2 i<br>calculations contain the annotation of   Offer _ Curve which is equal to   Offer _ Curve –   Offer _ Curve .<br>MW _ 2 i 0 0<br><!-- End of picture text -->

This section will define the calculation of the AUC and provide an example of the calculation.

##### **E.9.1 Calculation Overview**

For an Offer Curve containing ‘n’ segments (SEGMENT) with an associated MW (BidMW) and PRICE (BidPRICE) for each SEGMENT and Use Bid Slope (UBS) of either 1 or 0, the AUC for a given MW is calculated as:

AUC = 0 **FOR** SEGMENT = 1 to SEGMENT = n **IF** SEGMENT = 1 **THEN** CurMW = BidMWn CurPRICE = BidPRICEn **IF** CurMW > MW **THEN** AUC = ( MW × CurPRICE ) **ELSE** AUC = ( CurMW × CurPRICE ) **END IF ELSE** LastPRICE = CurPRICE LastMW = CurMW CurMW = BidMWn CurPRICE = BidPRICEn **IF** LastMW <= MW **THEN IF** MW > CurMW **THEN** ThisMW = CurMW – LastMW **ELSE** ThisMW = MW – LastMW **END IF IF** UBS = 0 **THEN** ThisPRICE = CurPRICE **ELSE** ThisPRICE = { LastPRICE + [ LastPRICE + ( ThisMW × ( CurPRICE – LastPRICE ) / ( CurMW – LastMW ) ) ] } / 2 **END IF** AUC = AUCn-1 + ( ThisMW × ThisPRICE ) **END IF END IF LOOP**

**IF** MW > CurMW **THEN**

AUC = AUC∑LOOP + [ ( MW – CurMW ) × CurPRICE ] **END IF**

### **E.10 Intermittent Resources**

Intermittent Resources are not eligible for RT_RSG_MWP*, RTORSGP* or DA_MAP*. However, they are eligible for DA_RSG_MWP* should MISO commit the Resource. These Resources are not subject to Excessive/Deficient Energy Deployment Charge (EDEDC*) and will receive a setpoint equal to their output in the previous state estimator solution. Please see BPM 010 Network and Commercial Models BPM and BPM 002 Energy and Operating Reserve Markets BPM for additional information on Intermittent Resources.

### **E.11 Mitigation of Make Whole Payment Costs**

#### **E.11.1 Mitigation of RT_RSG_MWP and DA_RSG_MWP for Economic Commitment Periods**

DA_RSG_MWP* and RT_RSG_MWP* may be mitigated by Resource by Operating Day (OD) when Total Production Costs exceed the Independent Market Monitor's pre-determined reference tolerances. MISO employs an Independent Monitor to monitor and potentially mitigate RSG Total Production Costs. When the Independent Market Monitor takes action, the mitigated amounts appear on the Market Settlements statement. For more information on the Hourly Settlement Calculations of the Independent Market Monitor Make Whole Payment (IMM_MWP*), please see the Market Settlements Calculation Guide. For more information regarding mitigation as an input into the SCED, please see BPM 009 Market Monitoring and Mitigation.

<u><mark>The Hourly IMM Production Costs are calculated using the same methodology as described in Section D.8; however, the IMM-supplied Generation Offers will be substituted for the existing AsCommitted or As-Dispatched Offers in the calculation.</mark></u>

#### **E.11.2 Mitigation of RT_RSG_MWP and DA_RSG_MWP for Economic Minimum and Minimum Run Time**

In the event a Resource is mitigated due to Economic Minimum, and /or Minimum Run Time values, the following exception may apply:

- If a resource is mitigated for Economic Minimum values, the DA_IMM_RSG_MWH*, which is equal to the DA_ECO_MIN, is used to calculate Incremental Energy component of DA_IMM_RSG_EN_VAL for each eligible hour of a Day-Ahead Commitment Period. The RT_IMM_RSG_MWHi**, which is equal to RT_ECO_MIN, is

used to calculate Incremental Energy component of and RT_IMM_MKT_EN_VAL for each hour of a Real-Time Commitment Period.

- If a resource is mitigated for Minimum Run Time values, the DA_IMM_RSG_MWH*, which is equal to 0, is used to calculate Incremental Energy component of and DA_IMM_RSG_EN_VAL_TOTAL for each eligible hour of a Day-Ahead Commitment Period. The RT_IMM_RSG_MWH**, which is equal to 0, is used to calculate Incremental Energy component of RT_IMM_MKT_EN_VAL for a each eligible hour of Real-Time Commitment Period.

If both Economic Minimum, and Minimum Run Time values are mitigated, then Minimum Run Time logic takes precedence.

### **E.12 Impact of Self-Schedule Ancillary Services on the Make Whole Payment Calculations**

Day-Ahead Revenue Sufficiency Guarantee Make Whole Payment (DA_RSG_MWP*), Real-Time Revenue Sufficiency Guarantee Make Whole Payment (RT_RSG_MWP*), Real-Time Offer Revenue Sufficiency Guarantee Payment (RTORSGP*), and Day-Ahead Margin Assurance Payment (DA_MAP*) all employ special logic in determining the costs associated to each Ancillary Service (AS), in the event that a Resource Self-Schedules a given AS.

For DA_RSG_MWP*, only Day-Ahead Ancillary Services Volume (DA_AS_VOL*) greater than the Day-Ahead Ancillary Services Self-Schedule Volume (DA_AS_SS_VOL) for a given AS is multiplied by the Availability Offer of the given product to calculate the associated cost. In the event that a given DA_AS_VOL* is less than the DA_AS_SS_VOL, the MW input to the calculation of that product’s cost is equal to zero.

DA_AS_VOL = MAX ( DA_AS_VOL – DA_AS_SS_VOL , 0 )

For RT_RSG_MWP*, only Ancillary Service Cleared Megawatt Volume (RT_AS_MW**) greater than the Real-Time Ancillary Services Self-Schedule Volume (RT_AS_SS_VOL) for a given AS is multiplied by the Availability Offer of the given product to calculate the associated cost. In the event that a given RT_AS_MW** is less than the RT_AS_SS_VOL, the MW input to the calculation of that product’s cost is equal to zero.

RT_AS_MW = MAX ( RT_AS_MW – RT_AS_SS_VOL , 0 ).

For RTORSGP*, the Real-Time Ancillary Services Availability Cost (RT_AS_AC*), is calculated using the net positive RT_AS_MW** greater than the RT_AS_SS_VOL and DA_AS_VOL*.

_n_  { MAX [ RT_AS_MW – MAX ( RT_AS_SS_VOL, DA_AS_VOL ) , 0 ] × AS_AVOF } × 1/12 _i_ = _1_

For DA_MAP*, if the RT Ancillary Service Cleared MW Volume (RT_AS_MW**) for a given AS is less than the Adjusted Day-Ahead Schedule for Ancillary Services (ADJ_DA_ASi), the calculation of Dispatch Interval Day-Ahead Margin Assurance Payment Ancillary Services Contribution (DAMAP_AS_CONi(a)), is unchanged due to DA_AS_SS_VOL or RT_AS_SS_VOL.

If the RT_AS_MW** for a given AS is greater than or equal to ADJ_DA_ASi, the calculation of Dispatch Interval Day-Ahead Margin Assurance Payment Ancillary Services Contribution, (DAMAP_AS_CONi(b)), is calculated using only net positive RT_AS_MW** greater than the RT_AS_SS_VOL and ADJ_DA_ASi.

###### **DAMAP_AS_CONi(b.)=**

MAX { [ ( AS_ MW – ADJ_DA_ASi ) × RT_AS_MCP ] – [ MAX ( RT_AS_MW – MAX ( RT_AS_SS_VOL, ADJ_DA_ASi ) , 0 ) × AS_AVOF ] , 0 }

### **E.13 Rounding and Precision**

All of the calculations within this document use a common set of rules pertaining to the rounding and precision of the input variables, intermediate variables, and outputs of each calculations. Therefore, the following rules apply:

|**Variable Type**|**Rounding and Precision Logic**|
|---|---|
|Megawatts (MW) and Megawatt Hours (MWh)|Rounded to 3 decimal places|
|Dollars ($) and Dollars per a given variable ($/x)|Rounded to 2 decimal places|
|Factors and decimal multipliers (i.e. Normalized|Rounded to 8 decimal places|
|Weighting Factor (NWF))||

### **E.14 Emergency Demand Response Make Whole Payment**

The Emergency Demand Response (EDR) provisions are designed to encourage parties that have demand response capabilities to offer such capabilities for use by MISO during specified Emergency conditions. Such demand response capabilities include Market Participants that are able to either reduce Load during Emergency conditions (e.g., through existing demand response programs) or to operate back-up generation resources (also referred to as “behind-the-meter” generation) to the same effect. Market Participants with demand response capabilities are encouraged through compensation provisions in the EDR procedures to submit standing offers to either reduce Load or to increase generation during EEA2 or EEA3 events.

Once EDR Offers have been received, during an EEA2 or EEA3 event, MISO can issue an EDR Dispatch Instruction which will contain details regarding when the demand reduction will begin, the demand reduction amount, and necessary duration of the demand reduction. EDR Participants that reduce demand in response to an EDR Dispatch Instruction will be compensated the greater of RT_LMP_EN* or the EDR Offer Cost for the amount of verifiable demand reduction provided.

##### **E.14.1 Demand Reduction Data**

Market Participants provide the Demand Reduction to MISO either as part of the registration process or via the portal in the form of an XML file.

EDR Demand Reduction data is to be provided for all 24 hours of a day in which there is an EDR Dispatch Instruction. In the event that an EDR instruction spans multiple days, an EDR Demand Reduction file must be submitted for each Operating Day (OD) for which there exists an EDR Dispatch Instruction. If the EDR Demand Reduction data is not provided to MISO within 53 days of the EDR Dispatch Instruction OD, for a given EDR Dispatch Instruction, the EDR Make Whole Payment will be zero.

In order for an EDR to be eligible for an EDR Make Whole Payment, the EDR must have an EDR Dispatch Instruction and EDR Demand Reduction data for each Hour of the EDR Dispatch Instruction. The EDR Dispatch Instruction data is provided to Market Settlements from the RealTime Operations group within one week of the EEA2 or EEA3 event.

##### **E.14.2 EDR Make Whole Payment Settlement**

EDR Make Whole Payments are uplifted to the location in which the EEA2 or EEA3 event occurs. Therefore, the uplift of payments will either go to Load Ratio Share (LRS), or to the Load Commercial Pricing Nodes in the affected Area. Both the payment for EDR Make Whole Payments and the associated uplift will be reflected as RT_MISC*. EDR Make Whole Payments for a given OD will be summed for the OD, and provided in a one RT_MISC* charge. If an EDR Dispatch Instruction spans multiple days, the total EDR Make Whole Payment will be summed for all Hours of the EDR Dispatch Instruction and then equally allocated to each Hour of the EDR Dispatch Instruction duration, and then summed for each affected OD. An equal and opposite RT_MISC* will be created to uplift the EDR Make Whole Payments for the OD.

The RT_MISC* that result from EDR Make Whole Payments and the associated uplift will be initially calculated on the S55 Settlement Statement. Should an error be found in the calculation

of the EDR Make Whole Payment or uplift, the necessary adjustments to the RT_MISC* will be reflected on the S105 Settlement Statement.

### **E.15 Load Modifying Resources Penalty and Uplifted Allocation**

Load Modifying Resource (LMR) is classified as either a Demand Resource (DR) or Behind the Meter Generation (BTMG), and must be available for use during an Emergency declared by MISO if the LSE intends to use the resource as part of its Resource Plan.

The LSE associated with an LMR is subject to penalties if the LMR fails to respond in an amount greater than or equal to the target level of Load reduction for DRs or target level of generation increase for BTMG. However, the Transmission Provider will not assign LMR penalties to those LMRs also defined as EDR resources that have already been assessed penalties under Schedule 30 of the Tariff.

The LMR penalties are calculated for each hour in which a LMR fails to respond in an amount greater than or equal to the target level of Load reduction for DR or generation increase for BTMG as the sum of: (1) the product of (a) the shortfall MW and (b) the LMP at the CPNode associated with the LMR; and (2) RSG Charges. The shortfall MW is equal to the greater of: (1) the difference between (a) the target level of the Transmission Provider Instruction and (b) the actual MW that the LMR provides; and (2) zero. The RSG Charges are equal to the product of: (1) the shortfall MW; and (2) the RSG First Pass Distribution rate for the applicable Hour.

The LMR penalties and uplift will be allocated to the applicable LSE in a single Real-Time Miscellaneous Amount (RT_MISC*).

The revenues from the LMR penalties resulting from LMRs that fail to respond the Transmission Provider Instruction shall be allocated, pro rata, on the metered Load Ratio Share, to Market Participants representing LSEs in the Local Balancing Authority Area(s) that experienced the Emergency.

The RT_MISC* that result from LMR penalties and the associated uplift will be initially calculated on the S55. If an error is found in the LMR penalty or uplift calculations, the necessary adjustments to the RT_MISC* will be reflected on the S105 Settlement Statement.

### **E.16 Dispatchable (DISP)**

The Dispatchable (DISP) flag represents whether a given Resource is able to be dispatched by the Unit Dispatch System (UDS). In order for a Resource to be Dispatchable, it must have a Real-

Time Unit Dispatch System Control Status (RT_UDS_CS) of either 1 or 2, have a difference between Operating Limits of greater than 1 MW, and a non-zero ramp rate. The following calculation demonstrates the way in which DISP is calculated for each Dispatch Interval:

**IF** RT_UDS_CS = 1 **AND** RT_ECON_MAX > RT_ECON_MIN + 1 **AND** UDS_RR > 0 **THEN** DISP = 1

**ELSIF** RT_UDS_CS = 2 **AND** RT_REG_MAX > RT_REG_MIN + 1 **AND** UDS_RR > 0 THEN DISP = 1

###### **ELSE**

DISP = 0

###### **END IF**

The RT_UDS_CS is described in detail in Attachment D of the Energy and Operating Reserve Markets BPM. Fixed Dispatch is another concept described in detail in Attachment D of the Energy and Operating Reserve Markets BPM. When a Resource is Fixed Dispatch, it is considered nondispatchable, , resulting in a DISP of zero.

### **E.17 Multiple Approved UDS Cases in a Single Dispatch Interval**

For a given Dispatch Interval, it is possible to have more than one approved UDS Case. When more than one UDS Case is approved, the POP will attempt to utilize the information in all approved cases for the given Dispatch Interval to arrive at a single set of Dispatch Interval values. UDS values include: Dispatch Targets for Energy and Regulating, Spinning and Supplemental Reserves; Short-Term Reserve; generator limits; Dispatchable flag; and Real-Time Ramp Rates.

The POP applies a different approach to arrive at a single set of Dispatch Interval UDS values depending on the data element being evaluated and amount of time each approved UDS case is effective. Dispatch Targets for Energy and Regulating, Spinning and Supplemental Reserves, and Short-Term Reserve (Dispatch Targets) apply a time-weighted, average approach. Generator Limits, Dispatchable flag, Mitigation Schedules, and Real-Time Ramp Rates (Operating Parameters) apply a maximum-of approach. The approved UDS Case value is sampled every 10 seconds, resulting in a total potential of 30 samples per 5-minute Dispatch Interval. Only approved UDS cases with 2 or more samples (20 seconds of effectiveness) are considered in the calculation.

If the number of samples for a given Dispatch Interval is less than ½ of the total potential samples (15 samples or 2:30 minutes), Dispatch Targets are equal to the straight-average of all approved UDS Cases and Operating Parameters are equal to the maximum-of all approved UDS Cases. If

the total number of Dispatch Interval samples is greater than or equal to ½ the total potential samples (15 samples or 2:30 minutes), Dispatch Targets are equal to the time-weighted average of all approved UDS Cases and Operating Parameters are equal to the maximum-of all approved UDS Cases. The following calculation demonstrates the way in which Dispatch Targets and Operating Parameters are calculated for each Dispatch Interval:

**IF** Approved UDS Case Samples >=15 and a > 0 **THEN**

<!-- Start of picture text -->
a<br>Dispatch Targets =  Dispatch Targetj × cj/m<br>j = 1<br><!-- End of picture text -->

Operating Parameters = MAX (Operating Parameteri)

**ELSE**

<!-- Start of picture text -->
n<br>Dispatch Targets =  (Dispatch Targeti) × 1/n<br>i = 1<br><!-- End of picture text -->

Operating Parameters = MAX (Operating Parameteri)

###### **END**

Where:

Dispatch Targets = Dispatch Target for Energy and Regulating, Spinning and Supplemental Reserve, Short-Term Reserve

Operating Parameters = Generator Limits, Dispatchable flag, Mitigation Schedules, and RealTime Ramp Rates

n = Number of Approved UDS Cases for a given Dispatch Interval

m = Total number of samples for Approved UDS Cases having samples >= 2 and existing in both DART and SCADA system for a given Dispatch Interval

a = Number of distinct Approved UDS Case IDs having samples >= 2 and existing in both DART and SCADA system for a given Dispatch Interval

i = Specific Approved UDS Cases sample for a given Dispatch Interval

cj = Number of Approved UDS Case samples for a given Approved Case j having samples >= 2 and existing in both DART and SCADA system for a given Dispatch Interval.

##### **E.17.1 Calculation Example**

Suppose that for a given Dispatch Interval there are 4 approved UDS Cases. The UDS values and POP integration results are displayed in the tables below.

###### **Approved UDS Cases and Data**

||||**Di**|**spatch**|**Target**|**s**||**Oper**|**ating Paramete**|**rs**|
|---|---|---|---|---|---|---|---|---|---|---|
|**Disp**|**UDS Case**||||||||||
|**Int**|**ID**|**# Samples**|**Energy**|**Reg**|**Spin**|**Supp**|**DISP**|**RT_RR**|**ECON_MAX**|**ECON_MIN**|
|1|1|2|70|8|10|5|0|4|350|126|
|1|2|7|68|6|8|3|0|1|330|116|
|1|3|20|60|4|4|1|0|3|325|125|
|1|4|1|71|7|9|4|1|5|360|128|

###### **POP Integration Results**

|**Dispatch**|||||**Dispatchable**|**Ramp**|||
|---|---|---|---|---|---|---|---|---|
|**Interval**|**Basepoint**|**Reg_MW**|**Spin_MW**|**Supp_MW**|**Flag**|**Rate**|**Econ_Max**|**Econ_Min**|
|1|62.6|4.8|5.5|1.8|0|4|350|126|

In this example, the Dispatch Interval has 4 approved UDS cases with a total of 30 samples (2+7+20+1). Since the number of samples is greater than or equal to 15, the time weighted method is applied for Dispatch Targets and the maximum-of method is applied for Operating Parameters. Because UDS Case ID ‘4’ only has 1 sample, it is ignored when calculating the single set of Dispatch Interval UDS Case values.

### **E.18 Demand Response Resources and Contingency Reserve  or Short-Term Reserve Deployments**

The measurement and verification of Demand Response Type I Resource output is captured and calculated in the Demand Response Tool. The CRD shortfall MW value and the adjusted RealTime Dispatch Interval contingency reserves MW value for DRR-I Resources are calculated based on the inputs from the Demand Response Tool.

##### **E.18.1 CRD Shortfall MW Calculation**

For a DRR Type I Resource, when Contingency Reserve Deployment (CRD) Event exists, the CRD Shortfall MW value is calculated below:

###### **IF** CRDC_PASS_TEST = “False” **THEN**

CRD_ SHORTFALL_MW = **MAX** (CRD_INST_MW – **MAX** (Meter_Before – Meter_After, 0), 0)

###### **ELSE**

CRD_ SHORTFALL_MW = 0

**END IF**

###### Where:

Meter_Before = Metered value at the beginning of a given Contingency Reserve Deployment event

Meter_After = Metered value 10 minutes after the beginning of a given Contingency Reserve Deployment event

CRD_INST_MW = MW value requested in response to a Contingency Reserve Deployment event

##### **E.18.2 Real Time Dispatch Interval Cleared Contingency Reserves Calculation**

When a DRR Type I Resource has a non-zero CRD Shortfall MW in an Hour, the Dispatch Interval cleared contingency reserves shall be adjusted for that Hour and all remaining Hours in the Operating Day, and the subsequent 6 (six) Operating Days until the Resource achieves a higher level of output in a subsequent test.

**FOR** Each CRD_Event

**IF** CRD_ SHORTFALL_MW <>0 **THEN**

**FOR** _each Dispatch Interval impacted_

SPIN_MW = MIN (SPIN_MW, CR_DEPL_ACT); SUPP_MW = MIN (SUPP_MW, CR_DEPL_ACT);

**END FOR**

**END IF END FOR**

Where:

Meter_Before = Metered value at the beginning of a given Contingency Reserve Deployment event

Meter_After = Metered value 10 minutes after the beginning of a given Contingency Reserve Deployment event

CR_DEPL_ACT = MAX (Meter_Before – Meter_End, 0)

#### **E.18.3 STR Shortfall MW**

Per the Tariff, DRR Type I Resources are not subject to Off-Line Short-Term Reserve Deployment Failure Charges.  Therefore, DART automatically sets the pass flag to True and the STR Shortfall MW’s to zero.

#### **E.18.4 DRR-II Negative Generation Settlement**

The removal of DRR-II Host Load Zones results in a model utilizing a single CP node, the DRRII Resource, which is dispatched over a negative economic dispatch range and paid according to a negative offer curve.

In implementing this negative generation model for DRR-II Resources, the DA/RT Operating Systems were modified so that they could handle the economic dispatching of negative generation DRR-II Resources. The existing POP logic will utilize negative Generation Offer Curve

data, Setpoint, and Economic Limit data, converted so that they are formatted like the Offer Curve, Setpoint, and Economic Limit data for all other Generation Resources. The algorithms for implementing these conversions are presented below (the outputs of these conversions will be used in current system calculations like Excessive / Deficient Energy and offer pricing):

The following example demonstrates the conversion of negative generation Economic Limits:

The following example illustrates the conversion of offer megawatts in negative generation offer/price segments to positive values:

The following example illustrates the conversion of negative generation Basepoint / Setpoint values to positive values:

The following example illustrates the conversion of negative generation Telemetry (net load) volumes to the corresponding injection volumes:

#### **E.18.5 Multi-Part Operating Reserve Offers and Short-Term Reserve for Demand Response Resources**

For Demand Response Resources (both Type I and Type II), Operating Reserves and ShortTerm Reserve may be offered into the market in up to 3 segments for each qualified Operating Reserve product and Short-Term Reserve. For Regulation-qualified DRR-II Resources, multi-part Regulating, Spinning, and Online Supplemental offers may be submitted. A multi-part Regulating Reserve offer only refers to Regulating Capacity offers, not Regulating Mileage offers. For nonRegulation-qualified DRR-II and DRR-I Resources, multi-part Spinning, and Online Supplemental offers may be submitted.

Market Participants who submit multi-part Demand Response Resource Operating Reserve and Short-Term Reserve offers can choose between having the prices interpreted as either a stepped function, or as a piece-wise linear function via the Use Bid Slope (UBS) value of either 1 or 0. This option is applicable to each product offer.

The Production Cost calculation performed for Operating Reserve offers will employ the same Area Under the Offer Curve (AUC) cost calculation methodology currently used for Energy offers. The following algorithms, previously covered in this guide under the treatments for ELMP, DAMAP, and RTORSGP, demonstrate how each component will differ for DRR-II Resources which submit multi-part Operating Reserve offers.

###### **Must-Run Resource Ancillary Service Product Cost – Components of DA MR_ELMP_MWP**

###### **Hourly Day-Ahead Regulating Reserve Cost (MR_REG_COST)**

The Hourly Day-Ahead Regulating Reserve Cost (MR_REG_COST) for a Must-Run Resource is calculated as follows:

<!-- Start of picture text -->
n  DA _ REG _ VOL <br> i = 1  DA _ REG  _ SSDA _ VOL _ REG _ Offer _ Curvex 1/12 <br><!-- End of picture text -->

###### **Hourly Day-Ahead Spinning Reserve Service Cost (MR_SPIN_COST)**

The Hourly Day-Ahead Spinning Reserve Service Cost (MR_SPIN_COST) for a Must-Run Resource is calculated as follows:

<!-- Start of picture text -->
n  DA _ SPIN _ VOL <br> i = 1  DA _ SPIN  _ DASS _ VOL _ SPIN _ Offer _ Curvex 1/12 <br>+<br>n  DA _ SPIN _ VOL <br> i = 1  DA _ SPIN  _ DASS _ VOL _ REG _ CAP _ Offer _ Curvex 1/12 <br><!-- End of picture text -->

###### **Hourly Day-Ahead Supplemental Reserve Service Cost (MR_SUPP_COST)**

The Hourly Day-Ahead Supplemental Reserve Service Cost (MR_SUPP_COST) for a Must-Run Resource is calculated as follows:

IF DA_CONTROL_STATUS = 0 THEN

ELSE

<!-- Start of picture text -->
n  DA _ SUPP _ VOL <br> i = 1  DA _ SUPP _ OFF  DA _ SS __ VOLSUPP _ OFF _ Offer _ Curvex 1/12 <br>n  DA _ SUPP _ VOL <br> i = 1  DA _ SUPP _  ONDA _ SS __ VOLSUPP _ ON _ Offer _ Curvex 1/12 <br><!-- End of picture text -->

END IF

###### **RTORSGP – Real-Time Hourly Ancillary Services Availability Cost (RT_AS_AC*) Components**

###### **Real-Time Regulating Reserve Availability Cost (RT_REG_AC)**

<!-- Start of picture text -->
RT_REG_AC =<br>n  REG _ MW <br> i = 1  DA _ REG  RT _ VOL _ REG _ Offer _ Curve  112 <br><!-- End of picture text -->

+

_n_  ( ADD_REG_MIL_VOL × MIL_OF ) } _i_ = _1_

###### **Real-Time Spinning Reserve Availability Cost (RT_SPIN_AC)**

**RT_SPIN_AC =**

> _n_  _SPIN_  MW_   _i_ = 1  _DA_  SPIN_  _RT_  VOL_  SPIN_  Offer_  Curve_  112  +

> _n_  _RT_  REG_  SPIN_  MW_   _i_ = 1  _DA_  REG_ _  _SPINRT_  VOL_  REG_  CAP_  Offer_  Curve_  112 

+

###### **Real-Time Supplemental Reserve Availability Cost (RT_SUPP_AC)**

**RT_SUPP_AC =**

<!-- Start of picture text -->
n  SUPP _ MW <br> i = 1  DA _ SUPP  RT _ VOL _ SUPP _ Offer _ Curve  112 <br><!-- End of picture text -->

**Day-Ahead Margin Assurance Payment Ancillary Services Contribution (DAMAP_AS_CONi) for a Dispatch Interval, for a given Ancillary Services Product**

###### **(a) RT_AS_MW < ADJ_DA_ASi**

DAMAP_AS_CONi(a.) =

**IF** RT_AS_MW < ADJ_DA_ASi **THEN** DAMAP_AS_CONi(a.) =

MAX [

 ADJ_DA_ASi   { _AS_ _ Pr _oduct_  DA_  Offer_  Curve_  ,     _AS_  MW_   ADJ_DA_ASi   { _AS_ _ Pr _oduct_  RT_  Offer_  Curve_  )     _AS_  MW_  ] – [ ( ADJ_DA_ASi – AS_ MW ) × RT_AS_MCP ] **END IF**

###### **(b) RT_AS_MW >= ADJ_DA_ASi**

DAMAP_AS_CONi(b.) =

**IF** RT_AS_MW >= ADJ_DA_ASi **THEN**

DAMAP_AS_CONi(b.)= MAX { [ ( AS_ MW – ADJ_DA_ASi ) × RT_AS_MCP ] –

<!-- Start of picture text -->
AS _ MW<br> <br> { AS _ Pr oduct _ RT _ Offer _ Curve  )<br>  <br> ADJ_DA_ASi <br>], 0 }<br><!-- End of picture text -->

**END IF**

### **E.19 External Asynchronous Resource (EAR) Import Schedule for Energy Settlement**

While importing energy and participating in the Ancillary Services market, an EAR could export energy from the MISO Markets. This section explains the necessary changes to settle the EAR Import Schedule for energy and Ancillary Services. Other settlements of energy and Ancillary Services for EAR Import Schedule will follow the regular Resource settlement methodologies described in this document.

In general, for any market hour in the Day-Ahead Market, or Dispatch Interval in Real-Time Market, when the EAR exports energy outside of the MISO Market, all billing determinants associated with energy are set to 0 (zero).

The DA_ECON_MIN*, RT_ECON_MIN*, NDL_ECON_MIN*, and AC_ECON_MIN* values will be set to zero if the value is less than zero.

For additional information concerning the EAR export schedule settlement, please refer to the Market Settlements Calculation Guide (MS-OP-029).

##### **E.19.1 EAR Import Schedule in Day-Ahead Market**

For a market hour, if an EAR’s cleared Day-Ahead schedule volume represents energy export (DA_SCHD* > 0), the resulting settlement logic will set the EAR’s Day-Ahead Schedule Volume to 0 (zero). Additionally, the Start-up and No-Load Costs are excluded from the Hourly Production Costs calculation as a component of the Day-Ahead Revenue Sufficiency Guarantee Make Whole Payment charge type.

##### **E.19.2 EAR Import Schedule in Real-Time Market**

For a Dispatch Interval, if an EAR’s Basepoint represents energy export (BP** < 0), the settlement logic will set all of the relevant billing determinants (ATE, RES_LP_VOL, AVG_BP, EXE_T, DFE_T, EXE, DFE, and, NXE) to 0 (zero).

## **E.20 Short-Term Reserve Deployment Failure**

When a Generation, DRR Type II, or EAR Resource has a non-zero STR- Shortfall MW in an Hour, the Dispatch Interval cleared Short-Term Reserves shall be adjusted to zero (0) for that Hour and all remaining Hours in the Operating Day.

**FOR** Each STR_Deployment

**IF** STR_SHORTFALL_MW <> 0 **THEN**

**FOR** _each Dispatch Interval impacted_

STR_MW = 0;

**END FOR**

**END IF END FOR**

## **E.21 Storage As Transmission Only Asset (SATOA)**

An Electric Facility connected to or to be connected to the Transmission System and approved for inclusion in Appendix A of the MTEP, as a transmission facility that is part of the Transmission System, that is capable of receiving Energy from the Transmission System and storing Energy for injection to the Transmission System, and is operated only to support the Transmission System. The SATOA shall not participate in the Transmission Provider’s markets except to the extent necessary to receive Energy from the Transmission System and to inject Energy into the Transmission System to provide the services for which the SATOA was included in the MTEP.

All Energy injected or withdrawn by the SATOA will be settled as non-excessive energy (NXE). The SATOA will not be eligible for any type of make whole payment.  The SATOA is not subject to any load based charges or uplifts.

The EXE_T, DFE_T, EXE, DFE, and EXP will default to zero.  The FFDF and EEEF will default to ‘N’.  These values will not be used for SATOAs.

#### **E.21.1 Dispatch Interval Non-Excessive Energy (NXEi)**

Dispatch Interval NXEi is equal to the negative of RES_LP_VOL**.  Note that actual meter data, and therefore RES_LP_VOL, for a SATOA can be positive (charging) or negative (discharging).

NXEi = RES_LP_VOL * (-1)

### **F. References**

- BPM-002 Energy and Operating Reserve Markets

- BPM-005 Market Settlements

- BPM-009 Market Monitoring and Mitigation

- BPM-010 Network and Commercial Models

- Energy and Operating Reserve Market Tariff

- MS-OP-029 Market Settlements Calculation Guide

### **G. Disclaimer**

This document is prepared for informational purposes only, to support the application of the provisions of the Tariff and the services provided thereunder. MISO may revise or terminate this document at any time at its discretion without notice. While every effort will be made by MISO to update this document and inform its users of changes as soon as practicable, it is the responsibility of the user to ensure use of the most recent version of this document in conjunction with the Tariff and other applicable documents, including, but not limited to, the applicable NERC Standards. Nothing in this document shall be interpreted to contradict, amend, or supersede the Tariff. MISO is not responsible for any reliance on this document by others, or for any errors or omissions or misleading information contained herein. In the event of a conflict between this document, including any definitions, and either the Tariff, NERC Standards, or NERC Glossary, the Tariff, NERC Standards, or NERC Glossary shall prevail. In the event of a conflict between the Tariff and the NERC Standards, or NERC Glossary, the Tariff shall prevail until or unless the Federal Energy Regulatory Commission (“FERC”) orders otherwise. Any perceived conflicts or questions should be directed to the Legal Department.

### **H. Revision History**

|**Doc Number**|**Description**|**Revised by:**|**Effective Date**|
|---|---|---|---|
|MS-OP-031-r49|Clean-up/clarification on the formulas under<br>section D.3.1 and in D.3.1.(d),<br>Updates to section D.8.2.1.1.(a) as per Docket<br>No. ER26-3755-000|J. Cruz|NOV-11-2026|
|MS-OP-031-r48|Updates to Sections C.1, D.3, D.3.1, D.3.2,<br>D.3.3.1, E.1, and E.3.3 and Section D.3.5 were<br>added as per Docket No. ER26-1521.<br>Update to D.3.2.c to correct DEW and EEW<br>application of Duration of Interval in Hours.|M. Dawson|JUN-01-2026|
|MS-OP-031-r47|Update Section D.7.2.4 as per Docket No. ER26-<br>510.|M. Dawson|JAN-30-2026|
|MS-OP-031-r46|Annual review completed|E. Fjellman|JAN-21-2026|
|MS-OP-031-r45|Updates were made in Sections<br>D.3.3.1,<br>D.8.1.2.1, D.8.1.2.2, D.8.2.1, D.8.2.2, D.8.4, and<br>E.18.2 as per Docket No. ER25-1729-000|J. Cruz|JUL-19-2025|
|MS-OP-031-r44|Annual review completed.<br>Sections D.8.2.2 and D.8.3 were updated to clarify<br>DRR-I Eligibility for DA_MAP and the calculation<br>of PERF_FCT respectively.|E. Fjellman<br>J. Cruz|JAN-10-2025|
||Clarifications under section D.8.2.1, DA_MAP<br>contributions when a resource is not injecting<br>energy.|J. Cruz||
|MS-OP-031-r43|Updates were made to section D.3.2.(b) , NXEi<br>calculation for ESRs.<br>Clean-up under section D.3.1.(a) to remove ESR.|J. Cruz|JUL-11-2024|

|MS-OP-031-r42|Updates were made to section D.8.2.1.1(a) to<br>include DA_STR_VOL in the calculation of<br>RED_TOTiper Docket No. ER24-1796-000<br>Clean-up/clarification on the formulas under<br>section D.8.2.1 by having separate line items on<br>each AS products.<br>Updates were made in section C.1 and D.9.4<br>(DESIRED_MIL)<br>formulation<br>for<br>Regulation<br>Mileage to calculate a more accurate ramp rate<br>when ICCP data is missing.|J. Cruz|JUN-19-2024|
|---|---|---|---|
||Updates were made to the Base Output<br>calculation under section D.8.1.1.(1) RTORSGP<br>per Docket No. ER24-287-000|M. Dawson|JAN-01-2024|
||Updates to make Dispatchable Intermittent<br>Resources (DIR) ineligible to provide Ramp<br>Capability Products per Docket No. ER23-1195-<br>001<br>The following sections were updated:<br>D.8.1.2.1, D.8.1.2.2, D.8.2.2|M. Dawson|SEP-01-2023|
|MS-OP-031-r41|Annual review completed.|E. Fjellman|FEB-01-2024|
|MS-OP-032-r40|Updates were made to remove any related<br>references regarding Stored Energy Resources<br>and Stored Energy resources – Type II in pursuant<br>to the order in Docket ER23-1475-000 and ER23-<br>1475001.<br>The following sections were updated:<br>D.3.1, D.3.3.1<br>The following sections were removed:<br>E.8 Storage Energy Resources (SER) and its<br>subsections. Sections thereafter and table of<br>contents were updated.|J. Cruz|JUN-01-2023|
|MS-OP-031-r39|<br>Updates for IMM Mitigation changes to: C.1,<br>D.7.3,D.7.4,E.7.9 and E.12|M. Dawson|APR-01-2023|
|MS-OP-031-r38|Annual Review Completed<br>Update for Hybrid Resources in section D.3|E. Fjellman<br>M. Dawson|JAN-11-2023|
|MS-OP-031-r37|Updates were made for the addition of Electric<br>Storage<br>Resources<br>(ESRs)in<br>the<br>following<br>sections:|M. Dawson|JUN-06-2022|

||C.1, C.2, D.3.1, D.3.2, D.3.3, D.4.1, D.7.2, D.7.4,<br>D.7.5, D.8.1, D.8.2, D.8.3, E.1, E.3, E.3.2, and<br>E.3.3.<br>The following section was added for ESRs : D.3.4<br>Updates were made for After-the -fact Mitigation<br>in section E.12,<br>New section added for SATOA: E22|||
|---|---|---|---|
|MS-OP-031-r36|Updates made for the STR follow up filing in<br>section E.19.5per Docket No. ER22-462|D. Moenter|DEC-07-2021|
|MS-OP-031-r35|Updates were made for the new STR product in<br>the following sections:<br>C.1, D.7.1, D.7.2.1, D.7.3, D.7.4, D.7.5.1, D.8.1,<br>D.8.1.1, D.8.1.2.1,  D.8.1.2.2, D.8.2, D.8.2.1,<br>D.8.2.2, E.8, E.8.7, E.18, E.19, E.19.1, E.19.2,<br>E.19.5<br>The following sections were added:<br>E.19.3 STR Shortfall MW<br>E.21 Short-Term Reserve Deployment Failure|M. Dawson<br>C. Delk<br>A. DeRose|DEC-07-2021|
|MS-OP-031-r34|Updates for RT_RSG_MWP and RT_PV_MWP<br>changes per Docket No. ER21-679-001 and<br>Docket No. ER20-1892-000for ineffeciencies<br>in selection and deployment of Spinning Reserves|R. Terry|JUN-01-2021|
|MS-OP-031-r33|Annual Review Completed<br>Updates for Manual Redispatch changes per<br>Docket No. ER21-239-000. Creation of MRD_BP*<br>and removal of eligibility checks for MRD hours.|E. Fjellman<br>M. Dawson|JAN-20-2021|
|MS-OP-031-r32|Updated D.9.3 with the addition of a 4 second<br>ICCP Delay|S. Thompson|NOV-01-2020|
|MS-OP-031-r31|Annual Review Completed<br>Modification to not perform NRGA calculation for<br>dispatch intervals when RES_LP_Vol is equal to<br>zero in section D.2<br>Calculation changes to section D.7.5.1 of Day-<br>Ahead<br>Must-Run<br>ELMP<br>Make<br>Whole<br>PaymentsModification<br>to<br>incorporate<br>RTORSGP_NRGA eligibility calculation in section<br>D.8.1Corrected the Dispatch Interval example in<br>E.5.2.2<br>Clarification in section E.6.2.2 that in the case of<br>missing Basepoints (BP**) from both EMS and<br>UDS to use the prior interval EMS BP** value|E. Fjellman<br>N. Torvik<br>B. Lipinski|FEB-01-2020|

|MS-OP-031-r30|Modifications<br>to<br>incorporate<br>Uninstructed<br>Deviation Tariff Revisions in Docket No.ER19-<br>199-000.<br>-Combined Sections D.8 and D.9 into Section D.8<br>Real-Time Price Volatility Make Whole Payment<br>and renumbered.|B. Lipinski<br>T. Seybert|MAY-01-2019|
|---|---|---|---|
|MS-OP-031-r29|Updated D.7, D.8 and D.9 for Enhanced Make<br>Whole Payments<br>and Offline Supplemental Reserves|B. Lipinski<br>T. Seybert|DEC-01-2018|
|MS-OP-031-r28|Updated for 5 minute settlements|J. Howard<br>R. Terry|JUL-01-2018|
|MS-OP-031-r27|Modification to Section D.10.2 to remove<br>language associated with DAMAP eligibility for<br>Manual Re-Dispatch to Zero MW.<br>-Added Section D.10.3 Manual Re-Dispatch to<br>Zero MW and renumbered. The modifications<br>above are to incorporate the Manual Redispatch<br>Tariff Revisions in Docket No. ER17-1712-002.<br>This has been in effect since November 01, 2017.|E. Peddicord|DEC-21-2017|
|MS-OP-031-r26|Annual Review completed. No changes needed.|E. Fjellman|DEC-08-2017|
|MS-OP-031-r25|Annual Review completed. No changes needed.|E. Fjellman|DEC-08-2016|
|MS-OP-031-r24|- Modifications to Sections D.8, D.9, and D.10<br>(Make-Whole Payments) to incorporate the<br>provisions related to the Ramp Capability<br>products in Docket No. ER14-2156-000.<br>- Addition of new Section E.23 and acronyms for<br>the Settlement inputs associated with Ramp<br>Capability.<br>- Minor revisions to other areas of the document<br>to clean up formatting issues.|A. Alewine|MAY-01-2016|
|MS-OP-031-r23|Annual Review completed. No changes needed.|E. Fjellman|DEC-11-2015|
|MS-OP-031-R22|- Added ELMP Settlement Changes<br>- Added Section E.22 EAR Bi-Directional Offer<br>Settlement Changes<br>- Added Sections E.21.3 and E.21.4 as a result of<br>FERC Order 719.<br>- Clarified Section D.4 Non-Excessive / Excessive<br>/ Deficient Energy for the calculation of EXE_Ti<br>and DFE_Ti when the EEEF** is activated (this<br>methodology<br>has<br>been<br>in<br>effect<br>since<br>01/06/2009).<br> -Clarified the RES_LP_VOL**calculation|P. Wang<br>L.Hall<br>A. Alewine|MAR-01-2015|
|MS-OP-031-r21|<br>- Removed RT_ECO_MAX and MIN from<br>Acronym table.<br>- Updated definition of RT_ECON_MAX and MIN<br>- Replaced all usage of RT_ECO_MAX and MIN<br>with RT_ECON_MAX and MIN|J. Howard|DEC-09-2014|

||- Updated step 2a of calculation example in<br>DAMAP section<br>- Clarified language in Section D.8.3.1.2 (Real-<br>Time Start-Up Eligibility)<br>- Updated steps 3 and 4 of the calculation<br>example in Section D.10 (DAMAP).<br>Annual Review completed|A. Alewine<br>E. Fjellman||
|---|---|---|---|
|MS-OP-031-r20|-Updated logic in section D.5<br>Annual Review completed|J. Howard|DEC-09-2013|
|MS-OP-031-r19|- Modifications to Sections D.8, D.9, and D.10<br>(Make Whole Payments), per 10/16/13 Section<br>205<br>Filing,<br>Docket<br>No.<br>ER14-106-000.<br>Rearranged the Acronym list into alphabetical<br>order.|A. Alewine|OCT-17-2013|
|MS-OP-031-r18|- Modification to Section D.10.1.3.a, DAMAP<br>Ancillary Services Contribution calculation, per<br>2/28/13 Section 205 Filing ER13-1004-000<br>- Correction to the DAMAP_REG_CON_HR<br>calculation|A. Alewine|Mar-01-2013|
|MS-OP-031-r17|Modifications to some terminologies of Regulating<br>Mileage Credit and charge calculations<br>Added Market-Wide Hourly Regulating Mileage<br>Deploy Rate<br>Added an example in Section E.11 Area Under the<br>Curve (AUC) to describe calculation differences<br>when the UBS = 0<br>Minor edits to Section D.9 regarding RTORSGP<br>eligibility rules<br>Updated Disclaimer<br>Annual review completed<br>Effective date remains DEC-17-2012 per FERC<br>Order No. 755, Regulating Mileage Payment|P. Wang<br>A. Alewine|Dec-17-2012|
|MS-OP-031-r16|Modifications made to comply with FERC Order<br>No. 755, Regulating Mileage Payment.<br>- Modification to Multiple Approved UDS Cases<br>in Single Dispatch Interval<br>- Added a section for re-calculation of DRR<br>resources CRD shortfall MW and Dispatch<br>Interval cleared Contingency Reserves<br>- Corrected determinant name for RT product<br>substitution flag<br>-Clarification of Initial On Hours (IOH) calculation|P. Wang|DEC-17-2012|
|MS-OP-031-r15|<br>Modification to Section E. 9 Product Substitution<br>and add the Product Substitution flags for both<br>Day-Ahead and real-Time Markets<br>Added Mitigated RSG Make-Whole Payment<br>information for Generation Resource Voltage and<br>Local Reliability commitments per 12/22/2011<br>Section 205 Filing ER-12-679-000. These<br>calculation changes will be effective 9/1/2012 per|R. Leonard|Apr-01-2012|

||the FERC order received on 3/30/12 accepting<br>and suspendingthese revisions for five months.|||
|---|---|---|---|
|MS-OP-031-r14|- Change calculation of RT Min/Max DSP to align<br>with the calculation|J. Yang|JAN-13-2012|
|MS-OP-031-r13|- Add Dispatch Target interval UDS case<br>integration logic language<br>- Add AC ECON MIN/MAX to NDL MIN/MAX<br>section<br>- Update DAMAP section in regards to Manual<br>Re-Dispatch|P. Wang|JUN-01-2011|
|MS-OP-031-r12|- Clarification of Notification Deadline Econ<br>Min/Max proration.<br>- Clarification of Initial On Hours Rounding<br>- Updated to DAMAP Energy Contribution<br>calculation due to 5/13/2011 Section 205 Filing|M. Dawson|JUN-01-2011|
|MS-OP-031-r11|Add Dispatchable Intermittent Resources Real-<br>Time Economic Maximum Dispatch Calculation<br>to comply with the Tariff|P. Wang|JUN-01-2011|
|MS-OP-031-r10|Add the RT RSG allocation Redesign language;<br>Add “Manual Re-Dispatch” criteria for EEEF flag<br>determination|P. Wang|APR-01-2011|
|MS-OP-031-r9|Clarification of RT_DISP_MIN and<br>RT_DISP_MAX in regards to Intermittent<br>Resources due to the FERC Order on RSG<br>Exemptions|M. Dawson|AUG-30-2010|
|MS-OP-031-r8|-Corrected language for RSG MWP Start-Up<br>Cost allocation(retroactive to 9/23/2009)|A. Alewine|Mar-01-2010|
|MS-OP-031-r7|Removal of Dispatch Bands<br>- Change to Tolerance Bands<br>- Change to Calculation of FFDF, EEEF, EXE*,<br>DFE*, and EDEDC<br>- Change to ORSGP and DAMAP eligibility<br>checks|P. Wang|Mar-01-2010|
|MS-OP-031-r6|- Add Stored Energy Resource Settlement<br>language<br>- Add DRR-I Unit Eligibility for RT ORSGP<br>- Removed old BPM document numbers from<br>Reference section per Controlled Documents|P. Wang|FEB-01-2010|
|MS-OP-031-r5|<br>-Add Load Modifying Resource Penalty<br>-Modification of Real-Time Economic<br>Minimum/Maximum Dispatch<br>- Restored complete revision history to document<br>and removed Issue Date column per Controlled<br>Documents request|P. Wang|JAN-06-2009|
|MS-OP-031-r4|<br>- Reference to Initial Energy Output for ACH_MW<br>- Added calculation definition for Dispatchable<br>(DISP)|R. Leonard|JAN-06-2009|
|MS-OP-031-r3|<br>- Correction to RT_AS_MCP formulation to<br>correctlyrepresent an integration|R. Leonard|JAN-06-2009|

||- Correction to the RT_DSP_MIN /<br>RT_DSP_MAX calculation to account for the<br>effect of self-schedule values on the<br>RT_DSP_MAX|||
|---|---|---|---|
|MS-OP-031-r2|Updated||JAN-06-2009|
|MS-OP-031-r1|- EXE/DFE calculation when RESG_LP_VOL = 0<br>- Setting of EEEF for CRD events for Resources<br>associated to a common bus<br>- Setting of EEEF for disabling dispatch bands<br>- Update to impact of Self-Schedule AS on MWP<br>-Certain corrections to align BPM with Tariff for<br>DAMAP and ORSGP eligibility|R. Leonard|JAN-06-2009|
|MS-OP-031|- Establish separate Controlled Document<br>instead of BPM Attachment C; Update for ASM<br>with the following:<br>- Added new Definitions<br>-Updated RT_DSP_MIN / RT_DSP_MAX section<br>to comply with the Tariff<br>- Clarification of RT RSG Hourly Production Cost<br>language<br>- Removed misleading language from RTORSGP<br>description<br>- Update ORSGP and DAMAP eligibility to<br>include Dispatchable<br>- Correction to DAMAP Calculation Example<br>- Update EEEF section to comply with the Tariff<br>- Correction to REG_DEPL Calculation Example<br>- New Section explaining impact of Self-<br>Scheduled Ancillary Services on Make Whole<br>Payment Calculations<br>-Updated scan frequency for EMS data<br>-Update RTOSGP and DAMAP to align with the<br>Tariff using the RT_DSP_MIN and<br>RT_DSP_MAX values<br>-Removed the language from NRGA, no longer<br>impacted by EEEF|R. Leonard|JAN-06-2009|
