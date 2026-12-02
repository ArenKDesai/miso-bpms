---
title: "BPM-005 MS-OP-029 Market Settlements 5 Minute Calculation Guide"
bpm: "BPM-005"
bpm_title: "Market Settlements"
document: "MS-OP-029"
revision: "r61"
effective_date: "2026-11-11"
pages: 401
source_file: "MS-OP-029-r61 Market Settlements 5 Minute Calculation Guide CLEAN.pdf"
source_url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip?v=20261119161200"
sha256: "5e897f696f336f1510248992f223032a92909641325030ae17e0527a1b716e2e"
retrieved: "2026-12-02"
---

> Automated Markdown conversion of MISO's official PDF (MS-OP-029-r61 Market Settlements 5 Minute Calculation Guide CLEAN.pdf). Figures and some complex tables may not convert perfectly; the original PDF is in `pdf/BPM-005_MS-OP-029_Market_Settlements_5_Minute_Calculation_Guide.pdf` in this repository. MISO's Tariff governs over any BPM.

# **_Market Settlements 5 Minute Calculation Guide_**

## Market Settlements 5 Minute Calculation Guide MS-OP-029-r61

Effective Date: NOV-11-2026

|**TABLE**|**OF CONTENTS**|
|---|---|
|**A.** **Mar**|**ket Settlement Calculations ...................................................................................... 13**|
|A.1|Purpose .................................................................................................................... 13|
|A.2|Scope ....................................................................................................................... 13|
|A.3|Charge Type Overview ............................................................................................. 13|
||A.3.1 Day-Ahead Charge Types ............................................................................. 14|
||A.3.2 Financial Transmission Rights Charge Types ................................................ 15|
||A.3.3 Real-Time Charge Types .............................................................................. 15|
|A.4|Determinant Overview .............................................................................................. 17|
||A.4.1 Determinants ................................................................................................. 17|
|A.5|Calculations Overview .............................................................................................. 30|
|**B.** **Day**|**-Ahead Charge Types ................................................................................................ 35**|
|B.1|Day-Ahead Asset Energy Amount (DA_ASSET_EN) ................................................ 35|
||B.1.1 Day-Ahead Option B Financial Schedule Validation ...................................... 41|
||B.1.2 Calculation Inputs for DA_ASSET_EN .......................................................... 44|
||B.1.3 Intermediate Calculations for DA_ASSET_EN ............................................... 46|
||B.1.4 Charge Type Calculation for DA_ASSET_EN ................................................ 48|
|B.2|Day-Ahead Financial Schedule Congestion Amount (DA_FIN_CG) .......................... 49|
||B.2.1 Calculation Inputs for DA_FIN_CG ................................................................ 55|
||B.2.2 Intermediate Calculations for DA_FIN_CG .................................................... 56|
||B.2.3 Charge Type Calculation for DA_FIN_CG ..................................................... 57|
|B.3|Day-Ahead Financial Schedule Loss Amount (DA_FIN_LS) ..................................... 58|
||B.3.1 Calculation Inputs for DA_FIN_LS ................................................................. 64|
||B.3.2 Intermediate Calculations for DA_FIN_LS ..................................................... 65|
||B.3.3 Charge Type Calculation for DA_FIN_LS ...................................................... 66|
|B.4|Day-Ahead Market Administration Amount (DA_ADMIN) .......................................... 68|
||B.4.1 Calculation Inputs for DA_ADMIN ................................................................. 70|
||B.4.2 Intermediate Calculations for DA_ADMIN ...................................................... 72|
||B.4.3 Charge Type Calculation for DA_ADMIN ....................................................... 74|
|B.5|DA Schedule 24 Allocation Amount (DA_SCHD_24_ALC)........................................ 75|
||B.5.1 Calculation Inputs for DA_SCHD_24_ALC .................................................... 76|

||B.5.2 Intermediate Calculations for DA_SCHD_24_ALC ........................................ 78|
|---|---|
||B.5.3 Charge Type Calculation for DA_SCHD_24_ALC ......................................... 79|
|B.6|Day-Ahead Non-Asset Energy Amount (DA_NASSET_EN) ...................................... 81|
||B.6.1 Calculation Inputs for DA_NASSET_EN ........................................................ 88|
||B.6.2 Intermediate Calculations for DA_NASSET_EN ............................................ 90|
||B.6.3 Charge Type Calculation for DA_NASSET_EN ............................................. 92|
|B.7|Day-Ahead Congestion Rebate on Carved-Out Grandfathered Agreements<br>(DA_GFACO_RBT_CG) ........................................................................................... 93|
||B.7.1 Calculation Inputs for DA_GFACO_RBT_CG ................................................ 93|
||B.7.2 Intermediate Calculations for DA_GFACO_RBT_CG .................................... 94|
||B.7.3 Charge Type Calculation for DA_GFACO_RBT_CG ..................................... 94|
|B.8|Day-Ahead Losses Rebate on Carved-Out Grandfathered Agreements<br>(DA_GFACO_RBT_LS) ............................................................................................ 96|
||B.8.1 Calculation Inputs for DA_GFACO_RBT_LS ................................................. 96|
||B.8.2 Intermediate Calculations for DA_GFACO_RBT_LS ..................................... 97|
||B.8.3 Charge Type Calculation for DA_GFACO_RBT_LS ...................................... 98|
|B.9|Day-Ahead Congestion Rebate on Option B Grandfathered Agreements<br>(DA_GFAOB_RBT_CG) ........................................................................................... 99|
||B.9.1 Calculation Inputs for DA_GFAOB_RBT_CG ................................................ 99|
||B.9.2 Intermediate Calculations for DA_GFAOB_RBT_CG .................................. 100|
||B.9.3 Charge Type Calculation for DA_GFAOB_RBT_CG ................................... 100|
|B.10|Day-Ahead Losses Rebate on Option B Grandfathered Agreements<br>(DA_GFAOB_RBT_LS) .......................................................................................... 102|
||B.10.1 Calculation Inputs for DA_GFAOB_RBT_LS ............................................... 103|
||B.10.2 Intermediate Calculations for DA_GFAOB_RBT_LS ................................... 103|
||B.10.3 Charge Type Calculation for DA_GFAOB_RBT_LS .................................... 104|
|B.11|Day-Ahead Revenue Sufficiency Guarantee Distribution Amount (DA_RSG_DIST)105|
||B.11.1 Calculation Inputs for DA_RSG_DIST ......................................................... 105|
||B.11.2 Intermediate Calculations for DA_RSG_DIST ............................................. 108|
||B.11.3 Intermediate Calculation for Day-Ahead Voltage and Local Reliability Revenue<br>Sufficiency Guarantee Distribution (DA_VLR_RSG_DIST) ......................... 109|
||B.11.4 Intermediate Calculations for DA_ELMP_MWP_DIST ................................. 112|

||B.11.5 Charge Type Calculation for Day-Ahead Revenue Sufficiency Guarantee<br>Distribution (DA_RSG_DIST) ..................................................................... 112|
|---|---|
|B.12|Day-Ahead Revenue Sufficiency Guarantee Make Whole Payment Amount<br>(DA_RSG_MWP) .................................................................................................... 113|
||B.12.1 Calculation Inputs for DA_RSG_MWP ......................................................... 115|
||B.12.2 Intermediate Calculations for DA_RSG_MWP ............................................. 118|
||B.12.3 Day-Ahead ELMP Make Whole Payments .................................................. 121|
||B.12.4 Charge Type Calculation for DA_RSG_MWP .............................................. 127|
|B.13|Day-Ahead Virtual Energy Amount (DA_VIRT_EN) ................................................ 128|
||B.13.1 Calculation Inputs for DA_VIRT_EN ............................................................ 128|
||B.13.2 Intermediate Calculations for DA_VIRT_EN ................................................ 128|
||B.13.3 Charge Type Calculation for DA_VIRT_EN ................................................. 128|
|B.14|Day Ahead Regulation Amount (DA_ASM_REG) ................................................... 130|
||B.14.1 Calculation Inputs for DA_ASM_REG .......................................................... 130|
||B.14.2 Intermediate Calculations for DA_ASM_REG .............................................. 131|
||B.14.3 Charge Type Calculation for DA_ASM_REG ............................................... 131|
|B.15|Day Ahead Spinning Reserve Amount (DA_ASM_SPIN) ........................................ 132|
||B.15.1 Calculation Inputs for DA_ASM_SPIN ......................................................... 132|
||B.15.2 Intermediate Calculations for DA_ASM_SPIN ............................................. 132|
||B.15.3 Charge Type Calculation for DA_ASM_SPIN .............................................. 133|
|B.16|Day Ahead Supplemental Reserve Amount (DA_ASM_SUPP) ............................... 134|
||B.16.1 Calculation Inputs for DA_ASM_SUPP ........................................................ 134|
||B.16.2 Intermediate Calculations for DA_ASM_SUPP ............................................ 134|
||B.16.3 Charge Type Calculation for DA_ASM_SUPP ............................................. 134|
|B.17|Day Ahead Ramp Capability Amount (DA_RC_AMT) ............................................. 136|
||B.17.1 Calculation Inputs for DA_RC_AMT ............................................................ 136|
||B.17.2 Intermediate Calculations for DA_RC_AMT................................................. 136|
||B.17.3 Charge Type Calculations for DA_RC_AMT ................................................ 137|
|**C.** **Fina**|**ncial Transmission Rights Charge Types ............................................................. 140**|
|C.1|Financial Transmission Rights Hourly Allocation Amount (FTR_HR_ALC) .............. 140|
||C.1.1 Calculation Inputs for FTR_HR_ALC ........................................................... 144|
||C.1.2 Intermediate Calculations for FTR_HR_ALC ............................................... 145|

||C.1.3 Charge Type Calculation for FTR_HR_ALC ................................................ 148|
|---|---|
|C.2|Financial Transmission Rights Market Administration Amount (FTR_ADMIN)......... 149|
||C.2.1 Calculation Inputs for FTR_ADMIN ............................................................. 150|
||C.2.2 Intermediate Calculations for FTR_ADMIN .................................................. 150|
||C.2.3 Charge Type Calculation for FTR_ADMIN ................................................... 152|
|C.3|Financial Transmission Rights Monthly Allocation Amount (FTR_MN_ALC) ........... 153|
||C.3.1 Calculation Inputs for FTR_MN_ALC........................................................... 155|
||C.3.2 Intermediate Calculation for FTR_MN_ALC................................................. 155|
||C.3.3 Charge Type Calculation for FTR_MN_ALC ................................................ 159|
|C.4|Financial Transmission Rights Transaction Amount (FTR_TXN) ............................. 160|
||C.4.1 Calculation Inputs for FTR_TXN .................................................................. 160|
||C.4.2 Intermediate Calculations for FTR_TXN ...................................................... 161|
||C.4.3 Charge Type Calculation for FTR_TXN ....................................................... 161|
|C.5|Financial Transmission Rights Yearly Allocation Amount (FTR_YR_ALC) .............. 162|
||C.5.1 Calculation Inputs for FTR_YR_ALC ........................................................... 164|
||C.5.2 Intermediate Calculations for FTR_YR_ALC ............................................... 164|
||C.5.3 Charge Type Calculation for FTR_YR_ALC ................................................ 166|
|C.6|Financial Transmission Rights Monthly Transaction Amount (FTR_MO_TXN) ........ 167|
||C.6.1 Calculation Inputs for FTR_MO_TXN .......................................................... 167|
||C.6.2 Intermediate Calculations for FTR_MO_TXN .............................................. 167|
||C.6.3 Charge Type Calculation for FTR_MO_TXN ............................................... 167|
|C.7|Financial Transmission Rights Full Funding Guarantee Amount (FTR_FFG) .......... 168|
||C.7.1 Calculation Inputs for FTR_FFG .................................................................. 168|
||C.7.2 Intermediate Calculations for FTR_FFG ...................................................... 169|
||C.7.3 Charge Type Calculation for FTR_FFG ....................................................... 169|
|C.8|Financial Transmission Rights Guarantee Uplift Amount (FTR_GUL) ..................... 170|
||C.8.1 Calculation Inputs for FTR_GUL .................................................................. 170|
||C.8.2 Intermediate Calculations for FTR_GUL ...................................................... 171|
||C.8.3 Charge Type Calculation for FTR_GUL ....................................................... 172|
|C.9|Financial Transmission Rights Annual Transaction Amount (FTR_ARR_FTR_TXN)<br>173|
||C.9.1 Calculation Inputs for FTR_ARR_FTR_TXN ................................................ 173|

||C.9.2 Intermediate Calculations for FTR_ARR_FTR_TXN .................................... 173|
|---|---|
||C.9.3 Charge Type Calculation for FTR_ ARR_FTR _TXN ................................... 173|
|C.10|Auction Revenue Rights Transaction Amount (FTR_ARR_ARR_TXN) ................... 174|
||C.10.1 Calculation Inputs for FTR_ARR_ARR_TXN .............................................. 174|
||C.10.2 Intermediate Calculations for FTR_ARR_ARR_TXN .................................. 175|
||C.10.3 Charge Type Calculation for FTR_ARR_ARR_TXN ................................... 176|
|C.11|Auction Revenue Rights Infeasible Uplift Amount (FTR_ARR_INF_UPL) ............... 177|
||C.11.1 Calculation Inputs for FTR_ARR_INF_UPL ................................................ 177|
||C.11.2 Intermediate Calculations for FTR_ARR_INF_UPL .................................... 178|
||C.11.3 Charge Type Calculation for FTR_ARR_INF_UPL ..................................... 181|
|C.12|Auction Revenue Rights Stage 2 Distribution Amount (FTR_ARR_STG2_DIST) .... 182|
||C.12.1 Calculation Inputs for FTR_ARR_STG2_DIST ........................................... 182|
||C.12.2 Intermediate Calculations for FTR_ARR_STG2_DIST ............................... 184|
||C.12.3 Charge Type Calculation for FTR_ARR_STG2_DIST ................................ 184|
|**D.** **Real-**|**Time Charge Types ............................................................................................... 185**|
|D.1|Real-Time Asset Energy Amount (RT_ASSET_EN)................................................ 185|
||D.1.1 Calculation Inputs for RT_ASSET_EN ......................................................... 187|
||D.1.2 Intermediate Calculations for RT_ASSET_EN ............................................. 190|
||D.1.3 Charge Type Calculation for RT_ASSET_EN .............................................. 193|
|D.2|Real-Time Distribution of Losses Amount (RT_LOSS_DIST) .................................. 194|
||D.2.1 Calculation Inputs for RT_LOSS_DIST ........................................................ 195|
||D.2.2 Intermediate Calculations for RT_LOSS_DIST ............................................ 196|
||D.2.3 Charge Type Calculation for RT_LOSS_DIST ............................................. 202|
|D.3|Real-Time Financial Schedule Congestion Amount (RT_FIN_CG) ......................... 203|
||D.3.1 Calculation Inputs for RT_FIN_CG .............................................................. 205|
||D.3.2 Intermediate Calculations for RT_FIN_CG .................................................. 206|
||D.3.3 Charge Type Calculation for RT_FIN_CG ................................................... 208|
|D.4|Real-Time Financial Schedule Loss Amount (RT_FIN_LS) ..................................... 209|
||D.4.1 Calculation Inputs for RT_FIN_LS ............................................................... 211|
||D.4.2 Intermediate Calculations for RT_FIN_LS ................................................... 212|
||D.4.3 Charge Type Calculation for RT_FIN_LS .................................................... 214|

|D.5|Real-Time Congestion Rebate on Carve-Out Grandfathered Agreements<br>(RT_GFACO_RBT_CG) ......................................................................................... 215|
|---|---|
||D.5.1 Calculation Inputs for RT_GFACO_RBT_CG .............................................. 215|
||D.5.2 Intermediate Calculations for RT_GFACO_RBT_CG .................................. 217|
||D.5.3 Charge Type Calculation for RT_GFACO_RBT_CG ................................... 217|
|D.6|Real-Time Losses Rebate on Carved-Out Grandfathered Agreements<br>(RT_GFACO_RBT_LS) .......................................................................................... 218|
||D.6.1 Calculation Inputs for RT_GFACO_RBT_LS ............................................... 218|
||D.6.2 Intermediate Calculations for RT_GFACO_RBT_LS ................................... 220|
||D.6.3 Charge Type Calculation for RT_GFACO_RBT_LS .................................... 220|
|D.7|Real-Time Market Administration Amount (RT_ADMIN) ......................................... 221|
||D.7.1 Calculation Inputs for RT_ADMIN ................................................................ 223|
||D.7.2 Intermediate Calculations for RT_ADMIN .................................................... 225|
||D.7.3 Charge Type Calculation for RT_ADMIN ..................................................... 228|
|D.8|RT Schedule 24 Allocation Amount (RT_SCHD_24_ALC) ...................................... 229|
||D.8.1 Calculation Inputs for RT_SCHD_24_ALC .................................................. 230|
||D.8.2 Intermediate Calculations for RT_SCHD_24_ALC....................................... 233|
||D.8.3 Charge Type Calculation for RT_SCHD_24_ALC........................................ 235|
|D.9|RT Schedule 24 Distribution Amount (RT_SCHD_24_DIST) .................................. 236|
||D.9.1 Calculation for RT_SCHD_24_DIST ............................................................ 236|
||D.9.2 Intermediate Calculations for RT_SCHD_24_DIST ..................................... 237|
||D.9.3 Charge Type Calculation for RT_SCHD_24_DIST ...................................... 237|
|D.10|Real-Time Miscellaneous Amount (RT_MISC) ........................................................ 238|
||D.10.1 Calculation Inputs for RT_MISC ................................................................. 239|
||D.10.2 Intermediate Calculations for RT_MISC ..................................................... 239|
||D.10.3 Charge Type Calculation for RT_MISC ...................................................... 240|
|D.11|Real-Time Net Inadvertent Distribution (RT_NI_DIST) ............................................ 241|
||D.11.1 Calculation Inputs for RT_NI_DIST ............................................................ 241|
||D.11.2 Intermediate Calculations for RT_NI_DIST ................................................. 241|
||D.11.3 Charge Type Calculation for RT_NI_DIST.................................................. 242|
|D.12|Real-Time Non-Asset Energy Amount (RT_NASSET_EN) ..................................... 243|
||D.12.1 Calculations Inputs for RT_NASSET_EN ................................................... 245|

|D.12.2 Intermediate Calculations for RT_NASSET_EN ......................................... 249|
|---|
|D.12.3 Charge Type Calculation for RT_NASSET_EN .......................................... 251|
|D.13 Real-Time Revenue Neutrality Uplift Amount (RT_RNU) ........................................ 253|
|D.13.1 Revenue Inadequacy Uplift ........................................................................ 254|
|D.13.2 Joint Operating Agreement Uplift ............................................................... 262|
|D.13.3 Option B Grandfathered Agreement Financial Schedule Congestion Rebate<br>Distribution Amount Uplift ........................................................................... 267|
|D.13.4 Carved-Out Grandfathered Agreement Congestion Rebate Distribution<br>Amount Uplift ............................................................................................. 269|
|D.13.5 Real-Time Revenue Sufficiency Guarantee Make Whole Payments Second<br>Pass Distribution Uplift ............................................................................... 271|
|D.13.6 Real Time Contingency Reserve Deployment Failure Charge Uplift Amount<br>272|
|D.13.7 Price Volatility Make-Whole Payment Uplift ................................................ 272|
|D.13.8 Demand Response Compensation Uplift .................................................... 273|
|D.13.9 Real-Time Total Mileage Uplift ................................................................... 274|
|D.13.10<br>Ramp Capability Distribution Uplift .................................................... 275|
|D.13.11<br>Real Time Short-Term Reserve Deployment Failure Charge Uplift<br>Amount ...................................................................................................... 275|
|D.13.12<br>Calculation Inputs for RT_RNU.......................................................... 276|
|D.14 Real-Time Revenue Sufficiency Guarantee First Pass Distribution Amount<br>(RT_RSG_DIST1) ................................................................................................... 279|
|D.14.1 Calculation Inputs for RT_RSG_DIST1 ...................................................... 279|
|D.14.2 Constraint Management Charge Distribution (CMC_DIST) Calculation ...... 287|
|D.14.3 Intermediate Calculation for Real-Time Revenue Sufficiency Guarantee<br>Distribution for Voltage and Local Reliability (VLR DIST) Bill Determinant<br>Component of RT_RSG_DIST1 ................................................................. 295|
|D.14.4 Intermediate Calculations for VLR_DIST .................................................... 295|
|D.14.5 Calculation for Real-Time Revenue Sufficiency Guarantee Distribution for<br>Voltage and Local Reliability (VLR_DIST) Bill Determinant Component of<br>RT_RSG_DIST1 ........................................................................................ 297|
|D.14.6 Day-Ahead Deviation and Headroom Charge Distribution (DDC_DIST)<br>Calculation ................................................................................................. 297|
|D.14.7 Charge Type Calculation for RT_RSG_DIST1 ........................................... 307|

|D.15 Real-Time Revenue Sufficiency Guarantee Make Whole Payment Amount<br>(RT_RSG_MWP) .................................................................................................... 308|
|---|
|D.15.1 Calculation Inputs for RT_RSG_MWP ........................................................ 310|
|D.15.2 Real-Time Intermediate Calculations for RT_RSG_MWP ........................... 313|
|D.15.3 Charge Type Calculation for RT_RSG_MWP ............................................. 317|
|D.16 Real Time Price Volatility Make-Whole Payment Amount (RT_PV_MWP) .............. 318|
|D.16.1 Calculation Inputs for RT_PV_MWP ........................................................... 318|
|D.16.2 Intermediate Calculations for RT_PV_MWP ............................................... 321|
|D.16.3 Charge Type Calculation for RT_PV_MWP ................................................ 322|
|D.17 Real-Time Virtual Energy Amount (RT_VIRT_EN) .................................................. 323|
|D.17.1 Calculation Inputs for RT_VIRT_EN ........................................................... 323|
|D.17.2 Intermediate Calculations for RT_VIRT_EN ............................................... 324|
|D.17.3 Charge Type Calculation for RT_VIRT_EN ................................................ 324|
|D.18 Real Time Regulation Amount (RT_ASM_REG) ..................................................... 325|
|D.18.1 Calculation Inputs for RT_ASM_REG ......................................................... 325|
|D.18.2 Intermediate Calculations for RT_ASM_REG ............................................. 326|
|D.18.3 Charge Type Calculation for RT_ASM_REG .............................................. 327|
|D.19 Real Time Spinning Reserve Amount (RT_ASM_SPIN) ......................................... 328|
|D.19.1 Calculation Inputs for RT_ASM_SPIN ........................................................ 328|
|D.19.2 Intermediate Calculations for RT_ASM_SPIN ............................................ 328|
|D.19.3 Charge Type Calculation for RT_ASM_SPIN ............................................. 328|
|D.20 Real Time Supplemental Reserve Amount (RT_ASM_SUPP) ................................ 330|
|D.20.1 Calculation Inputs for RT_ASM_SUPP ....................................................... 330|
|D.20.2 Intermediate Calculations for RT_ASM_SUPP ........................................... 330|
|D.20.3 Charge Type Calculation for RT_ASM_SUPP ............................................ 331|
|D.21 Regulation Cost Distribution Amount (RT_ASM_REG_DIST) ................................. 332|
|D.21.1 Calculation Inputs for RT_ASM_REG_DIST ............................................... 332|
|D.21.2 Intermediate Calculations for RT_ASM_REG_DIST ................................... 334|
|D.21.3 Charge Type Calculation for RT_ASM_REG_DIST .................................... 335|
|D.22 Spinning Reserve Cost Distribution Amount (RT_ASM_SPIN_DIST) ...................... 337|
|D.22.1 Calculation Inputs for RT_ASM_SPIN_DIST .............................................. 337|
|D.22.2 Intermediate Calculations for RT_ASM_SPIN_DIST .................................. 338|

|D.22.3 Charge Type Calculation for RT_ASM_SPIN_DIST ................................... 340|
|---|
|D.23 Supplemental Reserve Cost Distribution Amount (RT_ASM_SUPP_DIST) ............ 341|
|D.23.1 Calculation Inputs for RT_ASM_SUPP_DIST ............................................. 341|
|D.23.2 Intermediate Calculations for RT_ASM_SUPP_DIST ................................. 342|
|D.23.3 Charge Type Calculation for RT_ASM_SUPP_DIST .................................. 344|
|D.24 Real Time Excessive Deficient Energy Deployment Charge Amount<br>(RT_ASM_EXE_DFE_DEP) ................................................................................... 345|
|D.24.1 Calculation Inputs for RT_ASM_EXE_DFE_DEP ....................................... 345|
|D.24.2 Intermediate Calculations for RT_ASM_EXE_DFE_DEP ........................... 347|
|D.24.3 Charge Type Calculation for RT_ASM_EXE_DFE_DEP ............................ 348|
|D.25 Non-Excessive Energy Amount (RT_ASM_NXE) .................................................... 349|
|D.25.1 Calculation Inputs for RT_ASM_NXE ......................................................... 349|
|D.25.2 Intermediate Calculations for RT_ASM_NXE ............................................. 351|
|D.25.3 Charge Type Calculation for RT_ASM_NXE .............................................. 352|
|D.26 Excessive Energy Amount (RT_ASM_EXE) ........................................................... 354|
|D.26.1 Calculation Inputs for RT_ASM_EXE ......................................................... 354|
|D.26.2 Intermediate Calculations for RT_ASM_EXE ............................................. 354|
|D.26.3 Charge Type Calculation for RT_ASM_EXE .............................................. 355|
|D.27 Net Regulation Adjustment Amount (RT_ASM_NRGA) .......................................... 356|
|D.27.1 Calculation Inputs for RT_ASM_NRGA ...................................................... 356|
|D.27.2 Intermediate Calculations for RT_ASM_NRGA .......................................... 356|
|D.27.3 Charge Type Calculation for RT_ASM_NRGA ........................................... 356|
|D.28 Contingency Reserve Deployment Failure Charge Amount (RT_ASM_CRDFC) .... 357|
|D.28.1 Calculation Inputs for RT_ASM_CRDFC .................................................... 357|
|D.28.2 Intermediate Calculations for RT_ASM_CRDFC ........................................ 357|
|D.28.3 Charge Type Calculation for RT_ASM_CRDFC ......................................... 358|
|D.29 Demand Response Allocation Uplift Amount (RT_DRR_UPL) ................................ 359|
|D.29.1 Calculation Inputs for RT_DRR_UPL ......................................................... 359|
|D.29.2 Intermediate Calculations for RT_DRR_UPL .............................................. 361|
|D.29.3 Charge Type Calculation for RT_DRR_UPL ............................................... 362|
|D.30 Resource Adequacy Auction Amount (RT_RAA) .................................................... 363|
|D.30.1 Calculation Inputs for RT_RAA ................................................................... 363|

||D.30.2 Intermediate Calculations for RT_RAA ....................................................... 365|
|---|---|
|D.31|Real-Time MVP Distribution (RT_ MVP_DIST) ....................................................... 367|
||D.31.1 Calculation Inputs for RT_MVP_DIST ........................................................ 367|
||D.31.2 Intermediate Calculations for RT_MVP_DIST ............................................ 367|
||D.31.3 Charge Type Calculation for RT_MVP_DIST ............................................. 368|
|D.32|Real-Time Ramp Capability Amount (RT_RC_AMT)............................................... 369|
||D.32.1 Calculation Inputs for RT_RC_AMT ........................................................... 369|
||D.32.2 Intermediate Calculations for RT_RC_AMT ................................................ 369|
||D.32.3 Charge Type Calculations for RT_RC_AMT ............................................... 370|
|D.33|Real-Time Schedule 49 Cost Distribution Amount (RT_SCHD_49_DIST) ............... 371|
||D.33.1 Calculation Inputs for RT_SCHD_49_DIST ................................................ 373|
||D.33.2 Intermediate Calculations for RT_SCHD_49_DIST .................................... 375|
||D.33.3 Charge Type Calculation for RT_SCHD_49_DIST ..................................... 382|
|D.34|Real-Time Short-Term Reserve Amount (RT_ASM_STR) ...................................... 383|
||D.34.1 Calculation Inputs for RT_ASM_STR ......................................................... 383|
||D.34.2 Intermediate Calculations for RT_ASM_STR ............................................. 383|
||D.34.3 Charge Type Calculation for RT_ASM_STR .............................................. 383|
|D.35|Short-Term Reserve Cost Distribution Amount (RT_ASM_STR_DIST) ................... 385|
||D.35.1 Calculation Inputs for RT_ASM_STR_DIST ............................................... 385|
||D.35.2 Intermediate Calculations for RT_ASM_STR_DIST ................................... 386|
||D.35.3 Charge Type Calculation for RT_ASM_STR_DIST .................................... 388|
|D.36|Short-Term Reserve Deployment Failure Charge Amount (RT_ASM_STRDFC) .... 389|
||D.36.1 Calculation Inputs for RT_ASM_STRDFC .................................................. 389|
||D.36.2 Intermediate Calculations for RT_ASM_STRDFC ...................................... 389|
||D.36.3 Charge Type Calculation for RT_ASM_STRDFC ....................................... 389|
|D.37|Real-Time Storage as Transmission Only Asset Amount (RT_SATOA) .................. 391|
||D.37.1 Calculation Inputs for RT_SATOA .............................................................. 391|
||D.37.2 Intermediate Calculations for RT_SATOA .................................................. 391|
||D.37.3 Charge Type Calculation for RT_SATOA ................................................... 391|
|**E.** **Refer**|**ences...................................................................................................................... 393**|
|**F.**<br>**Discl**|**aimer ....................................................................................................................... 393**|

## Market Settlements 5 Minute Calculation Guide MS-OP-029-r61 Effective Date: NOV-11-2026

|**G.** **Revision History ............................................................................................................. 393**|
|---|
|**List of Exhibits:**|
|Exhibit A.3-1: Day-Ahead Charge Type Names ........................................................................14|
|Exhibit A.3-2: Financial Transmission Rights Charge Type Names ...........................................15|
|Exhibit A.3-3: Real-Time Charge Type Names ..........................................................................15|
|Exhibit A.4-1: Charge Determinant Names ................................................................................17|
|Exhibit A.5-1: Charge Type Subscripts ......................................................................................32|

## **A. Market Settlement Calculations**

## **A.1 Purpose**

The Market Settlement Calculations Guide defines how MISO calculates the Day-Ahead Energy and Operating Reserve, Real-Time Energy and Operating Reserve, and Financial Transmission Rights (FTRs) Market Charge Types. A Charge Type is a generic term that refers to both charges and credits for participants. This guide defines all Charge Types, how they are calculated, the calculation determinants (including those that are available to participants), and how the calculations are rounded.

For each calendar day, MISO provides every MP and Asset Owner (AO) a daily summary statement that shows the cash flow impact of each Charge Type for each Operating Day settled during that calendar day. The MP summary statement is a summation of their registered AO summary statements. For additional information on summary statements and how individual Settlement Statements tie to summary statements, please refer to the Market Settlement Process defined in the Market Settlements BPM.

Every time an Operating Day is settled, MISO provides each AO with separate DayAhead, Real-Time, and FTR market Settlement Statements. These Settlement Statements display Charge Type daily totals, the dollar change in each Charge Type per settlement, and determinants for validating the Charge Type.

The guide is organized into separate Day-Ahead, FTR and Real-Time sections to correspond to Charge Types on each of three market Settlement Statements.

## **A.2 Scope**

These calculations apply to the Operating Days after January 5, 2009

## **A.3 Charge Type Overview**

Charge Types represent specific credits and charges as authorized by the Tariff. Each Settlement Statement has separately defined Charge Types.

Settlement Charge Type totals are provided at a daily aggregate level for participants for each Operating Day settled. Depending on the Charge Type, they may be calculated

hourly and summed to a daily total, or they may be calculated on a daily interval. All daily totals are rounded to the nearest cent.

Each Operating Day is settled a minimum of four times and may be settled additional times as deemed necessary by MISO. Charge Types are fully calculated every time an Operating Day is settled, with the results displayed on the Settlement Statement as the "Total." For invoicing purposes, all Settlement Statements display the original calculated Charge Type total value, with each subsequent settlement displaying any calculated difference between the current and the prior calculated settlement.

### **A.3.1 Day-Ahead Charge Types**

The following Charge Types are utilized in the Day-Ahead Settlement Statements.

**Exhibit A.3-1: Day-Ahead Charge Type Names**

|**Day-Ahead Charge Type Name**|**Acronym**|
|---|---|
|Day-Ahead Asset Energy Amount|DA_ASSET_EN|
|Day-Ahead Financial Schedule Congestion Amount|DA_FIN_CG|
|Day-Ahead Financial Schedule Loss Amount|DA_FIN_LS|
|Day-Ahead Market Administration Amount|DA_ADMIN|
|Day-Ahead Schedule 24 Allocation Amount|DA_SCHD_24_ALC|
|Day-Ahead Non-Asset Energy Amount|DA_NASSET_EN|
|Day Ahead Congestion Rebate on Carved-Out Grandfathered Agreements|DA_GFACO_RBT_CG|
|Day Ahead Losses Rebate on Carved-Out Grandfathered Agreements|DA_GFACO_RBT_LS|
|Day Ahead Congestion Rebate on Option B Grandfathered Agreements|DA_GFAOB_RBT_CG|
|Day Ahead Losses Rebate on Option B Grandfathered Agreements|DA_GFAOB_RBT_LS|
|Day Ahead Ramp Capability Amount|DA_RC_AMT|
|Day-Ahead Revenue Sufficiency Guarantee Distribution Amount|DA_RSG_DIST|
|Day-Ahead Revenue Sufficiency Guarantee Make Whole Payment Amount|DA_RSG_MWP|
|Day-Ahead Virtual Energy Amount|DA_VIRT_EN|
|Day-Ahead Regulation Amount|DA_ASM_REG|
|Day-Ahead Spinning Reserve Amount|DA_ASM_SPIN|
|Day-Ahead Supplemental Reserve Amount|DA_ASM_SUPP|
|Day-Ahead Short-Term Reserve Amount|DA_ASM_STR|

### **A.3.2 Financial Transmission Rights Charge Types**

The following Charge Types are utilized in the FTR Settlement Statements.

**Exhibit A.3-2: Financial Transmission Rights Charge Type Names**

|**FTR Charge Type Name**|**Acronym**|
|---|---|
|Financial Transmission Rights Hourly Allocation Amount|FTR_HR_ALC|
|Financial Transmission Rights Market Administration Amount|FTR_ADMIN|
|Financial Transmission Rights Monthly Allocation Amount|FTR_MN_ALC|
|Financial Transmission Rights Transaction Amount|FTR_TXN|
|Financial Transmission Rights Yearly Allocation Amount|FTR_YR_ALC|
|Financial Transmission Rights Monthly Transaction Amount|FTR_MO_TXN|
|Financial Transmission Rights Full Funding Guarantee Amount|FTR_FFG|
|Financial Transmission Rights Guarantee Uplift Amount|FTR_GUL|
|Financial Transmission Rights Annual Transaction Amount|FTR_ARR_FTR_TXN|
|Auction Revenue Rights Transaction Amount|FTR_ARR_ARR_TXN|
|Auction Revenue Rights Infeasible Uplift Amount|FTR_ARR_INF_UPL|
|Auction Revenue Rights Stage 2 Distribution Amount|FTR_ARR_STG2_DIST|

### **A.3.3 Real-Time Charge Types**

The following Charge Types are utilized in the Real-Time Settlement Statements.

**Exhibit A.3-3: Real-Time Charge Type Names**

|**Real-Time Charge Type Name**|**Acronym**|
|---|---|
|Real-Time Asset Energy Amount|RT_ASSET_EN|
|Real-Time Distribution of Losses Amount|RT_LOSS_DIST|
|Real-Time Financial Schedule Congestion Amount|RT_FIN_CG|
|Real-Time Financial Schedule Loss Amount|RT_FIN_LS|
|Real Time Congestion Rebate on Carved-Out Grandfathered<br>Agreements|RT_GFACO_RBT_CG|
|Real Time Losses Rebate on Carved-Out Grandfathered Agreements|RT_GFACO_RBT_LS|
|Real-Time Market Administration Amount|RT_ADMIN|
|Real-Time Schedule 24 Allocation Amount|RT_SCHD_24_ALC|
|Real-Time Schedule 24 Distribution Amount|RT_SCHD_24_DIST|
|Real-Time Miscellaneous Amount|RT_MISC|

|**Real-Time Charge Type Name**|**Acronym**|
|---|---|
|Real-Time Net Inadvertent Distribution Amount|RT_NI_DIST|
|Real-Time Non-Asset Energy Amount|RT_NASSET_EN|
|Real-Time Ramp Capability Amount|RT_RC_AMT|
|Real Time Revenue Neutrality Uplift Amount|RT_RNU|
|Real-Time Revenue Sufficiency Guarantee First Pass Distribution<br>Amount|RT_RSG_DIST1|
|Real-Time Revenue Sufficiency Guarantee Make Whole Payment<br>Amount|RT_RSG_MWP|
|Real-Time Price Volatility Make Whole Payment|RT_PV_MWP|
|Real-Time Virtual Energy Amount|RT_VIRT_EN|
|Real-Time Regulation Amount|RT_ASM_REG|
|Real-Time Spinning Reserve Amount|RT_ASM_SPIN|
|Real-Time Supplemental Reserve Amount|RT_ASM_SUPP|
|Regulation Cost Distribution Amount|RT_ASM_REG_DIST|
|Spinning Reserve Cost Distribution Amount|RT_ASM_SPIN_DIST|
|Supplemental Reserve Cost Distribution Amount|RT_ASM_SUPP_DIST|
|Real Time Excessive Deficient Energy Deployment Charge Amount|RT_ASM_EXE_DFE_DEP|
|Non-Excessive Energy Amount|RT_ASM_NXE|
|Excessive Energy Amount|RT_ASM_EXE|
|Net Regulation Adjustment Amount|RT_ASM_NRGA|
|Contingency Reserve Deployment Failure Charge Amount|RT_ASM_CRDFC|
|Real-Time Demand Response Allocation Uplift|RT_DRR_UPL|
|Real-Time Resource Adequacy Auction Amount|RT_RAA|
|Real-Time MVP Distribution|RT_ MVP_DIST|
|Real-Time Storage as Transmission Only Asset Amount|**RT_SATOA**|
|Real-Time Schedule 49 Cost Distribution Amount|RT_SCHD_49_DIST|
|Real-Time Short-Term Reserve Amount|RT_ASM_STR|
|Short-Term Reserve Cost Distribution Amount|RT_ASM_STR_DIST|
|Short-Term Reserve Deployment Failure Charge Amount|RT_ASM_STRDFC|

## **A.4 Determinant Overview**

Determinants are calculation components shown on Settlement Statements that enable verification of Charge Types. There are two types of determinants provided on Settlement Statements: 1) public, and 2) private. Public determinants are nonconfidential Charge Type calculation components. This data is available to all participants and represents charge rates or market wide totals needed by participants for verifying Charge Types. Private determinants represent confidential participant data related only to individual participants. Cleared transactions and cleared virtual schedule data are examples of private determinants. Participants have access to all public data, and only individual private data.

MISO provides as many determinants as possible while maintaining each participant's confidentiality. For some Charge Types, this confidentiality requirement limits the disclosure of determinants that enable participants to fully validate their charges and credits. An example would be a market wide charge to all Load based on a participant's Load Ratio Share (LRS). Although the participant knows their own Load volume, they do not have access to the volume of all other participants individually. For these situations, MISO provides the total market wide volume in lieu of confidential individual participant volumes.

### **A.4.1 Determinants**

The following table lists all Charge Type determinants shown on statements.

**Exhibit A.4-1: Charge Determinant Names**

|**Charge Determinant Name**|**Acronym**|
|---|---|
|Additional Regulation Mileage Volume|ADD_REG_MIL_VOL|
|Annual Cost Amount|ANNUAL_COST_AMT|
|Asset Owner Hourly Total Day-Ahead ELMP MWP Amount|AO_DA_ELMP_MWP_HR|
|AO Monthly Flow-Based Amount|AO_FLOW_BASED_AMT|
|Asset Owner Financial Transmission Rights Adjusted Profile<br>Volume|AO_FTR_ADJ_PRF|
|Financial Transmission Rights Asset Owner Monthly Shortfall<br>Amount for (MONTH):|AO_FTR_MN_SHORTFALL|
|Asset Owner Financial Transmission Rights Profile Volume|AO_FTR_PRF|

|**Charge Determinant Name**|**Acronym**|
|---|---|
|Financial Transmission Rights Asset Owner Yearly Shortfall<br>Amount for (YEAR):|AO_FTR_YR_SHORTFALL|
|Hourly Total Asset Owner Real-Time Actual Energy<br>Withdrawal Volume for an LBA|AO_LBA_AEW|
|Asset Owner Portion of Total LBA Actual Energy Withdrawal|AO_LBA_AEW_FCT|
|AO Modified Load Ratio Share Amount Within Midwest Region|AO_MDW_AMT|
|AO Annual Load Ratio Share Amount Within Midwest Region|AO_MDW_AMT_YR|
|AO Annual Modified Load Ratio Share Within Midwest Region|AO_MDW_MKT_MLRS_YR|
|AO Monthly Share of the MECSF Amount|AO_MECSF_AMT|
|AO MECSF Midwest Amount|AO_MECSF_MDW_AMT|
|AO MECSF South Amount|AO_MECSF_SO_AMT|
|Annual AO Market Midwest Amount|AO_MKT_MDW_AMT_YR|
|AO Market Midwest Percent|AO_MKT_MDW_PCT|
|Annual AO Market Midwest Percent|AO_MKT_MDW_PCT_YR|
|AO Market-wide Modified Load Ratio Share|AO_MKT_MLRS|
|AO Annual Market-wide Modified Load Ratio Share|AO_MKT_MLRS_YR|
|Annual AO Market South Amount|AO_MKT_SO_AMT_YR|
|AO Market South Percent|AO_MKT_SO_PCT|
|Annual AO Market South Percent|AO_MKT_SO_PCT_YR|
|AO Annual Sum of their MECSF Amounts|AO_MKT_WIDE_AMT_YR|
|AO Modified Load Ratio Share Within Midwest Region|AO_MLRS_MDW|
|AO Modified Load Ratio Share Within South Region|AO_MLRS_SO|
|AO Modified Load Ratio Share Amount Within South Region|AO_SO_AMT|
|AO Annual Load Ratio Share Amount Within South Region|AO_SO_AMT_YR|
|AO Annual Modified Load Ratio Share Within South Region|AO_SO_MKT_MLRS_YR|
|DA & RT Combined Regulation Amount|ASM_REG|
|ASM Regulation Exemption Flag|ASM_REG_DIST_EXEMPT|
|Day Ahead & Real Time Regulation Distribution Rate|ASM_REG_DIST_RATE|
|Regulation Distribution Volume|ASM_REG_DIST_VOL|
|Hourly Regulation GFA Distribution Rate|ASM_REG_GFA_DIST_RATE|
|DA & RT Combined Spinning Reserve Amount|ASM_SPIN|
|ASM Spinning Exemption Flag|ASM_SPIN_DIST_EXEMPT|

|**Charge Determinant Name**|**Acronym**|
|---|---|
|Day Ahead & Real Time Spinning Reserve Distribution Rate|ASM_SPIN_DIST_RATE|
|Spinning Reserve Distribution Volume|ASM_SPIN_DIST_VOL|
|Hourly Spinning Reserve GFA Distribution Rate|ASM_SPIN_GFA_DIST_RATE|
|ASM Short-Term Exemption Flag|ASM_STR_DIST_EXEMPT|
|Day Ahead & Real Time Short-Term Reserve Distribution Rate|ASM_STR_DIST_RATE|
|Short-Term Reserve Distribution Volume|ASM_STR_DIST_VOL|
|Hourly Short-Term Reserve GFA Distribution Rate|ASM_STR_GFA_DIST_RATE|
|DA & RT Combined Supplemental Reserve Amount|ASM_SUPP|
|ASM Supplemental Exemption Flag|ASM_SUPP_DIST_EXEMPT|
|Day Ahead & Real Time Supplemental Reserve Distribution<br>Rate|ASM_SUPP_DIST_RATE|
|Supplemental Reserve Distribution Volume|ASM_SUPP_DIST_VOL|
|Hourly Supplemental Reserve GFA Distribution Rate|ASM_SUPP_GFA_DIST_RATE|
|Constraint Management Charge Distribution|ATC_CMC_RATE|
|Schedule 24 Distribution Monthly Operating Cost amount for<br>LBA|BA_SCHED_24_DIST_MN_OP_CS<br>T|
|Local Balancing Authority Losses Volume|CA_LOSS|
|CMC Deviation Volume|CMC_DEV_VOL|
|Constraint Management Distribution|CMC_DIST|
|Contingency Reserve Deployment Shortfall Volume|CRD_SHORT|
|Hourly Day-Ahead Market Administration Amount|DA_ADMIN_HR|
|Day-Ahead Market Administration Volume|DA_ADMIN_VOL|
|Day-Ahead As Offered Make Whole Payment|DA_ASOF_MWP|
|Day-Ahead Asset Energy Amount|DA_ASSET_EN_HR|
|Hourly Day-Ahead Unit Control Status for Must-Run<br>Resources|DA_CONTROL_STATUS|
|Day-Ahead Hourly Price Sensitive Demand Bid ELMP MWP<br>Amount|DA_DB_ELMP_MWP|
|Day-Ahead Down Ramp Capability Market Clearing Price|DA_DRC_MCP|
|Day-Ahead Down Ramp Capability Volume|DA_DRC_VOL|
|Day-Ahead Economic Maximum|DA_ECON_MAX|
|Hourly Day-Ahead ELMP MWP Distribution Amount|DA_ELMP_MWP_DIST_HR|
|Day-Ahead Electric Storage Resource Rebate|DA_ESR_REBATE|

|**Charge Determinant Name**|**Acronym**|
|---|---|
|Day-Ahead Financial Schedule Volume|DA_FIN|
|Day-Ahead Financial Schedule Congestion Amount|DA_FIN_CG_HR|
|Day-Ahead Financial Schedule Loss Amount|DA_FIN_LS_HR|
|Day-Ahead Carved Out GFA Transaction Volume|DA_GFACO|
|Day-Ahead Congestion Rebate on Carved-Out Grandfathered<br>Agreement Transaction Amounts|DA_GFACO_RBT_CG_HR|
|Day-Ahead Losses Rebate on Carved-Out Grandfathered<br>Agreement Transaction Amounts|DA_GFACO_RBT_LS_HR|
|Day-Ahead Valid Option B GFA Transaction Volume|DA_GFAOB|
|Day-Ahead Congestion Rebate on Option B Grandfathered<br>Agreement Financial Schedules|DA_GFAOB_RBT_CG_HR|
|Day-Ahead Losses Rebate on Option B Grandfathered<br>Agreement Financial Schedules|DA_GFAOB_RBT_LS_HR|
|Day-Ahead IMM Make Whole Payment|DA_IMM_MWP|
|Day-Ahead Asset Mitigated Volume for a Resource Asset|DA_IMM_RSG_MWH|
|Day-Ahead Congestion Component of Locational Marginal<br>Price|DA_LMP_CG|
|Day-Ahead Locational Marginal Price|DA_LMP_EN|
|Day-Ahead Loss Component of Locational Marginal Price|DA_LMP_LS|
|Hourly Day-Ahead Margin Assurance Preservation Payment|DA_MAP_HR|
|Day Ahead Mileage Potential Make-Whole Payment|DA_MIL_POT_MWP|
|Day-Ahead Non-Asset Energy Amount|DA_NASSET_EN_HR|
|Day-Ahead Non Voltage and Local Reliability Revenue<br>Sufficiency Guarantee Distribution Amount|DA_NVLR_RSG_DIST_HR|
|Day-Ahead Physical Schedule Volume|DA_PHYS|
|Day-Ahead Hourly Product Substitution|DA_PROD_SUB_FL|
|Day-Ahead Ramp Capability Amount|DA_RC_AMT_HR|
|Day Ahead Regulation Market Clearing Price|DA_REG_MCP|
|Day Ahead Regulation Volume|DA_REG_VOL|
|Day Ahead Regulation For Spinning Reserve Volume|DA_REG_SPIN_VOL|
|Hourly Daily Day-Ahead Revenue Sufficiency Guarantee<br>Credit Amount|DA_RSG_ASSET_CR_HR|
|Day-Ahead Revenue Sufficiency Guarantee Distribution<br>Amount|DA_RSG_DIST_HR|

|**Charge Determinant Name**|**Acronym**|
|---|---|
|Day-Ahead Revenue Sufficiency Guarantee Distribution<br>Volume|DA_RSG_DIST_VOL|
|Day-Ahead Revenue Sufficiency Guarantee Distribution<br>Exemption|DA_RSG_DIST_XMPT|
|Day-Ahead Revenue Sufficiency Guarantee Eligibility|DA_RSG_ELIGIBILITY|
|Day-Ahead Mitigated RSG Production Cost Amount|DA_RSG_MIT_PC|
|Day-Ahead Revenue Sufficiency Guarantee Make Whole<br>Payment Amount|DA_RSG_MWP_HR|
|Day-Ahead RSG Production Cost Amount|DA_RSG_PC|
|Day-Ahead Asset Schedule Volume|DA_SCHD|
|Day Ahead Spinning Reserve Market Clearing Price|DA_SPIN_MCP|
|Day Ahead Spinning Reserve Volume|DA_SPIN_VOL|
|Day Ahead Short-Term Reserve Market Clearing Price|DA_STR_MCP|
|Day Ahead Short-Term Reserve Volume|DA_STR_VOL|
|Day Ahead Supplemental Reserve Market Clearing Price|DA_SUPP_MCP|
|Day Ahead Cleared Supplemental Reserve Volume|DA_SUPP_VOL|
|Day Ahead Total Regulation Volume|DA_TOT_REG_VOL|
|Day Ahead Unused Margin|DA_UNUSED_MARGIN|
|Day-Ahead Up Ramp Capability Market Clearing Price|DA_URC_MCP|
|Day-Ahead Up Ramp Capability Volume|DA_URC_VOL|
|Day-Ahead Virtual Energy Amount|DA_VIRT_EN_HR|
|Day-Ahead MWP Asset Credit for Voltage and Local Reliability<br>Payable by a Discrete LBA|DA_VLR_LBA_ASSET_CR|
|Day-Ahead Voltage and Local Reliability Revenue Sufficiency<br>Guarantee Distribution Amount|DA_VLR_RSG_DIST_HR|
|Day-Ahead Net Virtual Schedule Volume|DA_VSCHD|
|Day Ahead Energy Contribution|DAMAP_EN_CON|
|Day Ahead Regulation Reserve Contribution|DAMAP_REG_CON|
|Day Ahead Spinning Reserve Contribution|DAMAP_SPIN_CON|
|Day Ahead Short-Term Reserve Contribution|DAMAP_STR_CON|
|DDC Deviation Volume|DDC_DEV_VOL|
|Real-Time Nodal Deviation Exemption|DEV_EXEMPT|

|**Charge Determinant Name**|**Acronym**|
|---|---|
|Hourly Total Day-Ahead Dispatchable Interchange Schedule<br>ELMP MWP|DISP_ELMP|
|Hourly Total Day-Ahead Wheel-In Dispatchable Interchange<br>Schedule MWP Amount|DISP_WI_ELMP|
|Hourly Total Day-Ahead Wheel-Out Dispatchable Interchange<br>Schedule MWP Amount|DISP_WO_ELMP|
|Demand Response Reduction Volume|DRR_ADJ_MTR|
|Hourly Emergency Demand Resource Volume|EDR_VOL|
|Electric Storage Resource Retail Flag|ESR_RETAIL_FL|
|Failure Mileage Performance Test Flag|FMPTF|
|Hourly Forced-Off Asset Flag|FOA_FL|
|Hourly Forced-Off Asset Non-Excessive Energy Eligibility Flag|FOA_NXE_FL|
|Hourly Forced-Off Asset Load Shed|FOA_LOAD_SHED|
|Financial Transmission Rights Market Administration Amount|FTR_ADMIN_HR|
|Financial Transmission Rights Hourly Allocation Amount|FTR_HR_ALC_HR|
|Monthly FTR Allocation of Excess Congestion Fund Occurred:|FTR_MN_ALC_FL|
|Financial Transmission Rights Transaction Record|FTR_TXN_RECORD|
|Yearly FTR Allocation of Excess Congestion Fund Occurred:|FTR_YR_ALC_FL|
|Generation Performance Volume|GEN_PERF|
|Generation Set Point Volume|GEN_SP|
|Option B Grandfathered Agreement Average Loss Rate<br>Percentage|GFA_AVG_LOSS_PCT|
|IMM Mitigated Make Whole Payment Tolerance Amount:|IMM_MIT_MWP_TOL_AMT|
|IMM Mitigated Make Whole Payment Tolerance Percentage:|IMM_MIT_MWP_TOL_PCT|
|IMM RSG MITIGATION|IMM_RSG_MITIGATION|
|MISO Total JOA Uplift Amount|JOA_MISO_UPLIFT|
|Hourly Total Real-Time Actual Energy Withdrawal Volume for<br>an LBA|LBA_AEW|
|Hourly Load Modifying Resource Volume|LMR_VOL|
|Loss Pool to MISO Losses Distribution Factor at Loss Pool|LP_FCT|
|Real-Time Distribution Factor for an Asset Owner in a Loss<br>Pool|LP_LRS_FCT|
|Nodal Exemption of Withdrawal from Load Ratio Share|LRS_XMPT|

|**Charge Determinant Name**|**Acronym**|
|---|---|
|Annual Non-Binding Import Percent for the Midwest Region|MDW_NB_IMP_PCT_YR|
|Monthly Excess Congestion Settlement Factor|MECSF_PCT|
|Monthly Excess Congestion Settlement Amount|MECSF_AMT|
|Midwest Import Percent|MIDWEST_IMP_PCT|
|Failure Mileage Performance Test Charge Amount|MIL_CHARGE_AMT|
|MISO Excessive Deficient Deployment Charge Allocation Rate|MISO_ASM_EXE_DFE_DEP_RT|
|Hourly Regulation Cost Distribution Volume for MISO|MISO_ASM_REG_DIST_VOL|
|MISO Constraint Management Charge Distribution|MISO_CMC_DIST|
|Hourly Total MISO Day-Ahead ELMP MWP Amount|MISO_DA_ELMP_MWP|
|MISO Day-Ahead Non Voltage and Local Reliability RSG<br>MWP Amount|MISO_DA_NVLR_RSG_MWP|
|MISO Day-Ahead Revenue Sufficiency Guarantee Distribution<br>Volume|MISO_DA_RSG_DIST_VOL|
|DDC_Rate|MISO_DDC_RATE|
|Hourly Real-Time EDEDC Uplift amount for Failure Mileage<br>Performance Test for MISO|MISO_EDEDC_FMPT_UPL|
|Hourly Real-Time EDEDC Uplift amount for Regulating<br>Reserves for MISO|MISO_EDEDC_REG_UPLIFT|
|MISO Real-Time Failure Mileage Performance Test Uplift|MISO_FMPT_UPL|
|MISO Total FTR Shortfall Amount for<Month>:|MISO_FTR_MN_SHORTFALL|
|MISO Total FTR Shortfall Amount for<Year>:|MISO_FTR_YR_SHORTFALL|
|MISO Total of Loss Rebates on Carved-Out GFAs|MISO_GFACO_LS_RBT|
|MISO Total Day-Ahead Losses Rebate on Option B<br>Grandfathered Agreement Financial Schedules|MISO_GFAOB_LS_RBT|
|MISO Loss Surplus Amount|MISO_LOSS_SURPLUS|
|Asset Owner to MISO Load Ratio Share Factor|MISO_LRS_FCT|
|MISO Hourly Real Time Mileage Compensation Uplift|MISO_MIL_COMP_UPL|
|MISO Accumulated Excess Congestion<Month>:|MISO_MN_CG_FND|
|MISO Hourly Total Net Inadvertent Cost|MISO_NI|
|Real Time Price Volatility Make Whole Payment Uplift Amt|MISO_PV_MWP_UPLIFT|
|Hourly Regulation Reserve GFA Distribution Volume|MISO_RT_ASM_REG_GFA_SELL<br>ER_DIST_VOL|
|Total Carved-Out GFA Congestion Rebate Distribution<br>Amount|MISO_RT_GFACO_DIST|

|**Charge Determinant Name**|**Acronym**|
|---|---|
|MISO Total of Loss Rebates on Carved-Out GFAs|MISO_RT_GFACO_LS_RBT|
|MISO Real-Time Option B Grandfathered Agreement<br>Congestion Rebate Dist Amount|MISO_RT_GFAOB_DIST|
|MISO Total of Loss Rebates on Option B GFAs|MISO_RT_GFAOB_LS_RBT|
|Hourly MISO Real-Time Revenue Sufficiency Guarantee First<br>Pass Distribution Rate|MISO_RT_RSG_DIST_RATE|
|Hourly MISO Real-Time RSG First Pass Distribution Volume|MISO_RT_RSG_DIST_VOL|
|MISO Hourly Real-Time RSG Second Pass Distribution<br>Amount|MISO_RT_RSG_DIST2|
|Hourly MISO Real-Time Revenue Sufficiency Guarantee Make<br>Whole Payment Amount|MISO_RT_RSG_MWP|
|MISO Real Time Schedule 24 Distribution Amount|MISO_RT_SCHD_24_DIST|
|MISO Total Schedule 24 Distribution Monthly Operating Cost|MISO_SCHED_24_DIST_MN_OP_<br>CST|
|MISO Short-Term Reserve Deployment Failure Uplift|MISO_STRDFC_UPLIFT|
|MISO Hourly Real Time Total Mileage Uplift|MISO_TOT_MIL_UPL|
|MISO Voltage and Local Reliability Charge Distribution<br>Amount|MISO_VLR_DIST|
|MISO Voltage and Local Reliability Charge Maximum Dispatch<br>Volume|MISO_VLR_MAX_DSP_VOL|
|MISO Accumulated Excess Congestion<Year>:|MISO_YR_CG_FND|
|Monthly Cost Amount|MONTHLY_COST_AMT|
|Hourly Day-Ahead Must-Run Resource ELMP MWP|MR_ELMP_MWP|
|Hourly Day-Ahead Must-Run Resource ELMP MWP Eligibility<br>Flag|MR_MWP_ELIG_FL|
|Non-Binding Import Amount|NB_IMPORT_AMT|
|Non-Binding Percent Factor|NB_IMPORT_PCT|
|Net Benefit Price Threshold for Demand Response|NBPT|
|Notification Deadline Financial Schedule Volume|NDL_FIN|
|Notification Deadline Physical Schedule Volume|NDL_PHYS|
|Non-dispatchable Resource Forecast|NDL_NDSP_FCST|
|Daily Net Inadvertent Distribution Factor by Asset Owner|NI_DIST_FCT|
|Percent CPNode in Reserve Zone|PCT_CPN_IN_ZN|
|Percent of Interface CPNode in the Midwest Region|PCT_INT_IN_ MDW|

|**Charge Determinant Name**|**Acronym**|
|---|---|
|Percent of Interface CPNode in the South Region|PCT_INT_IN_ SO|
|Regulation Pre-Order 888 Flag|PRE_888_REG|
|Spinning Pre-Order 888 Flag|PRE_888_SPIN|
|Supplemental Pre-Order 888 Flag|PRE_888_SUPP|
|Auction Clearing Price|RA_ACP|
|Zonal Benefit Rate|RA_BNFT_RATE|
|Fixed Resource Adequacy Plan for Planning Reserve Margin<br>Requirement|RA_FRAP_PRMR|
|Fixed Resource Adequacy Plan for Zonal Resource Credit|RA_FRAP_ZRC|
|Planning Reserve Margin Requirement|RA_PRMR|
|AO Planning Resource Netting Amount|RA_PR_NET_AO|
|EDC Planning Resource Netting Amount|RA_PR_NET_EDC|
|Zonal Resource Credit|RA_ZRC|
|Regional Directional Transfer (RDT) Excess Congestion|RDT_EXCESS_CONG|
|Generation Regulation Down Volume|REG_DN|
|Regulating Mileage Undeployed Amount|REG_MIL_UNDP_AMT|
|Undeployed Regulating Mileage Volume|REG_MIL_UNDP_VOL|
|Generation Regulation Up Volume|REG_UP|
|MISO Revenue Inadequacy Uplift|RI_UPLIFT|
|Ramp Rate Factor|RR_FCT|
|Actually Withdrawing Energy|RSG_AWE|
|Real-Time Electric Storage Resource Rebate|RT_ESR_REBATE|
|Real-Time Mileage Total Make-Whole Payment|RT_MIL_TOT_MWP|
|Real-Time Revenue Sufficiency Guarantee Exemption Flag|RSG_XMPT|
|Real-Time Metered Actual Volume|RT_ACT_MTR|
|Real-Time Residual Load Volume|RT_ADJ_MTR|
|Real-Time Market Administration Amount|RT_ADMIN_HR|
|Real-Time Market Administration Volume|RT_ADMIN_VOL|
|Real-Time Metered Alternate Volume|RT_ALT_MTR|

|**Charge Determinant Name**|**Acronym**|
|---|---|
|Real Time Excessive Deficient Energy Deployment Charge<br>Amount|RT_ASM_EXE_DFE_DEP|
|Excessive Deficient Energy Deployment Charge for Regulation<br>Mileage Amount|RT_ASM_EXE_DFE_DEP_MIL_HR|
|Excessive Deficient Energy Deployment Charge for Regulating<br>Reserve Capacity Amount|RT_ASM_EXE_DFE_DEP_REG_H<br>R|
|Hourly Regulation GFA Distribution Volume|RT_ASM_REG_GFA_SELLER_DIS<br>T_VOL|
|Hourly Spinning Reserve GFA Distribution Volume|RT_ASM_SPIN_GFA_SELLER_DI<br>ST_VOL|
|Short-Term Reserve Deployment Failure Charge|RT_ASM_STRDFC_CPN|
|Real-Time Short-Term Reserve Amount|RT_ASM_STR_CPN|
|Hourly Short-Term Reserve GFA Distribution Volume|RT_ASM_STR_GFA_SELLER_DIS<br>T_VOL|
|Hourly Supplemental Reserve GFA Distribution Volume|RT_ASM_SUPP_GFA_SELLER_DI<br>ST_VOL|
|Real-Time As Offered Make Whole Payment|RT_ASOF_MWP|
|Real-Time Asset Energy Amount|RT_ASSET_EN_HR|
|Real-Time Metered Billable Volume|RT_BLL_MTR|
|Hourly Real-Time Contingency Reserve Deployment Failure<br>Charge Uplift Amount|RT_CRDFC_UPLIFT|
|Real-Time ELMP Make Whole Payment for EAR Wheel-Out<br>Schedule|RT_DB_ELMP_MWP|
|Real-Time Down Ramp Capability Market Clearing Price|RT_DRC_MCP|
|Real Time Dispatch Target for Energy|RT_DSP_TARG_EN|
|Real-Time Financial Schedule Volume|RT_FIN|
|Real-Time Financial Schedule Congestion Amount|RT_FIN_CG_HR|
|Real-Time Financial Schedule Loss Amount|RT_FIN_LS_HR|
|Real-Time Carved Out GFA Transaction Volume|RT_GFACO|
|Real-Time Congestion Rebate on Carved-Out Grandfathered<br>Agreement Transaction Amounts|RT_GFACO_RBT_CG_HR|
|Real-Time Losses Rebate on Carved-Out Grandfathered<br>Agreement Transaction Amounts|RT_GFACO_RBT_LS_HR|
|Real-Time IMM Make Whole Payment|RT_IMM_MWP|
|Real-Time Asset Mitigated Volume for a Resource Asset|RT_IMM_RSG_MWH|

|**Charge Determinant Name**|**Acronym**|
|---|---|
|Real-Time Congestion Component of Locational Marginal<br>Price|RT_LMP_CG|
|Real-Time Locational Marginal Price|RT_LMP_EN|
|Real-Time Loss Component of Locational Marginal Price|RT_LMP_LS|
|Real-Time LMP for Deployment Period|RT_LMP_STRDP|
|Real-Time Distribution of Losses Amount|RT_LOSS_DIST_HR|
|Real-Time Maximum Dispatchable Volume|RT_MAX_DSP|
|Real-Time Mileage Potential Make-Whole Payment|RT_MIL_POT_MWP|
|Real-Time Minimum Dispatchable Volume|RT_MIN_DSP|
|Real-Time Miscellaneous Record|RT_MISC_RECORD|
|Real-Time Physical Transaction Volume|RT_PHYS|
|Real Time Dispatch Interval Product Substitution|RT_PROD_SUBST_FL|
|Hourly Real-Time Price-Volatility Make Whole Payment<br>Amount|RT_PV_MWP_HR|
|Real-Time Ramp Capability Amount|RT_RC_AMT_HR|
|Real Time Regulating Reserve Availability Cost|RT_REG_AC|
|Real-Time Regulation Mileage Market Clearing Price|RT_REG_MIL_MCP|
|Real Time Regulation Reserve Mitigated Availability Cost|RT_REG_MIT_AC|
|Real Time Revenue Neutrality Uplift Amount|RT_RNU_HR|
|Real Time RSG Credit Amount for a Generation Resource<br>Asset|RT_RSG_ASSET_CR_HR|
|Real-Time RSG First Pass Distribution Volume|RT_RSG_DIST_VOL|
|Real-Time Revenue Sufficiency Guarantee First Pass<br>Distribution Amount|RT_RSG_DIST1_HR|
|Real-Time Revenue Sufficiency Guarantee Eligibility|RT_RSG_ELIGIBILITY|
|Real-Time Mitigated RSG Production Cost Amount|RT_RSG_MIT_PC|
|Real-Time Revenue Sufficiency Guarantee Make Whole<br>Payment Amount|RT_RSG_MWP_HR|
|Real-Time RSG Production Cost Amount|RT_RSG_PC|
|Real-Time Short-Term Reserve Adjustment Amount|RT_RSG_STRADJ_REV|
|Real-Time Short-Term Reserve Amount|RT_RSG_STR_REV|
|Midwest AO Monthly RT Sched 49 Cost Distribution Amount|RT_SCHD_49_DIST_MDW|
|Midwest AO RT Sched 49 Cost Dist Resettlement Amount|RT_SCHD_49_DIST_MDW_RS|

|**Charge Determinant Name**|**Acronym**|
|---|---|
|Midwest AO Annual RT Schedule 49 Cost Distribution Amount|RT_SCHD_49_DIST_MDW_YR|
|South AO Monthly RT Schedule 49 Cost Distribution Amount|RT_SCHD_49_DIST_SO|
|South AO RT Sched 49 Cost Dist Resettlement Amount|RT_SCHD_49_DIST_SO_RS|
|South AO Annual RT Schedule 49 Cost Distribution Amount|RT_SCHD_49_DIST_SO_YR|
|Real Time Spinning Reserve Availability Cost|RT_SPIN_AC|
|Real Time Spinning Reserve Market Clearing Price|RT_SPIN_MCP|
|Real Time Spinning Reserve Mitigated Availability Cost|RT_SPIN_MIT_AC|
|Real Time Short-Term Reserve Market Clearing Price|RT_STR_MCP|
|Real Time Short-Term Reserve Volume|RT_STR_MW|
|Real Time Supplemental Reserve Availability Cost|RT_SUPP_AC|
|Real Time Supplemental Reserve Market Clearing Price|RT_SUPP_MCP|
|Real Time Supplemental Reserve Mitigated Availability Cost|RT_SUPP_MIT_AC|
|Real-Time Unused Margin|RT_UNUSED_MARGIN|
|Real-Time Up Ramp Capability Market Clearing Price|RT_URC_MCP|
|Real-Time Virtual Energy Amount|RT_VIRT_EN_HR|
|Real-Time MWP Asset Credit for VLR Payable by a Given<br>LBA|RT_VLR_LBA_ASSET_CR|
|Real-Time Net Down Ramp Capability|RTN_DRC_VOL|
|Real-Time Net Regulating Reserve for Spinning Reserve<br>Substitution|RTN_REG_SPIN_VOL|
|Real-Time Net Short-Term Reserve Volume|RTN_STR_VOL|
|Real-Time Net Up Ramp Capability Volume|RTN_URC_VOL|
|Real-Time Hourly Offer Revenue Sufficiency Guarantee<br>Payment|RTORSGP_HR|
|Schedule 24 Allocation Rate|SCHD_24_ALC_RATE|
|Administrative Charge Daily Exemption|SCHEDULE_17_ASSET|
|Annual Non-Binding Import Percent for the South Region|SO_NB_IMP_PCT_YR|
|South Import Percent|SOUTH_IMP_PCT|
|Short-Term Reserve Deployment Shortfall|STR_SHORTFALL_MW|
|Hourly ELMP MWP Amount for Day-Ahead Wheel-Out “UP-to-<br>TUC”Interchange Schedule|TUC_WO_ELMP_MWP|
|Hourly ELMP MWP Amount for Day-Ahead Wheel-In “UP-to-<br>TUC”Interchange Schedule|TUC_WI_ELMP_MWP|

|**Charge Determinant Name**|**Acronym**|
|---|---|
|Hourly ELMP MWP Amount for Day-Ahead Wheel-Through<br>“UP-to-TUC”Interchange Schedule|TUC_WT_ELMP_MWP|
|Hourly Total Day-Ahead “UP-to-TUC” Interchange Schedule<br>MWP Amount|TUC_ELMP_MWP|
|Hourly Virtual Transaction ELMP MWP Amount|VIRT_ELMP_MWP|
|Voltage and Local Reliability Allocation Factor|VLR_ALC_FCT|
|Real-Time RSG Distribution Amount for Voltage and Local<br>Reliability|VLR_DIST|

## **A.5 Calculations Overview**

Each Charge Type has an explanation describing the basic characteristics of the charge along with its formula. The formula section is broken down into the following three components:

- 1) **_Calculation Inputs_** – Calculation Inputs are data determinants needed to perform the Charge Type calculation. Some of these inputs are directly provided by participants while others are provided by the Physical Scheduling System (WebTrans), Day-Ahead and Real-Time System (DART), and the FTR System. Calculation Inputs that are provided to participants on Settlement Statements are referred to as determinants.

- 2) **_Intermediate Calculations_** – Intermediate Calculations show how the building block data components are assembled into the larger complex components that are used in the Charge Type. The purpose of the Intermediate Calculations is to break down the calculation into easier to understand components. Intermediate Calculation results that are provided to participants on Settlement Statements are also referred to as determinants.

- 3) **_Charge Type Calculation_** – The Charge Type Calculation is the last mathematical formula for the Charge Type. The final Charge Type total is displayed on the Settlement Statement as a daily Operating Day total.

Throughout the calculation guide, the following notations are applied to determinants where the determinant is on the statements or rounded.

An asterisk (*) denotes a billing determinant that is displayed on an AO’s statement. A double asterisk (**) denotes a determinant that is displayed on an AO’s 5-minute interval statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM.

A subscript “i” represents a dispatch interval level calculation component.

Within the formula sections of the Charge Types there are defined values with subscripts. These subscripts are not displayed on the Settlement Statements and are used in this guide to improve understanding. The following table displays the subscripts used:

**Exhibit A.5-1: Charge Type Subscripts**

|**Subscript Abbreviation**|**Full Description**|
|---|---|
|AO|For an Asset Owner|
|AO-Assets|All Asset Owner Assets|
|AO-CN|Asset Owner Commercial Pricing Node|
|AO-FG|Asset Owner held Flowgate Rights|
|AO-FTR|Asset Owner held FTRs|
|AO-GEN|Asset Owner Generation|
|AO-LP|Asset Owner related to a Loss Pool.|
|AO-Phys-Transaction|Asset Owner Interchange Schedules including External<br>Asynchronous Resources (EARs) Wheel_Out schedule|
|AO-Schedules|Asset Owner Schedules|
|AO-Transactions|Asset Owner Transactions|
|Asset|Generation, Load Zone, and Demand Response Resource<br>Assets|
|Asset Owner|Asset Owner|
|Asset Owner-FTR|All Asset Owner held FTRs|
|Asset Owner-Schedules|All Schedules for an Asset Owner|
|AO-Phys-Transactions|All Interchange Schedules including External Asynchronous<br>Resources (EARs) Wheel-Out schedule for an Asset Owner|
|BA|Local Balancing Authority|
|BA-Assets|All Assets in a Local Balancing Authority|
|Buyer|Asset Owner Buyer|
|CP|Commitment Period|
|DP|Delivery Point Commercial Pricing Node|
|FG|Flowgate|
|Gen_Assets|All generation assets for an Asset Owner.|
|GFAOB_Buyer|GFA Option B Buyer|
|GFAOB_Seller|GFA Option B Seller|
|H|All hours of the calendar day|
|Hr-Asset|All Hours per Asset|
|Interface Commercial Pricing<br>Nodes|Only at Interface Commercial Pricing Nodes|

|**Subscript Abbreviation**|**Full Description**|
|---|---|
|Interval|Dispatch Interval level data|
|i|Dispatch Interval level data|
|JOA-FG|JOA related Flowgates|
|LP|Loss Pool|
|MISO|Midwest Independent System Operator (all of MISO)|
|MISO-FTR|All MISO held FTRs.|
|MISO_OB-FTR|MISO related FTRs for Option B Agreements|
|MISO_CO-FTR|MISO related FTRs for Carve-Out Agreements|
|Month|All days of the calendar month|
|Month-Asset Owner|All days of the calendar month per Asset Owner|
|CN|Commercial Pricing Node|
|NET|Net|
|PK_TYP|Peak Type (indicating on-peak or off-peak)|
|Pseudo-Buyer|Buyer for Pseudo Transaction Volume|
|Pseudo-Seller|Seller for Pseudo Transaction Volume|
|Schedule|Schedules|
|Seller|Asset Owner Seller|
|SI|Sink Commercial Pricing Node|
|SO|Source Commercial Pricing Node|
|Transactions|Transactions|
|Transactions-CN|Transactions with the same Commercial Pricing Node|
|ZN|Zone|

Throughout the calculation guide, the following universal mathematical functions are used.

ABS The mathematical absolute of the value within the succeeding set of parentheses. IF The “IF” logical statement is a conditional test and returns one value if a condition you specify evaluates to TRUE and another value if it evaluates

||to FALSE. { An example of the IF ( logical_test, THEN value_if_true,<br>ELSE value_if_false) }|
|---|---|
|MAX|The mathematical maximum of the series of numbers in the succeeding<br>parentheses.|
|MIN|The mathematical minimum of the series of numbers in the succeeding<br>parentheses.|

Throughout the calculation guide the summation sign appears as the symbol "Σ." The summation sign indicates the function is a summation of the elements of the equation listed within the parenthesis located to the right of the symbol. If the summation sign is subscripted, then the summation is performed for each equation for each of the subscripted elements.

For example, the following equation indicates to sum Schedule A and Schedule B for all Hours.

ΣH ( Schedule_A + Schedule_B ) = 15

|Schedule_A Hour|Schedule_A Value|
|---|---|
|1|1|
|2|1|
|3|1|
|4|1|
|5|1|

|Schedule_B Hour|Schedule_B Value|
|---|---|
|1|2|
|2|2|
|3|2|
|4|2|
|5|2|

## **B. Day-Ahead Charge Types**

## **B.1 Day-Ahead Asset Energy Amount (DA_ASSET_EN)**

The Day-Ahead Asset Energy Amount represents an AO's total Day-Ahead net energy cost (or credit) associated with their asset related Commercial Pricing Nodes for an Operating Day. The Day-Ahead Asset Energy Amount is the net energy costs for an AO from its assets and transactions at those assets. The hourly charge or credit is a result of the net energy volume the AO scheduled at the asset multiplied by the Locational Marginal Price (LMP) for that node. The hourly amounts are summed to determine a daily total. Virtual Schedule energy obligations and their charge/credit are calculated separately from this Charge Type.

There is only one Day-Ahead Asset Schedule per asset. The Day-Ahead Asset Schedule is the direct result of the MP providing Bids and Offers into the Day-Ahead Energy and Operating Reserve Market that get lifted by MISO. MPs can only submit Bids and Offers for their own assets.

Financial Schedules (FBTs) may be scheduled between Commercial Pricing Nodes. The MP entering FBTs with MISO determines whether the transaction is for the DayAhead or Real-Time Energy and Operating Reserve Market along with the Source, Sink, and Delivery Point. When the seller of an FBT has the source defined at a Commercial Pricing Node where they own an asset, the energy volume for the transaction is settled in this Charge Type. When the buyer of an FBT has the sink defined at a Commercial Pricing Node where they own an asset, the energy volume for the transaction is settled in this Charge Type.

It is the MP’s responsibility to create a new Financial Schedule contract when the existing Asset to Asset Owner relationship changes in an existing Financial Schedule contract. If the Asset to Asset Owner relationship changes during a Commercial Model update, the existing Financial Schedule contract is no longer valid and subsequent Financial Schedules for that particular contract are invalid.

Carved-Out Grandfathered Agreement (GFA) transaction energy sourced or sunk at the AO's Asset is settled in this Charge Type.

The Day-Ahead Asset Energy Amount, including billing determinants, is displayed on the Day-Ahead Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Day-Ahead statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM.

### **Settlement of Option B Related Day-Ahead FBTs**

There are three types of Day-Ahead FBTs:

- IBS - Refers to the standard FBTs.

- Option B GFA (GFAOB) - Refers to the standard type of GFAOB related FBTs. These transactions have both the “Pre 888 Congestion Flag” and the “Pre 888 Loss Flag” equal to “B”. GFAOB transaction volumes are validated hourly, receive full congestion rebates, and are rebated half the losses charged or credited. Load served by the standard GFAOB transactions are not eligible for Real-Time Losses Rebate.

- GFAOB Expanded Congestion Cost Hedge (ECCH) - A type of GFAOB. The ECCH provides participants with a congestion hedge in Narrowly Constrained Areas (NCA) of the market. These transactions have the “Pre 888 Congestion Flag” equal to “B” and the “Pre 888 Loss Flag” equal to “N”. ECCH transaction volumes are validated hourly, receive full congestion rebates, and do not receive any loss rebates. Load served by ECCH GFAOB transactions are eligible for Real-Time Losses Rebate.

### **IBS FBTs**

IBS FBTs can exist between any two AOs at any of the following Commercial Pricing Nodes types: Hubs (HUB), Interface (INT), Generation (GND), Load Zone (LZN), Demand Response Resource (DRR) and Aggregate Generation (FXD).

### **GFAOB FBTs**

GFAOB FBTs are used specifically for MPs with a MISO recognized GFAOB who have chosen Section 38.8.3.b. (Option B) of the Tariff. MISO defines the transaction buying and selling AO, the source and sink Commercial Pricing Node, and the transaction (contract) date range per a participant's GFA. The transaction buyer and seller are unable to change any transaction parameter except for the hourly transaction volume, which must be provided prior to the close of the Day-Ahead Energy and Operating Reserve Market. Option B Grandfathered FBTs can only occur in the Day-Ahead Energy and Operating Reserve Market between the following Commercial Pricing Nodes:

- A generation source and a Load Zone,

- A generation source and an Interface Commercial Pricing Node, or

- An Interface Commercial Pricing Node and a Load Zone.

All Option B (GFA or ECCH) Asset to Asset Owner relationships are validated during the settlement process. If the Asset to Asset Owner relationship changes during a commercial model update, the existing Financial Schedule contract is no longer valid and subsequent Financial Schedules for that particular contract are invalid. It is the Market Participant’s responsibility to inform MISO that a new Option B Financial Schedule contract needs to be created to replace the existing Financial Schedule contract to reflect the current Asset to Asset Owner relationship.

All GFAOB FBT hourly volumes are validated prior to settlement. The validation process verifies the scheduled volume of GFAOB FBTs do not exceed the available generation supply and Load consumption. Validations are performed only once and one transaction invalidation cannot then make another transaction valid.

- GFAOB FBT sellers must provide sufficient supply volume for all their transactions with a generation asset or with Interchange Schedules (PBTs).

When the GFAOB FBT seller is supplying the volume from a generation asset, the generation volume supplied is verified to be equal to or greater than the sum of all their GFAOB FBTs sold from that generation asset for the Hour. If the generation volume is less than the total GFAOB FBT volume

being supplied, then all the AO's GFAOB FBT volumes that are being supplied by that generation source for that Hour are reduced to zero.

When the GFAOB FBT seller is supplying one or more GFA FBTs from one or more PBTs where they are the seller, the total PBT volume supplied is verified to be equal to or greater than the sum of all their GFAOB FBTs sold from that Commercial Pricing Node for the Hour. The volume comparison at the Commercial Pricing Node is made only with PBTs where the AO is the seller and is not netted against any PBTs where the AO may be the buyer. If the PBT volume is less than the total GFAOB FBT volume at a Commercial Pricing Node in the Hour, then all the AO's GFAOB FBTs at the Commercial Pricing Node for the Hour are reduced to zero.

For validations associated with a Combined Cycle and Cross Compound registered generation asset, the validation is performed at the aggregate Commercial Pricing Node. All generation and GFAOB FBT volumes at any individual generation asset are rolled up to the aggregate node for the Combined Cycle and Cross Compound Asset. This allows individual offered and cleared Generators to supply a GFAOB at the aggregate Commercial Pricing Node.

- GFAOB FBT buyers must fully consume all transaction volume at a Load Zone asset (asset withdrawal volume and cleared virtual Bid volume) or through PBTs.

When the GFAOB FBT buyer is consuming the volume at a Load Zone asset, the Load Zone asset volume consumption is verified to be equal to or greater than the sum of all their GFA FBTs provided to that Load Zone asset for the Hour. The Load Zone asset volume is equal to the cleared energy withdrawal for the asset (injections are ignored) and the net cleared energy virtual megawatts withdrawn at the asset (injections are ignored) by the AO of the Asset. If the Load Zone asset volume is less than the total GFAOB FBT volume, then all the AO's GFAOB FBT volume that is being provided to that Load Zone asset for that Hour is reduced to zero.

When the GFAOB FBT buyer is consuming the volume of one or more GFAOB FBTs with one or more PBTs where they are the buyer, the total PBT volume consumed is verified to be equal to or greater than the sum of all their GFAOB FBTs provided to that Commercial Pricing Node for the Hour. The volume comparison at the Commercial Pricing Node is made only with PBTs where the AO is the buyer and is not netted against any PBTs where the AO may be the seller. If the PBT volume is less than the total GFAOB FBT volume at a Commercial Pricing Node in the Hour, then all the AO's GFAOB FBTs at the Commercial Pricing Node for the Hour are reduced to zero.

### **GFAOB ECCH FBTs**

Option B ECCH FBTs are used specifically for MPs defined per Section 43.2.6 of the Tariff. MISO defines the transaction buying and selling AO, the source and sink Commercial Pricing Node, and the transaction (contract) date range. The transaction buyer and seller are unable to change any transaction parameter except for the hourly transaction volume, which must be provided prior to the close of the Day-Ahead Energy and Operating Reserve Market. Option B ECCH FBTs can only occur in the Day-Ahead Energy and Operating Reserve Market between the following Commercial Pricing Nodes:

- A generation source and a Load Zone,

- A generation source and an Interface Commercial Pricing Node, or

- An Interface Commercial Pricing Node and a Load Zone.

All Option B ECCH FBT hourly volumes are validated prior to settlement. The validation process verifies the scheduled volume of Option B ECCH FBTs do not exceed the available generation supply and Load consumption. Validations are performed only once and one transaction invalidation cannot then make another transaction valid.

- Option B ECCH FBT sellers must provide sufficient supply volume for all their transactions with a generation asset or with PBTs.

When the Option B ECCH FBT seller is supplying the volume from a generation asset, the generation volume supplied is verified to be equal to or

greater than the sum of all their Option B ECCH FBTs sold from that generation asset for the Hour. If the generation volume is less than the total Option B ECCH FBT volume being supplied, then all the AO's Option B ECCH FBT volumes that are being supplied by that generation source for that Hour are reduced to zero.

When the Option B ECCH FBT seller is supplying one or more ECCH FBTs from one or more PBTs where they are the seller, the total PBT volume supplied is verified to be equal to or greater than the sum of all their Option B ECCH FBTs sold from that Commercial Pricing Node for the Hour. The volume comparison at the Commercial Pricing Node is made only with PBTs where the AO is the seller and is not netted against any PBTs where the AO may be the buyer. If the PBT volume is less than the total Option B ECCH FBT volume at a Commercial Pricing Node in the Hour, then all the AO's Option B ECCH FBTs at the Commercial Pricing Node for the Hour are reduced to zero.

For validations associated with a Combined Cycle and Cross Compound registered generation asset, the validation is performed at the aggregate Commercial Pricing Node. All generation and Option B ECCH FBT volumes at any individual generation asset are rolled up to the aggregate node for the Combined Cycle and Cross Compound Asset. This allows individual offered and cleared Generators to supply an Option B ECCH at the aggregate Commercial Pricing Node.

- Option B ECCH FBT buyers must fully consume all transaction volume at a Load Zone asset (asset withdrawal volume and cleared virtual Bid volume) or through PBTs.

When the Option B ECCH FBT buyer is consuming the volume at a Load Zone asset, the Load Zone asset volume consumption is verified to be equal to or greater than the sum of all their ECCH FBTs provided to that Load Zone asset for the Hour. The Load Zone asset volume is equal to the cleared energy withdrawal for the asset (injections are ignored) and the net cleared

energy virtual megawatts withdrawn at the asset (injections are ignored) by the AO of the Asset. If the Load Zone asset volume is less than the total Option B ECCH FBT volume, then all the AO's Option B ECCH FBT volume that is being provided to that Load Zone asset for the that Hour is reduced to zero.

When the Option B ECCH FBT buyer is consuming the volume of one or more Option B ECCH FBTs with one or more PBTs where they are the buyer, the total PBT volume consumed is verified to be equal to or greater than the sum of all their Option B ECCH FBTs provided to that Commercial Pricing Node for the Hour. The volume comparison at the Commercial Pricing Node is made only with PBTs where the AO is the buyer and is not netted against any PBTs where the AO may be the seller. If the PBT volume is less than the total Option B ECCH FBT volume at a Commercial Pricing Node in the Hour, then all the AO's Option B ECCH FBTs at the Commercial Pricing Node for the Hour are reduced to zero.

### **B.1.1 Day-Ahead Option B Financial Schedule Validation**

*DA_FINGFAOB_Buyer

<u>Hourly Day-Ahead Option B (GFA or ECCH) FBT Volume at a Commercial Pricing Node where the AO is the Transaction Buyer (MWh);</u> the Buyer is defined as the AO that receives the FBT volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value.

*DA_FINGFAOB_Seller

<u>Hourly Day-Ahead Option B (GFA or ECCH) FBT Volume at a</u>

<u>Commercial Pricing Node where the AO is the Transaction Seller (MWh);</u> the Seller is defined as the AO that supplies the FBT volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value.

DA_PHYSBuyer

<u>Hourly Day-Ahead PBT Volume where the AO is the Transaction Buyer</u> (MWh); a Buyer is defined as an AO that receives energy from MISO, at a MISO defined Interface Commercial Pricing Node, for export out of MISO. The transaction volume is always presented as a positive value.

DA_PHYSSeller

<u>Hourly Day-Ahead PBT Volume where the AO is the Transaction Seller</u> (MWh); a Seller is defined as an AO that supplies energy to MISO, at a

MISO defined Interface Commercial Pricing Node, for import into MISO. The transaction volume is always presented as a positive value.

*DA_SCHD <u>Hourly Day-Ahead Asset Schedule Volume (MWh); the Day-Ahead Asset</u> Schedule Volume is the market cleared offered generation, bid Load or offered DRR schedule by asset. A positive schedule represents a Load obligation and a negative schedule represents a supply obligation. There can be only a single schedule per asset. *DA_VSCHD <u>Hourly Day-Ahead Net Virtual Schedule Volume at a Commercial Pricing Node (MWh); for an AO. The Day-Ahead Net Virtual Schedule Volume is</u> the net Day-Ahead Energy and Operating Reserve Market cleared Bid and Offered Virtual Schedule volume by AO by Commercial Pricing Node by hour. A positive volume represents a net Load obligation and a negative volume represents a net supply obligation. ESR_RETAIL_FL <u>ESR Retail Flag (flag); for a ESR Commercial Pricing Node. The flag is</u> set to 1 when the ESR is subject to retail rates per Attachment HHH of the MISO Tariff. TOTAL_DA_PHYS_CNBuyer <u>Total Hourly Day-Ahead PBT Volume per AO per Commercial Pricing Node where the AO is the transaction buyer (MWh).</u> = ΣTransactions-CN ( DA_PHYSBuyer  )

TOTAL_GFA_FIN_CNGFAOB_Buyer

<u>Total Hourly Day-Ahead GFA FBT Volume per AO per Commercial Pricing Node where the AO is the transaction buyer</u> (MWh). = ΣTransactions-CN ( DA_FINGFAOB_Buyer  )

LD_ZONE_ASSET_VOL

Hourly Day-Ahead Asset Withdrawal Volume for Validating Option B (GFA or ECCH) transaction (MWh); at a Commercial Pricing Node where the AO is the Option B Transaction Buyer and where the AO owns the Load Asset. A Load Zone AO may use cleared net Day-Ahead virtual bids in conjunction with their cleared withdrawal volume to validate Option B transactions. Only cleared asset withdrawal volumes and net cleared virtual bid (withdrawal) volumes are used to validate the buyer side Option B transaction at an Asset. = IF {   AO owns the Asset

THEN [   MAX (   DA_SCHD ,   0   )   +   MAX (   DA_VSCHD , 0   )  ] , ELSE 0   }

DA_FIN_INT_GFA_BUYER

<u>Hourly Day-Ahead Option B (GFA or ECCH) FBT Intermediate Validated Volume (MWh); at a Commercial Pricing Node where the AO is the</u> Transaction Buyer. The equation represents a single validated transaction at a single Commercial Pricing Node. The consumption volume of the Load Zone asset, or all the bought PBT volumes, at a Commercial Pricing Node is verified to be equal to or greater than the supplied Option B FBT Volume by the AO. When an asset is consuming the GFAOB transaction volume, there cannot be any Day-Ahead PBT volume. Likewise when the GFAOB transaction volume is being consumed by Day-Ahead PBTs, there cannot be any Day-Ahead Asset Schedule volume. This equation is performed for each AO Option B FBT where the AO is the transaction buyer. The following calculation is performed for each AO at each Commercial Pricing Node.

- = IF { [ ( LD_ZONE_ASSET_VOL   +   TOTAL_DA_PHYS_CNBuyer )  >= TOTAL_GFA_FIN_CNGFAOB_Buyer   ], THEN   DA_FINGFAOB_Buyer , ELSE   0  }

TOTAL_DA_PHYS_CNSeller <u>Total Hourly Day-Ahead PBT Volume per AO per Commercial Pricing Node where the AO is the transaction seller (MWh).</u>

= ΣTransaction-CN ( DA_PHYSSeller  )

TOTAL_GFA_FIN_CNGFAOB_Seller

<u>Total Hourly Day-Ahead Option B (GFA or ECCH) FBT Volume per AO per Commercial Pricing Node where the AO is the transaction seller (MWh).</u> = ΣTransaction-CN ( DA_FINGFAOB_Seller )

DA_FIN_INT_GFA_SELLER <u>Hourly Day-Ahead Option B (GFA or ECCH) FBT Intermediate Validated Volume (MWh); at a Commercial Pricing Node where the AO is the</u>

Transaction Seller. The equation represents a single validated transaction at a single Commercial Pricing Node. The supplied volume of the generation asset (in absolute value), or all the sold PBT volumes, at a Commercial Pricing Node is verified to be equal to or greater than the consumed Option B FBT volume by the AO. When an asset is supplying the GFAOB transaction volume, there cannot be any Day-Ahead PBT volume. Likewise when the GFAOB transaction volume is being supplied by Day-Ahead PBTs, there cannot be any Day-Ahead Asset Schedule volume. This equation is performed for each AO Option B FBT where the AO is the transaction seller. The following calculation is performed for each AO at each Commercial Pricing Node.

= IF [   (   {   ABS [   MIN (   0 ,   DA_SCHD   )   ]   + TOTAL_DA_PHYS_CNSeller   }   >=

TOTAL_GFA_FIN_CNGFAOB_Seller   ),   THEN   DA_FINGFAOB_Seller , ELSE   0    ]

*DA_GFAOBBuyer <u>Hourly Day-Ahead Valid Option B (GFA or ECCH) FBT Volume (MWh);</u> at a Commercial Pricing Node where the AO is the Transaction Buyer. The equation represents a single validated transaction at a single Commercial Pricing Node. A GFAOB FBT can be invalidated due to the transaction seller not having sufficient supply volume. = IF [   (   DA_FIN_INT_GFA_SELLER   =   0   ) ,   0 , DA_FIN_INT_GFA_BUYER   ]

- *DA_GFAOBSeller

<u>Hourly Day-Ahead Valid Option B (GFA or ECCH) FBT Volume (MWh);</u> at a Commercial Pricing Node where the AO is the Transaction Seller. The equation represents a single intermediate validated transaction at a single Commercial Pricing Node. An Option B FBT can be invalidated due to the transaction buyer not having sufficient Load volume. = IF [   (   DA_FIN_INT_GFA_BUYER   =   0   ) ,   0 , DA_FIN_INT_GFA_SELLER   ]

### **B.1.2 Calculation Inputs for DA_ASSET_EN**

*DA_FINBuyer

<u>Hourly Day-Ahead IBS FBT Volume at a Commercial Pricing Node where the AO is the Transaction Buyer and owns an Asset at the Commercial Pricing Node (MWh); the Buyer is defined as the AO that</u> receives the FBT volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value. Note these FBTs will display on the settlement statement along with the AOs Assets. If the AO is both the buyer and seller, the FBT will be listed for each end of the transaction.

*DA_FINSeller <u>Hourly Day-Ahead IBS FBT Volume at a Commercial Pricing Node where the AO is the Transaction Seller and owns an Asset at the</u>

<u>Commercial Pricing Node (MWh); the Seller is defined as the AO that</u> supplies the FBT volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. Note these FBTs will display on the settlement statement along with the AOs Assets. If the AO is both the buyer and seller, the FBT will be listed for each end of the transaction.

*DA_GFACOBuyer <u>Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO is the buyer and owns an Asset at the Commercial Pricing Node (MWh);</u> a transaction related to a contract that has been specifically classified as a Grandfathered Carved-Out Transaction. The buyer is defined as the AO that receives the transaction volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value. Note these transactions will display on the settlement statement along with the AOs Assets. If the AO is both the buyer and seller, the transaction will be listed once for each end of the transaction. *DA_GFACOSeller <u>Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO is the seller and owns an Asset at the Commercial Pricing Node (MWh);</u> a transaction related to a contract that has been specifically classified as a Grandfathered Carved-Out Transaction. The seller is defined as the AO that provides the transaction volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. Note these transactions will display on the settlement statement along with the AOs Assets. If the AO is both the buyer and seller, the transaction will be listed once for each end of the transaction. *DA_GFAOBBuyer <u>Hourly Day-Ahead Valid Option B (GFA or ECCH) FBT Volume (MWh);</u> at a Commercial Pricing Node where the AO is the Transaction Buyer. The equation represents a single validated transaction at a single Commercial Pricing Node. An Option B FBT can be invalidated due to the transaction seller not having sufficient supply volume. Please refer to the previously defined calculation definition of this component. *DA_GFAOBSeller <u>Hourly Day-Ahead Valid Option B (GFA or ECCH) FBT Volume (MWh);</u> at a Commercial Pricing Node where the AO is the Transaction Seller. The equation represents a single intermediate validated transaction at a single Commercial Pricing Node. An Option B FBT can be invalidated due to the transaction buyer not having sufficient Load volume. Please refer to the previously defined calculation definition of this component. *DA_LMP_EN <u>Hourly Day-Ahead LMP ($/MWh); at a Commercial Pricing Node. The</u> Day-Ahead Energy and Operating Reserve Market clearing price for Energy at a given Commercial Pricing Node in the Transmission Provider Region, which is equivalent to the marginal cost of serving demand at the Commercial Pricing Node. The Day-Ahead LMP includes the Marginal Congestion Component (MCC) and the Marginal Losses Component (MLC).

*NBPT <u>Hourly Modeled Net Benefit Price Threshold ($); a market wide price</u> threshold modeled to represent the Hourly LMP price in which Demand Response Resources become beneficial to the Market.

*DA_SCHD

<u>Hourly Day-Ahead Asset Schedule Volume (MWh); the Day-Ahead Asset</u> Schedule Volume is the market cleared offered generation, bid Load or offered DRR schedule by asset. A positive schedule represents a Load obligation and a negative schedule represents a supply obligation. There can be only a single schedule per asset.

DA_DRRII_SCHD_VOL

Hourly Day-Ahead DRR II Schedule Volume (MWh); the calculated volume representing injection for a DRR II Resource in the Day-Ahead. This injection volume for the DRR II is calculated as minus one times the difference between the Day-Ahead dispatch maximum and the DayAhead Schedule withdrawal bid volume for the DRR II Resource. = ( DA_ECON_MAX -  DA_SCHD ) * -1

*DA_ECON_MAX

Hourly Day-Ahead Economic Maximum Volume (MWh); the maximum dispatchable offer volume for a generation asset.

### **B.1.3 Intermediate Calculations for DA_ASSET_EN**

DA_FIN_ASSET_VOLSeller

<u>The Total Hourly Day-Ahead FBT load obligation volume for an AO at a single Commercial Pricing Node where the AO is sourcing (supplying) FBTs and owns an Asset at the Commercial Pricing Node (MWh); this</u> calculation is only performed for Commercial Pricing Nodes where the AO has a generation, Load Zone, or DRR asset.

= ΣTransactions-CN ( DA_FINSeller )   +   ΣTransactions-CN (DA_GFAOBSeller )

DA_FIN_ASSET_VOLBuyer

<u>The Total Hourly Day-Ahead FBT supply obligation volume for an AO at a single Commercial Pricing Node where the AO is sinking (receiving) FBT and owns an Asset at the Commercial Pricing Node (MWh); this</u> calculation is only performed for Commercial Pricing Nodes where the AO has a generation, Load Zone, or DRR asset.

- = [   ΣTransactions-CN ( DA_FINBuyer )   +   ΣTransactions-CN ( DA_GFAOBBuyer )   ] *   ( -1 )

DA_GFACO_ASSET_VOLSeller <u>The Total Hourly Carved-Out GFA Transaction Volume for an AO at a single Commercial Pricing Node where the AO is sourcing (supplying) the transactions and owns an Asset at the Commercial Pricing Node</u> (MWh); this calculation is only performed for Commercial Pricing Nodes where the AO has a generation, Load Zone, or DRR asset. = ΣTransactions-CN ( DA_GFACOSeller )

DA_GFACO_ASSET_VOLBuyer <u>The Total Hourly Carved-Out GFA Transaction Volume for an AO at a single Commercial Pricing Node where the AO is sinking (receiving) the transactions and owns an Asset at the Commercial Pricing Node (MWh);</u> this calculation is only performed for Commercial Pricing Nodes where the AO has a generation, Load Zone, or DRR asset.

= ΣTransactions-CN ( DA_GFACOBuyer )   *   ( -1 )

DA_ASSET_VOL

<u>Hourly Day-Ahead Asset Volume (MWh); for an AO. This calculation</u> represents the sum of all schedules and transactions, including surrogate injection volumes for DRR II Resources, for a Commercial Pricing Node for the AO. This equation is performed for all Commercial Pricing Nodes where the AO has a generation, Load Zone, or DRR asset. The result represents the AO's total hourly net energy volume at each of their assets.

   - = DA_SCHD   +  DA_DRRII_SCHD_VOL +   DA_FIN_ASSET_VOLSeller +   DA_FIN_ASSET_VOLBuyer   + DA_GFACO_ASSET_VOLSeller   + DA_GFACO_ASSET_VOLBuyer

- *DA_ESR_REBATE <u>Electric StorageResource Rebate for DA Volumes; for a Commercial Pricing</u>

Node. The amount rebated to an Asset Owner for withdrawals which are subject to retail rates per Attachment HHH of the MISO Tariff,

If ESR_RETAIL_FL = ’Y’ THEN If DA_SCHD > 0 THEN = (DA_SCHD * -1) * DA_LMP ELSE  0

*DA_LMP_EN_DRR <u>Demand Response Resource Hourly Day-Ahead LMP ($/MWh); at a</u> Demand Response Resource Commercial Pricing Node. Demand Response Resource’s price when Day Ahead LMP is equal or greater than the Net Benefits Price Threshold. =IF DA_LMP_EN_DRR < NBPT THEN 0 ELSE DA_LMP_EN_DRR

### **B.1.4 Charge Type Calculation for DA_ASSET_EN**

*^DA_ASSET_EN_HR

<u>Hourly Day-Ahead Asset Energy Amount ($); for an AO. This calculation</u> is only performed for Commercial Pricing Nodes where the AO has a generation, Load Zone, or DRR asset. The result represents the AO's total hourly charge or credit for all their assets and is rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

= ΣCN [ ( DA_ASSET_VOL   *   DA_LMP_EN   ) + DA_ESR_REBATE ] + ΣCN-DRR ( DA_ASSET_VOL   *   DA_LMP_EN_DRR)

*DA_ASSET_EN

<u>Day-Ahead Asset Energy Amount ($); for an AO. The result represents</u> the AO's total charge or credit for all their assets for the Operating Day. The formula result is displayed in dollars.

= ΣH ( DA_ASSET_EN_HR )

## **B.2 Day-Ahead Financial Schedule Congestion Amount (DA_FIN_CG)**

The Day-Ahead FBT Congestion Amount represents an AO's total FBT congestion costs and Carved-Out GFA Transaction congestion costs for an Operating Day. The amount is calculated hourly by AO for every transaction where it is buying and/or selling and then is summed to a daily total. Since transaction congestion cost is the difference between two Commercial Pricing Nodes’ congestion costs multiplied by the transaction volume, this amount can result in a charge or a credit depending upon the Commercial Pricing Nodes being settled. Day-Ahead FBT Congestion Amount is calculated on FBTs (GFAOB and IBS transaction types) and Carved-Out GFA Transactions.

Each FBT and Carved-Out GFA Transaction has the following elements defined:

- Energy source Commercial Pricing Node

- Energy sink Commercial Pricing Node

- Delivery Point Commercial Pricing Node

- Buying AO

- Selling AO

- Energy volume in megawatts

- Date including hours that it is applicable

For FBTs, the concept of a Delivery Point is incorporated to provide the parties to the transaction a location other than the source or sink where responsibility for congestion is transferred from seller to buyer. The delivery point can be any Commercial Pricing Node, including either the energy source or sink Commercial Pricing Node.

- The Day-Ahead FBT seller is responsible for the congestion charge difference between the Delivery Point and the source Commercial Pricing Node. When the Delivery Point is defined as the sink Commercial Pricing Node, the seller is responsible for the congestion between the Commercial Pricing Nodes.

- The Day-Ahead FBT buyer is responsible for the congestion charge difference between the sink and Delivery Point Commercial Pricing Node. When the Delivery Point is defined as the source Commercial Pricing Node, the buyer is responsible for the congestion between the Commercial Pricing Nodes.

For Carved-Out GFA Transactions, the Delivery Point is always the source Commercial Pricing Node and as such the transaction buyer is responsible for the congestion charge difference between the sink and source Commercial Pricing Nodes.

The Day-Ahead FBT Congestion Amount, including determinants, is displayed on the Day-Ahead Energy and Operating Reserve Market Settlement Statement.

### **Settlement of GFA Related Day-Ahead FBTs**

There are three types of Day-Ahead FBTs:

- IBS - Refers to the standard FBTs where congestion and losses are charged.

- GFAOB - Refers to the standard type of GFAOB related FBTs. These transactions have both the “Pre 888 Congestion Flag” and the “Pre 888 Loss Flag” equal to “B”. GFAOB transaction volumes are validated hourly, receive full congestion rebates, and are rebated half the losses charged or credited. Load served by the standard GFAOB transactions are not eligible for RealTime Losses Rebate.

- GFAOB ECCH - A type of GFAOB. The ECCH provides participants with a congestion hedge in NCAs of the market. These transactions have the “Pre 888 Congestion Flag” equal to “B” and the “Pre 888 Loss Flag” equal to “N”. ECCH transaction volumes are validated hourly, receive full congestion rebates, and do not receive any loss rebates. Load served by ECCH GFAOB transactions are eligible for Real-Time Losses Rebate.

### **IBS FBTs**

IBS FBTs can exist between any two AOs at any of the following Commercial Pricing Node types: Hubs (HUB), Interface (INT), Generation (GND), Load Zone (LZN), DRR and Aggregate Generation (FXD).

### **GFAOB FBTs**

GFAOB FBTs are used specifically for MPs with a MISO recognized GFAOB who have chosen Section 38.8.3.b. (Option B) of the Tariff. MISO defines the transaction buying and selling AO, the source and sink Commercial Pricing Node, and the transaction (contract) date range per a participant's GFA. The transaction buyer and seller are

unable to change any transaction parameter except for the hourly transaction volume, which must be provided prior to the close of the Day-Ahead Energy and Operating Reserve Market. Grandfathered FBTs can only occur in the Day-Ahead Energy and Operating Reserve Market between the following Commercial Pricing Nodes:

- A generation source and a Load Zone,

- A generation source and an Interface Commercial Pricing Node, or a

- An Interface Commercial Pricing Node and a Load Zone.

All GFAOB FBT hourly volumes are validated prior to settlement. The validation process verifies the scheduled volume of GFAOB FBTs do not exceed the available generation supply and Load consumption. Validations are performed only once and one transaction invalidation cannot then make another transaction valid.

- GFAOB FBT sellers must provide sufficient supply volume for all their transactions with a generation asset or through PBTs.

When the GFAOB FBT seller is supplying the volume from a generation asset, the generation volume supplied is verified to be equal to or greater than the sum of all their GFAOB FBTs sold from that generation asset for the Hour. If the generation volume is less than the total GFAOB FBT volume being supplied, then all the AO's GFAOB FBT volumes that are being supplied by that generation source for that Hour are reduced to zero.

When the GFAOB FBT seller is supplying one or more GFAOB FBTs from one or more PBTs where they are the seller, the total PBT volume supplied is verified to be equal to or greater than the sum of all their GFAOB FBTs sold from that Commercial Pricing Node for the Hour. The volume comparison at the Commercial Pricing Node is made only with PBTs where the AO is the seller and is not netted against any PBTs where the AO may be the buyer. If the PBT volume is less than the total GFAOB FBT volume at a Commercial Pricing Node in the Hour, then all the AO's GFAOB FBTs at the Commercial Pricing Node for the Hour are reduced to zero.

For validations associated with a Combined Cycle and Cross Compound registered generation asset, the validation is performed at the aggregate Commercial Pricing Node. All generation and GFAOB FBT volumes at any individual generation asset are rolled up to the aggregate node for the Combined Cycle and Cross Compound Asset. This allows individual offered and cleared Generators to supply GFAOB at the aggregate Commercial Pricing Node.

- GFAOB FBT buyers must fully consume all transaction volume with a Load Zone asset or through PBTs.

When the GFAOB FBT buyer is consuming the volume at a Load Zone asset, the Load Zone asset volume consumption is verified to be equal to or greater than the sum of all their GFAOB FBTs provided to that Load Zone asset for the Hour. If the Load Zone asset volume is less than the total GFAOB FBT volume, then all the AO's GFAOB FBT volume that is being provided to that Load Zone asset for the that Hour is reduced to zero.

When the GFAOB FBT buyer is consuming the volume of one or more GFAOB FBTs with one or more PBTs where they are the buyer, the total PBT volume consumed is verified to be equal to or greater than the sum of all their GFAOB FBTs provided to that Commercial Pricing Node for the Hour. The volume comparison at the Commercial Pricing Node is made only with PBTs where the AO is the buyer and is not netted against any PBTs where the AO may be the seller. If the PBT volume is less than the total GFAOB FBT volume at a Commercial Pricing Node in the Hour, then all the AO's GFAOB FBTs at the Commercial Pricing Node for the Hour are reduced to zero.

### **GFAOB ECCH FBTs**

Option B ECCH FBTs are used specifically for MPs defined per Section 43.2.6. of the Tariff. MISO defines the transaction buying and selling AO, the source and sink Commercial Pricing Node, and the transaction (contract) date range. The transaction buyer and seller are unable to change any transaction parameter except for the hourly transaction volume, which must be provided prior to the close of the Day-Ahead Energy and Operating Reserve Market. Option B ECCH FBTs can only occur in the Day-Ahead Energy and Operating Reserve Market between the following Commercial Pricing Nodes:

- A generation source and a Load Zone,

- A generation source and an Interface Commercial Pricing Node, or

- An Interface Commercial Pricing Node and a Load Zone.

All Option B ECCH FBT hourly volumes are validated prior to settlement. The validation process verifies the scheduled volume of Option B ECCH FBTs do not exceed the available generation supply and Load consumption. Validations are performed only once and one transaction invalidation cannot then make another transaction valid.

- Option B ECCH FBT sellers must provide sufficient supply volume for all their transactions with a generation asset or with PBTs.

When the Option B ECCH FBT seller is supplying the volume from a generation asset, the generation volume supplied is verified to be equal to or greater than the sum of all their Option B ECCH FBTs sold from that generation asset for the Hour. If the generation volume is less than the total Option B ECCH FBT volume being supplied, then all the AO's Option B ECCH FBT volumes that are being supplied by that generation source for that Hour are reduced to zero.

When the Option B ECCH FBT seller is supplying one or more ECCH FBTs from one or more PBTs where they are the seller, the total PBT volume supplied is verified to be equal to or greater than the sum of all their Option B ECCH FBTs sold from that Commercial Pricing Node for the Hour. The volume comparison at the Commercial Pricing Node is made only with PBTs

where the AO is the seller and is not netted against any PBTs where the AO may be the buyer. If the PBT volume is less than the total Option B ECCH FBT volume at a Commercial Pricing Node in the Hour, then all the AO's Option B ECCH FBTs at the Commercial Pricing Node for the Hour are reduced to zero.

For validations associated with a Combined Cycle and Cross Compound registered generation asset, the validation is performed at the aggregate Commercial Pricing Node. All generation and Option B ECCH FBT volumes at any individual generation asset are rolled up to the aggregate node for the Combined Cycle and Cross Compound Asset. This allows individual offered and cleared Generators to supply an Option B ECCH at the aggregate Commercial Pricing Node.

- Option B ECCH FBT buyers must fully consume all transaction volume at a Load Zone asset (asset withdrawal volume and cleared virtual Bid volume) or through PBTs.

When the Option B ECCH FBT buyer is consuming the volume at a Load Zone asset, the Load Zone asset volume consumption is verified to be equal to or greater than the sum of all their ECCH FBTs provided to that Load Zone asset for the Hour. The Load Zone asset volume is equal to the cleared energy withdrawal for the asset (injections are ignored) and the net cleared energy virtual megawatts withdrawn at the asset (injections are ignored) by the AO of the Asset. If the Load Zone asset volume is less than the total Option B ECCH FBT volume, then all the AO's Option B ECCH FBT volume that is being provided to that Load Zone asset for that Hour is reduced to zero.

When the Option B ECCH FBT buyer is consuming the volume of one or more Option B ECCH FBTs with one or more PBTs where they are the buyer, the total PBT volume consumed is verified to be equal to or greater than the sum of all their Option B ECCH FBTs provided to that Commercial Pricing Node for the Hour. The volume comparison at the Commercial Pricing Node

is made only with PBTs where the AO is the buyer and is not netted against any PBTs where the AO may be the seller. If the PBT volume is less than the total Option B ECCH FBT volume at a Commercial Pricing Node in the Hour, then all the AO's Option B ECCH FBTs at the Commercial Pricing Node for the Hour are reduced to zero.

### **B.2.1 Calculation Inputs for DA_FIN_CG**

*DA_FINBuyer

<u>Hourly Day-Ahead IBS FBT Volume where the AO is the Transaction Buyer (MWh); the Buyer is defined as the AO that receives the FBT</u> volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value.

*DA_FINSeller

<u>Hourly Day-Ahead IBS FBT Volume where the AO is the Transaction Seller (MWh); the Seller is defined as the AO that supplies the FBT</u> volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value.

*DA_GFACOBuyer

<u>Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO is the buyer (MWh); a transaction related to a contract that has been</u> specifically classified as a Grandfathered Carved-Out Transaction. The buyer is defined as the AO that receives the transaction volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value. If the AO is both the buyer and seller, the FBT will be listed for each end of the transaction.

*DA_GFACOSeller

<u>Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO is the seller (MWh); a transaction related to a contract that has been</u> specifically classified as a Grandfathered Carved-Out Transaction. The seller is defined as the AO that provides the transaction volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. If the AO is both the buyer and seller, the FBT will be listed for each end of the transaction.

*DA_LMP_CGSO <u>Hourly Day-Ahead Congestion Component of the LMP at the source Commercial Pricing Node ($/MWh).</u>

- *DA_LMP_CGSI

<u>Hourly Day-Ahead Congestion Component of the LMP at the sink Commercial Pricing Node ($/MWh).</u>

*DA_LMP_CGDP <u>Hourly Day-Ahead Congestion Component of the LMP at the Delivery Point Commercial Pricing Node ($/MWh).</u>

### **B.2.2 Intermediate Calculations for DA_FIN_CG**

DA_GFAOBBuyer <u>Hourly Day-Ahead Valid Option B (GFA or ECCH) FBT Volume (MWh);</u> where the AO is the Transaction Buyer. The equation represents a single validated transaction at a single Commercial Pricing Node. Please refer to the previously defined calculation definition of this component. DA_GFAOBSeller <u>Hourly Day-Ahead Valid Option B (GFA or ECCH) FBT Volume (MWh);</u> where the AO is the Transaction Seller. The equation represents a single validated transaction at a single Commercial Pricing Node. Please refer to the previously defined calculation definition of this component. DA_FIN_BUY_CG <u>Hourly Total Day-Ahead Buyer FBT Congestion Charge ($); the amount</u> is the hourly total calculated congestion charge for all IBS type DayAhead FBTs where the AO is the buyer of the transaction. The buyer is defined as an AO that receives the transaction volume at the sink Commercial Pricing Node. = ΣTransactions [  ( DA_FINBuyer )  *  (  DA_LMP_CGSI  -  DA_LMP_CGDP   )  ] DA_FIN_SELL_CG <u>Hourly Total Day-Ahead Seller FBT Congestion Charge ($); the amount</u> is the hourly total calculated congestion charge for all IBS type DayAhead FBTs where the AO is the seller of the transaction. The seller is defined as an AO that supplies the transaction volume at the source Commercial Pricing Node. = ΣTransactions [  ( DA_FINSeller )  *  (  DA_LMP_CGDP  -  DA_LMP_CGSO  )  ] DA_FIN_GFAOB_BUY_CG <u>Hourly Total Day-Ahead Buyer Option B FBT Congestion Charge ($); the</u> amount is the hourly total calculated congestion charge for all Option B type Day-Ahead FBTs where the AO is the buyer of the transaction. The buyer is defined as an AO that receives the transaction volume at the sink Commercial Pricing Node. = ΣTransactions [   ( DA_GFAOBBuyer )   *   (   DA_LMP_CGSI   - DA_LMP_CGDP   )   ] DA_FIN_GFAOB_SELL_CG <u>Hourly Total Day-Ahead Seller Option B FBT Congestion Charge ($); the</u> amount is the hourly total calculated congestion charge for all Option B type Day-Ahead FBTs where the AO is the seller of the transaction. The seller is defined as an AO that supplies the transaction volume at the source Commercial Pricing Node.

= ΣTransactions [   ( DA_GFAOBSeller )   *   (   DA_LMP_CGDP   - DA_LMP_CGSO   )    ]

DA_GFACO_BUY_CG <u>Hourly Total Day-Ahead Buyer Carved-Out GFA Transaction Congestion Charge ($); the amount is the hourly total calculated congestion charge</u> for all Carved-Out GFA Transactions where the AO is the buyer of the transaction. The buyer is defined as an AO that receives the transaction volume at the sink Commercial Pricing Node.

= ΣTransactions [   ( DA_GFACOBuyer )   *   (   DA_LMP_CGSI   - DA_LMP_CGDP   )   ]

DA_GFACO_SELL_CG <u>Hourly Total Day-Ahead Seller Carved-Out GFA Transaction Congestion Charge ($); the amount is the hourly total calculated congestion charge</u> for all Carved-Out GFA Transactions where the AO is the seller of the transaction. The seller is defined as an AO that supplies the transaction volume at the source Commercial Pricing Node.

= ΣTransactions [   ( DA_GFACOSeller )   *   (   DA_LMP_CGDP   - DA_LMP_CGSO   )    ]

### **B.2.3 Charge Type Calculation for DA_FIN_CG**

*^DA_FIN_CG_HR

<u>Hourly Day-Ahead FBT Congestion Hourly Amount ($); this calculation is</u> performed for all AOs that have Day-Ahead FBTs and/or Carved-Out GFA Transactions. The result represents the AO's total hourly congestion charge or credit for all their Day-Ahead FBTs and Carved-Out GFA Transactions. The result is rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

= DA_FIN_BUY_CG +   DA_FIN_SELL_CG   + DA_FIN_GFAOB_BUY_CG +   DA_FIN_GFAOB_SELL_CG   + DA_GFACO_BUY_CG   +   DA_GFACO_SELL_CG

*DA_FIN_CG

<u>Day-Ahead FBT Congestion Amount ($); is a daily total amount due</u> MISO from an AO from all the Day-Ahead FBTs and Carved-Out GFA Transactions. The formula result is displayed in dollars. = ΣH ( DA_FIN_CG_HR )

## **B.3 Day-Ahead Financial Schedule Loss Amount (DA_FIN_LS)**

The Day-Ahead FBT Loss Amount represents an AO's total FBT loss costs and CarveOut GFA Transaction loss costs for an Operating Day. The amount is calculated hourly for each transaction buyer and seller and summed by AO into a daily total. Since transaction loss costs are the difference between two Commercial Pricing Nodes loss costs multiplied by the transaction volume, this amount can result in a charge or a credit depending upon the Commercial Pricing Nodes being settled. Day-Ahead FBT Loss Amount is calculated on FBTs (GFAOB Option B (GFA or ECCH) and IBS transaction types) and Carved-Out GFA Transactions. Each FBT and Carved-Out GFA Transaction has the following elements defined:

- Energy source Commercial Pricing Node

- Energy sink Commercial Pricing Node

- Delivery Point Commercial Pricing Node

- Buying AO

- Selling AO

- Energy volume in megawatts

- Date, including hours that it is applicable

The Delivery Point is defined as the financial location, which can also be either the source or sink, where responsibility for the cost of losses is transferred from seller to buyer. The Delivery Point can be any Commercial Pricing Node and impacts the calculation as follows:

- The seller is responsible for the loss charge difference between the Delivery Point and the source Commercial Pricing Node. When the Delivery Point is defined as the sink Commercial Pricing Node, the seller is responsible for the losses between the Commercial Pricing Nodes.

- The buyer is responsible for the loss charge difference between the sink and Delivery Point Commercial Pricing Nodes. When the Delivery Point is defined as the source Commercial Pricing Node, the buyer is responsible for losses between the Commercial Pricing Nodes.

For Carved-Out GFA Transactions, the Delivery Point is always the source Commercial Pricing Node and as such the transaction buyer is responsible for the congestion charge difference between the sink and source Commercial Pricing Node.

The Day-Ahead FBT Losses Amount, including determinants, is displayed on the DayAhead Energy and Operating Reserve Market Settlement Statement.

### **Settlement of GFA Related Day-Ahead FBTs**

There are three types of Day-Ahead FBTs:

- IBS - Refers to the standard FBTs where congestion and losses are charged.

- GFAOB - Refers to the standard type of GFAOB related FBTs. These transactions have both the “Pre 888 Congestion Flag” and the “Pre 888 Loss Flag” equal to “B”. GFAOB transaction volumes are validated hourly, receive full congestion rebates, and are rebated half the losses charged or credited. Load served by the standard GFAOB transactions are not eligible for RealTime Losses Rebate.

- GFAOB ECCH - A type of GFAOB transaction. The ECCH provides participants with a congestion hedge in NCAs of the market. These transactions have the “Pre 888 Congestion Flag” equal to “B” and the “Pre 888 Loss Flag” equal to “N”. ECCH transaction volumes are validated hourly, receive full congestion rebates, and do not receive any loss rebates. Load served by ECCH GFAOB transactions are eligible for Real-Time Losses Rebate.

### **IBS FBTs**

IBS FBTs can exist between any two AOs at any of the following Commercial Pricing Nodes types: Hubs (HUB), Interface (INT), Generation (GND), Load Zone (LZN), DRR and Aggregate Generation (FXD).

### **GFAOB FBTs**

GFAOB FBTs are used specifically for MPs with a MISO recognized GFAOB who have chosen (Option B) of the Tariff. MISO defines the transaction buying and selling AO, the source and sink Commercial Pricing Node, and the transaction (contract) date range per

a participant's GFA. The transaction buyer and seller are unable to change any transaction parameter except for the hourly transaction volume, which must be provided prior to the close of the Day-Ahead Energy and Operating Reserve Market. Grandfathered FBTs can only occur in the Day-Ahead Energy and Operating Reserve Market between the following Commercial Pricing Nodes:

- A generation source and a Load Zone,

- A generation source and an Interface Commercial Pricing Node, or

- An Interface Commercial Pricing Node and a Load Zone.

All GFAOB FBT hourly volumes are validated prior to settlement. The validation process verifies the scheduled volume of GFAOB FBTs do not exceed the available generation supply and Load consumption. Validations are performed only once and one transaction invalidation cannot then make another transaction valid.

- GFAOB FBT sellers must provide sufficient supply volume for all their transactions with a generation asset or through PBTs.

When the GFAOB FBT seller is supplying the volume from a generation asset, the generation volume supplied is verified to be equal to or greater than the sum of all their GFAOB FBTs sold from that generation asset for the Hour. If the generation volume is less than the total GFAOB FBT volume being supplied, then all the AO's GFAOB FBT volumes that are being supplied by that generation source for that Hour are reduced to zero.

When the GFAOB FBT seller is supplying one or more GFAOB FBTs from one or more PBTs where they are the seller, the total PBT volume supplied is verified to be equal to or greater than the sum of all their GFAOB FBTs sold from that Commercial Pricing Node for the Hour. The volume comparison at the Commercial Pricing Node is made only with PBTs where the AO is the seller and is not netted against any PBTs where the AO may be the buyer. If the PBT volume is less than the total GFAOB FBT volume at a Commercial Pricing Node in the Hour, then all the AO's GFAOB FBTs at the Commercial Pricing Node for the Hour are reduced to zero.

For validations associated with a Combined Cycle and Cross Compound registered generation asset, the validation is performed at the aggregate Commercial Pricing Node. All generation and GFAOB FBT volumes at any individual generation asset are rolled up to the aggregate node for the Combined Cycle and Cross Compound Asset. This allows individual offered and cleared Generators to supply GFAOB at the aggregate Commercial Pricing Node.

- GFAOB FBT buyers must fully consume all transaction volume with a Load Zone asset or through PBTs.

When the GFAOB FBT buyer is consuming the volume at a Load Zone asset, the Load Zone asset volume consumption is verified to be equal to or greater than the sum of all their GFAOB FBTs provided to that Load Zone asset for the Hour. If the Load Zone asset volume is less than the total GFAOB FBT volume, then all the AO's GFAOB FBT volume that is being provided to that Load Zone asset for that Hour is reduced to zero.

When the GFAOB FBT buyer is consuming the volume of one or more GFAOB FBTs with one or more PBTs where they are the buyer, the total PBT volume consumed is verified to be equal to or greater than the sum of all their GFAOB FBTs provided to that Commercial Pricing Node for the Hour. The volume comparison at the Commercial Pricing Node is made only with PBTs where the AO is the buyer and is not netted against any PBTs where the AO may be the seller. If the PBT volume is less than the total GFAOB FBT volume at a Commercial Pricing Node in the Hour, then all the AO's GFAOB FBTs at the Commercial Pricing Node for the Hour are reduced to zero.

### **GFAOB ECCH FBTs**

MISO defines the transaction buying and selling AO, the source and sink Commercial Pricing Node, and the transaction (contract) date range. The transaction buyer and seller are unable to change any transaction parameter except for the hourly transaction volume, which must be provided prior to the close of the Day-Ahead Energy and Operating Reserve Market. Option B ECCH FBTs can only occur in the Day-Ahead Energy and Operating Reserve Market between the following Commercial Pricing Nodes:

- A generation source and a Load Zone,

- A generation source and an Interface Commercial Pricing Node, or

- An Interface Commercial Pricing Node and a Load Zone.

All Option B ECCH FBT hourly volumes are validated prior to settlement. The validation process verifies the scheduled volume of Option B ECCH FBTs do not exceed the available generation supply and load consumption. Validations are performed only once and one transaction invalidation cannot then make another transaction valid.

- Option B ECCH FBT sellers must provide sufficient supply volume for all their transactions with a generation asset or with PBTs.

When the Option B ECCH FBT seller is supplying the volume from a generation asset, the generation volume supplied is verified to be equal to or greater than the sum of all their Option B ECCH FBTs sold from that generation asset for the Hour. If the generation volume is less than the total Option B ECCH FBT volume being supplied, then all the AO's Option B ECCH FBT volumes that are being supplied by that generation source for that Hour are reduced to zero.

When the Option B ECCH FBT seller is supplying one or more ECCH FBTs from one or more PBTs where they are the seller, the total PBT volume supplied is verified to be equal to or greater than the sum of all their Option B ECCH FBTs sold from that Commercial Pricing Node for the Hour. The volume comparison at the Commercial Pricing Node is made only with PBTs where the AO is the seller and is not netted against any PBTs where the AO

may be the buyer. If the PBT volume is less than the total Option B ECCH FBT volume at a Commercial Pricing Node in the Hour, then all the AO's Option B ECCH FBTs at the Commercial Pricing Node for the Hour are reduced to zero.

For validations associated with a Combined Cycle and Cross Compound registered generation asset, the validation is performed at the aggregate Commercial Pricing Node. All generation and Option B ECCH FBT volumes at any individual generation asset are rolled up to the aggregate node for the Combined Cycle and Cross Compound Asset. This allows individual offered and cleared Generators to supply an Option B ECCH at the aggregate Commercial Pricing Node.

- Option B ECCH FBT buyers must fully consume all transaction volume at a Load Zone asset (asset withdrawal volume and cleared virtual Bid volume) or through PBTs.

When the Option B ECCH FBT buyer is consuming the volume at a Load Zone asset, the Load Zone asset volume consumption is verified to be equal to or greater than the sum of all their ECCH FBTs provided to that Load Zone asset for the Hour. The Load Zone asset volume is equal to the cleared energy withdrawal for the asset (injections are ignored) and the net cleared energy virtual megawatts withdrawn at the asset (injections are ignored) by the AO of the Asset. If the Load Zone asset volume is less than the total Option B ECCH FBT volume, then all the AO's Option B ECCH FBT volume that is being provided to that Load Zone asset for the that Hour is reduced to zero.

When the Option B ECCH FBT buyer is consuming the volume of one or more Option B ECCH FBTs with one or more PBTs where they are the buyer, the total PBT volume consumed is verified to be equal to or greater than the sum of all their Option B ECCH FBTs provided to that Commercial Pricing Node for the Hour. The volume comparison at the Commercial Pricing Node is made only with PBTs where the AO is the buyer and is not netted against

any PBTs where the AO may be the seller. If the PBT volume is less than the total Option B ECCH FBT volume at a Commercial Pricing Node in the Hour, then all the AO's Option B ECCH FBTs at the Commercial Pricing Node for the Hour are reduced to zero.

### **B.3.1 Calculation Inputs for DA_FIN_LS**

*DA_FINBuyer <u>Hourly Day-Ahead IBS FBT Volume at a where the AO is the Transaction Buyer (MWh); the Buyer is defined as the AO that receives</u> the FBT volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value.

*DA_FINSeller

<u>Hourly Day-Ahead IBS FBT Volume at a where the AO is the Transaction Seller (MWh); the Seller is defined as the AO that supplies</u> the FBT volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value.

*DA_GFACOBuyer

<u>Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO is the buyer (MWh); a transaction related to a contract that has been</u> specifically classified as a Grandfathered Carve-Out Transaction. The buyer is defined as the AO that receives the transaction volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value. If the AO is both the buyer and seller, the FBT will be listed for each end of the transaction.

*DA_GFACOSeller <u>Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO is the seller (MWh); a transaction related to a contract that has been</u> specifically classified as a Grandfathered Carved-Out Transaction. The seller is defined as the AO that provides the transaction volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. If the AO is both the buyer and seller, the FBT will be listed for each end of the transaction.

*DA_LMP_LSSO

<u>Hourly Day-Ahead Loss Component of the LMP at the source Commercial Pricing Node ($/MWh).</u>

*DA_LMP_LSSI <u>Hourly Day-Ahead Loss Component of the LMP at sink Commercial Pricing Node ($/MW).</u>

*DA_LMP_LSDP <u>Hourly Day-Ahead Loss Component of the LMP at Delivery Point Commercial Pricing Node ($/MW).</u>

ADM-01

### **B.3.2 Intermediate Calculations for DA_FIN_LS**

*DA_GFAOBBuyer

<u>Hourly Day-Ahead Valid Option B (GFA or ECCH) FBT Volume (MWh);</u> where the AO is the Transaction Buyer. The equation represents a single validated transaction at a single Commercial Pricing Node. Please refer to the previously defined calculation definition of this component.

*DA_GFAOBSeller

<u>Hourly Day-Ahead Valid Option B (GFA or ECCH) FBT Volume (MWh);</u> where the AO is the Transaction Seller. The equation represents a single validated transaction at a single Commercial Pricing Node. Please refer to the previously defined calculation definition of this component.

DA_FIN_BUY_LS

<u>Hourly Total Day-Ahead Buyer FBT Loss Charge ($); the amount is the</u> hourly total calculated loss charge for all IBS type Day-Ahead FBTs where the AO is the buyer of the transaction. The buyer is defined as an AO that receives the transaction volume at the sink Commercial Pricing Node.

= ΣTransactions [  ( DA_FINBuyer )  *  (  DA_LMP_LSSI  -  DA_LMP_LSDP  )  ]

DA_FIN_SELL_LS

<u>Hourly Total Day-Ahead Seller FBT Loss Charge ($); the amount is the</u> hourly total calculated loss charge for all IBS type Day-Ahead FBTs where the AO is the seller of the transaction. The seller is defined as an AO that supplies the transaction volume at the source Commercial Pricing Node.

= ΣTransactions [  ( DA_FINSeller )  *  (  DA_LMP_LSDP  -  DA_LMP_LSSO  )   ]

DA_FIN_GFAOB_BUY_LS

<u>Hourly Total Day-Ahead Buyer Option B FBT Loss Charge ($); the</u> amount is the hourly total calculated loss charge for all Option B type Day-Ahead FBTs where the AO is the buyer of the transaction. The buyer is defined as an AO that receives the transaction volume at the sink Commercial Pricing Node.

= ΣTransactions [   ( DA_GFAOBBuyer )   *   (   DA_LMP_LSSI   - DA_LMP_LSDP   )   ]

DA_FIN_GFAOB_SELL_LS <u>Hourly Total Day-Ahead Seller Option B FBT Loss Charge ($); the</u> amount is the hourly total calculated loss charge for all Option B type Day-Ahead FBTs where the AO is the seller of the transaction. The seller is defined as an AO that supplies the transaction volume at the source Commercial Pricing Node. = ΣTransactions [   ( DA_GFAOBSeller )   *   (   DA_LMP_LSDP   - DA_LMP_LSSO   )    ] DA_GFACO_BUY_LS <u>Hourly Total Day-Ahead Buyer Carved-Out GFA Transaction Loss Charge ($); the amount is the hourly total calculated losses charge for all</u> Carved-Out GFA Transactions where the AO is the buyer of the transaction. The buyer is defined as an AO that receives the transaction volume at the sink Commercial Pricing Node. = ΣTransactions [   ( DA_GFACOBuyer )   *   (   DA_LMP_LSSI   - DA_LMP_LSDP   )   ] DA_GFACO_SELL_LS Hourly Total Day-Ahead Seller Carved-Out GFA Transaction Loss Charge ($); the amount is the hourly total calculated losses charge for all Carved-Out GFA Transactions where the AO is the seller of the transaction. The seller is defined as an AO that supplies the transaction volume at the source Commercial Pricing Node. = ΣTransactions [   ( DA_GFACOSeller )   *   (   DA_LMP_LSDP   - DA_LMP_LSSO   )    ]

### **B.3.3 Charge Type Calculation for DA_FIN_LS**

*^DA_FIN_LS_HR

<u>Hourly Day-Ahead FBT Loss Hourly Amount ($); this calculation is</u> performed for all AOs that have Day-Ahead FBTs and/or Carved-Out GFA Transactions. The result represents the AO's total hourly loss charge or credit for all their Day-Ahead FBTs and Carved-Out GFA Transactions. The result rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement. = DA_FIN_BUY_LS +   DA_FIN_SELL_LS   + DA_FIN_GFAOB_BUY_LS   + DA_FIN_GFAOB_SELL_LS  +   DA_GFACO_BUY_LS   + DA_GFACO_SELL_LS

- *DA_FIN_LS

<u>Day-Ahead FBT Loss Amount ($); is a daily total amount due MISO from</u> an AO from all the Day-Ahead FBTs and Carved-Out GFA Transactions. The formula result is displayed in dollars.

- = ΣH ( DA_FIN_LS_HR )

## **B.4 Day-Ahead Market Administration Amount (DA_ADMIN)**

The Day-Ahead Market Administration Amount in conjunction with the Real-Time Market Administration Amount, collectively referred to as Tariff Schedule 17, are designed to recover the cost of operating the Day-Ahead and Real-Time Energy and Operating Reserves Markets. The Day-Ahead and Real-Time Market Administration Amounts are charged separately.

The Day-Ahead Market Administration Amount consists of a charge on transactions and a charge on market participation.

The transactional charge applies to Day-Ahead Virtual Bid and Offer Schedules only. A transaction is defined as a single Bid or Offer by hour by AO. On an hourly basis by AO, the number of transactions are counted and multiplied by the Administration Transaction Rate and added to the hourly charge calculated for hourly market participation. Until further notice, the transactional charge rate is set to zero.

For each AO for an Operating Day, Market Settlements assesses an administration charge on the AO's participation in the Day-Ahead Energy and Operating Reserve Market. The AO's Day-Ahead Energy and Operating Reserve Market participation volume is calculated at each Commercial Pricing Node for each hour and summed for the entire Operating Day. The resulting daily market participation volume is multiplied by the hourly Energy and Operating Reserve Markets Administration Rate. An AO's DayAhead hourly participation volume at a Commercial Pricing Node is based on the total directional energy volume into and out of the Commercial Pricing Node, by the AO.

AOs can utilize IBS type FBTs, validated Option B (GFA or ECCH) type FBTs in conjunction with PBT and only be assessed an administration charge on the FBT volume, and not the PBT volume.

AOs can utilize IBS type FBTs, validated Option B (GFA or ECCH) type FBTs, and Carved-Out GFA Transactions in conjunction with their asset (generation, Load Zone, or DRR) schedule and only be assessed an administration charge on the FBT volume and Carved-Out GFA Transaction volumes.

The use of FBTs and Carved-Out GFA Transactions do not increase an AO’s administration charge at a Commercial Pricing Node provided:

- 1) The AO generates electricity and sells FBTs and/or Carved-Out GFA Transactions. (Asset schedules in excess of the sold FBT and Carved-Out GFA Transaction volume increase an AO's market participation volume and are subject to Day-Ahead market administration charge).

- 2) The AO buys FBTs and/or Carved-Out GFA Transactions and then consumes the electricity as Load. (The Load consumed in excess of the bought transaction volume increase an AO's market participation volume and is subject to Day-Ahead market administration charge).

- 3) The AO sells PBTs and sells FBTs. (The PBTs sold in excess of the sold FBT volume increase an AO's market participation volume and is subject to DayAhead market administration charge).

- 4) The AO buys FBTs and then buys PBTs. (The PBTs bought in excess of the purchased FBT volume increase an AO's market participation volume and is subject to Day-Ahead market administration charge).

All Option B (GFA or ECCH) FBT hourly volumes are validated prior to settlement. The validation process verifies the scheduled volume of Option B FBTs do not exceed the available generation supply and Load consumption. Transactions that are invalidated are not subject to MISO administration charges. Validations are performed only once, and one transaction invalidation cannot then make another transaction valid.

- Option B FBT sellers must provide sufficient supply volume for all their transactions with a generation asset or through PBTs.

- Option B FBT buyers must fully consume all transaction volume with a Load Zone asset or through PBTs.

Combined Cycle and Cross Compound registered generation assets consist of more than one generation asset at a single location. Although each generation asset has a separately defined Commercial Pricing Node, an aggregate Commercial Pricing Node is also created that represents all the Combined Cycle or Cross Compound generation asset. AOs can submit generation Offers by Hour at the individual Generator or at the aggregate level. For settlements, all individual Combined Cycle and Cross Compound generation asset information is summed to the aggregate node representing the entire

Combined Cycle or Cross Compound asset. Whether an AO has submitted individual or aggregate Offers, all asset related settlements is performed at the aggregate level. The directional volume methodology related to a Combined Cycle or Cross Compound registered generation asset is performed at the aggregate Commercial Pricing Node. All generation and GFAOB FBT volumes at any individual generation asset are rolled up to the aggregate node. This allows individually offered and cleared Generators to supply FBTs, standard (IBS) and GFAOB related, at the aggregate Commercial Pricing Node without being assessed additional administration charges.

In accordance with the Tariff, all assets meeting the administrative charge exemption is not subject to the Day-Ahead Market Administrative Amount charge type. All transactions and schedules originating at, or terminating at, the asset Commercial Pricing Node is subject to this charge type.

Market Settlements uses the Energy Markets Administration Rate in effect for the Operating Day to calculate the Day-Ahead Market Administration Amount.

The Day-Ahead Market Administration Amount, including determinants, is displayed on the Day-Ahead Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Day-Ahead statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM.

### **B.4.1 Calculation Inputs for DA_ADMIN**

DA_DRRII_SCHD_VOL

Hourly Day-Ahead DRR II Schedule Volume (MWh); the calculated volume representing injection for a DRR II in the Day-Ahead Market. This injection volume for the DRR II is calculated as minus one times the difference between the Day-Ahead dispatch maximum and the DayAhead Schedule withdrawal bid volume for the DRR II. Please refer to the previously defined calculation definition of this component.

|*DA_FINBuyer|Hourly Day-Ahead FBT Volume at a Commercial Pricing Node where the<br>AO is the Buyer(MWh); the Buyer is defined as the AO that receives the<br>FBT volume at the sink Commercial Pricing Node.|
|---|---|
|*DA_FINSeller|Hourly Day-Ahead FBT Volume at a Commercial Pricing Node where the<br>AO is the Seller(MWh); the Seller is defined as the AO that supplies the<br>FBT volume at the source Commercial Pricing Node.|
|*DA_GFACOBuyer|Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO<br>is the buyer and owns an Asset at the Commercial Pricing Node(MWh);<br>a transaction related to a contract that has been specifically classified as<br>a Grandfathered Carved-Out Transaction. The buyer is defined as the<br>AO that receives the transaction volume at the sink Commercial Pricing<br>Node. The transaction volume is always presented as a positive value. If<br>the AO is both the buyer and seller, the FBT will be listed for each end of<br>the transaction.|
|*DA_GFACOSeller|Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO<br>is the seller and owns an Asset at the Commercial Pricing Node(MWh);<br>a transaction related to a contract that has been specifically classified as<br>a Grandfathered Carved-Out Transaction. The seller is defined as the<br>AO that provides the transaction volume at the source Commercial<br>Pricing Node. The transaction volume is always presented as a positive<br>value. If the AO is both the buyer and seller, the FBT will be listed for<br>each end of the transaction.|
|*DA_GFAOBBuyer|Hourly Day-Ahead Valid Option B (GFA or ECCH) FBT Volume(MWh);<br>at a Commercial Pricing Node where the AO is the Transaction Buyer.<br>The equation represents a single validated transaction at a single<br>Commercial Pricing Node. Please refer to the previously defined<br>calculation definition of this component.|
|*DA_GFAOBSeller|Hourly Day-Ahead Valid Option B (GFA or ECCH) FBT Volume(MWh);<br>at a Commercial Pricing Node where the AO is the Transaction Seller.<br>The equation represents a single validated transaction at a single<br>Commercial Pricing Node. Please refer to the previously defined<br>calculation definition of this component.|
|*DA_PHYSBuyer|Hourly Day-Ahead PBT Volume where the AO is the Transaction Buyer<br>(MWh); a Buyer is defined as an AO that receives energy from MISO, at<br>a MISO defined interface Commercial Pricing Node or EAR Commercial|

Pricing Node, for export out of MISO. The transaction volume is always presented as a positive value. *DA_PHYSSeller <u>Hourly Day-Ahead PBT Volume where the AO is the Transaction Seller</u> (MWh); a Seller is defined as an AO that supplies energy to MISO, at a MISO defined Interface Commercial Pricing Node, for import into MISO. The transaction volume is always presented as a positive value. *DA_SCHD <u>Hourly Day-Ahead Asset Schedule Volume per schedule (MWh); the</u> Day-Ahead Asset Schedule Volume is the market cleared bid and offered generation or Load schedule by asset. A positive schedule represents a load obligation and a negative schedule represents a supply obligation. *DA_VSCHD <u>Hourly Day-Ahead Net Virtual Schedule Volume (MWh); the Day-Ahead</u> Net Virtual Schedule Volume is the net market cleared Bid and Offered Virtual Schedules by AO by Commercial Pricing Node. A positive volume represents a net Load obligation and a negative volume represents a net supply obligation. *ENERGY_MKT_RATE Hourly Energy Markets Administration Rate ($/MWh) *SCHEDULE_17_ASSET <u>Administrative Charge Daily Exemption Flag for an Asset ("Exempt" or</u> not shown); whenever an asset is exempt from the administrative schedule 17 charges, this flag will display as an attribute of the asset on the Day-Ahead and Real-Time statements and is equal to "EXEMPT". When an asset is not exempted, this tag will not be shown and it is to be assumed that the asset is subject to Day-Ahead and Real-Time Administrative Amount charge types.

### **B.4.2 Intermediate Calculations for DA_ADMIN**

DA_NET_BUY_ADMIN <u>An AO's Hourly Administration Volume resulting from buying FBTs and Carve-Out GFA Transactions at a Non-Interface Commercial Pricing Nodes (MWh); this equation is performed for each Commercial Pricing</u> Node that is not defined as an Interface Commercial Pricing Node for each Hour for an AO. = IF [   SCHEDULE_17_ASSET   =   "EXEMPT"  for the AO's asset , THEN   0 ,

ELSE    (   MAX {   MAX (   0 ,

DA_SCHD   – DA_DRRII_SCHD_VOL  )  , [   Σ ( DA_FINBuyer )   +   Σ ( DA_GFAOBBuyer )   +   Σ ( DA_GFACOBuyer )   ]   }   )   ]

DA_NET_BUY_ADMIN_INT <u>An AO's Hourly Administration Volume resulting from buying FBTs and Carve-Out GFA Transactions Interface Commercial Pricing Nodes</u> (MWh); this equation is performed for each Commercial Pricing Node that is defined as an Interface Commercial Pricing Node for an AO. = MAX {   [   Σ ( DA_FINBuyer )   +   Σ ( DA_GFAOBBuyer )   ] ,   Σ ( DA_PHYSBuyer )   }   +

Σ ( DA_GFACOBuyer )

DA_NET_SELL_ADMIN <u>An AO's Hourly Administration Volume resulting from selling FBTs, PBTs, and Carve-Out GFA Transactions at Non-Interface Commercial Pricing Nodes (MWh); this equation is performed for each Commercial</u> Pricing Node that is not defined as an Interface Commercial Pricing Node for each Hour for an AO.

= IF [   SCHEDULE_17_ASSET   =   "EXEMPT"  for the AO's asset ,   THEN   0 ,

ELSE   (   MAX (   ABS {   MIN (   0 , DA_SCHD – DA_DRRII_SCHD_VOL  ) } , [   Σ ( DA_FINSeller )   +   Σ ( DA_GFAOBSeller )   +   Σ ( DA_GFACOSeller )   ]   )   )   ]

DA_NET_SELL_ADMIN_INT <u>An AO's Hourly Administration Volume resulting from selling FBTs PBTs, and Carve-Out GFA Transactions at Interface Commercial Pricing Nodes</u> (MWh); this equation is performed for each Commercial Pricing Node that is defined as an Interface Commercial Pricing Node. = MAX {   [   Σ ( DA_FINSeller )   +   Σ ( DA_GFAOBSeller )   ] ,   Σ ( DA_PHYSSeller )   }   +

Σ ( DA_GFACOSeller )

DA_VSCHD_VOL

<u>The Hourly Day-Ahead Net Virtual Schedule Volume at a Commercial Pricing Node for an AO (MWh); All Virtual Schedules volumes, whether</u> Bid or Offer, are summed for each AO at each Commercial Pricing Node. =  Σ [   ABS ( DA_VSCHD )  ]

*DA_ADMIN_VOL

<u>Day-Ahead Market Administration Volume for an AO (MWh)</u> =  ΣCN (   DA_NET_SELL_ADMIN      +   DA_NET_SELL_ADMIN_INT   + DA_NET_BUY_ADMIN   + DA_NET_BUY_ADMIN_INT     +      DA_VSCHD_VOL   )

### **B.4.3 Charge Type Calculation for DA_ADMIN**

*^DA_ADMIN_HR

<u>Hourly Day-Ahead Market Participation Administration Amount ($); per</u> AO. The result represents the AO's total hourly Day-Ahead Administration charge or credit for their Day-Ahead Energy and Operating Reserve Market Participation and rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

= ( DA_ADMIN_VOL )   *   ENERGY_MKT_RATE

^*DA_ADMIN

<u>Day-Ahead Market Administration Amount ($); per AO. The result</u> represents the AO's total Operating Day Day-Ahead Administration charge or credit for their Day-Ahead Energy and Operating Reserve Market Participation and their hourly transactions. The formula result is displayed in dollars and is rounded to the nearest cent. = ΣH ( DA_ADMIN_HR )

## **B.5 DA Schedule 24 Allocation Amount (DA_SCHD_24_ALC)**

MISO’s Tariff filing includes Schedule 24 – a cost mechanism by which “Local Balancing Authorities (LBAs)” recover the cost of labor and material associated with market operations. “Local Balancing Authority” shall mean all entities performing the LBA functions listed in the Amended BA Agreement either directly or indirectly through an agent or contractor, and which are signatories to the aforementioned agreement (other than the Transmission Provider).

The Day-Ahead Schedule 24 Allocation amount constitutes the collected monies, from the Day-Ahead Energy and Operating Reserve Market, used to fund Schedule 24 distribution back to the LBAs. This charge type is calculated by multiplying the Day Ahead Schedule 24 Administrative volume (in MWh-) by the Schedule 24 Rate (in $/MWh) to obtain an hourly dollar amount.

For each AO for an Operating Day, Market Settlements assesses an administration charge on the AO's participation in the Day-Ahead Energy and Operating Reserve Market. The AO's Day-Ahead Energy and Operating Reserve Market participation volume is calculated at each Commercial Pricing Node for each hour. An AO's DayAhead hourly participation volume at a Commercial Pricing Node is based on the total directional energy volume into and out of the Commercial Pricing Node. Transaction volumes associated with Carved-Out Grandfathered Agreements are excluded from this calculation. The resulting hourly market participation volume is multiplied by the hourly Schedule 24 Allocation Rate and then summed to a daily total.

In accordance with the Tariff, all assets meeting the Day-Ahead Market Administration Amount (Schedule 17) charge exemption are not subject to the Day-Ahead Schedule 24 Allocation Amount charge type. All transactions and schedules originating at, or terminating at, the exempt asset Commercial Pricing Node are not subject to this charge type.

The aggregation of Day-Ahead and Real-Time Schedule 24 Allocation amounts equals the full daily distribution of Schedule 24 funds back to the LBAs.

Market Settlements uses the Schedule 24 Allocation Rate in effect for the Operating Day to calculate the Day-Ahead Schedule 24 Allocation Amount.

The Day-Ahead Schedule 24 Allocation Amount, including determinants, is displayed on the Day-Ahead Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Day-Ahead statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM.

### **B.5.1 Calculation Inputs for DA_SCHD_24_ALC**

*^ SCHD_24_ALC_RATE Hourly Schedule 24 Allocation Rate ( $/MWh ); DA_DRRII_SCHD_VOL <u>Hourly Day-Ahead DRR II Schedule Volume (MWh); the calculated</u> volume representing injection for a DRR II in the Day-Ahead Market. This injection volume for the DRR II is calculated as minus one times the difference between the Day-Ahead dispatch maximum and the DayAhead Schedule withdrawal bid volume for the DRR II.  Please refer to the previously defined calculation definition of this component. *DA_FINBuyer <u>Hourly Day-Ahead FBT Volume at a Commercial Pricing Node where the AO is the Buyer (MWh); the Buyer is defined as the AO that receives the</u> FBT volume at the sink Commercial Pricing Node. *DA_FINSeller <u>Hourly Day-Ahead FBT Volume at a Commercial Pricing Node where the AO is the Seller (MWh); the Seller is defined as the AO that supplies the</u> FBT volume at the source Commercial Pricing Node. *DA_GFACOBuyer <u>Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO is the buyer and owns an Asset at the Commercial Pricing Node (MWh);</u> a transaction related to a contract that has been specifically classified as a Grandfathered Carved-Out Transaction. The buyer is defined as the AO that receives the transaction volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value. If the AO is both the buyer and seller, the FBT will be listed for each end of the transaction.

|*DA_GFACOSeller|Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO<br>is the seller and owns an Asset at the Commercial Pricing Node(MWh);<br>a transaction related to a contract that has been specifically classified as<br>a Grandfathered Carved-Out Transaction. The seller is defined as the<br>AO that provides the transaction volume at the source Commercial<br>Pricing Node. The transaction volume is always presented as a positive<br>value. If the AO is both the buyer and seller, the FBT will be listed for<br>each end of the transaction.|
|---|---|
|*DA_GFAOBBuyer|Hourly Day-Ahead Valid Option B (GFA or ECCH) FBT Volume(MWh);<br>at a Commercial Pricing Node where the AO is the Transaction Buyer.<br>The equation represents a single validated transaction at a single<br>Commercial Pricing Node. Please refer to the previously defined<br>calculation definition of this component.|
|*DA_GFAOBSeller|Hourly Day-Ahead Valid Option B (GFA or ECCH) FBT Volume(MWh);<br>at a Commercial Pricing Node where the AO is the Transaction Seller.<br>The equation represents a single validated transaction at a single<br>Commercial Pricing Node. Please refer to the previously defined<br>calculation definition of this component.|
|*DA_PHYSBuyer|Hourly Day-Ahead PBT Volume where the AO is the Transaction Buyer<br>(MWh); a Buyer is defined as an AO that receives energy from MISO, at<br>a MISO defined interface Commercial Pricing Node or EAR Commercial<br>Pricing Node, for export out of MISO. The transaction volume is always<br>presented as a positive value.|
|*DA_PHYSSeller|Hourly Day-Ahead PBT Volume where the AO is the Transaction Seller<br>(MWh); a Seller is defined as an AO that supplies energy to MISO, at a<br>MISO defined Interface Commercial Pricing Node, for import into MISO.<br>The transaction volume is always presented as a positive value.|
|*DA_SCHD|Hourly Day-Ahead Asset Schedule Volume per schedule(MWh); the<br>Day-Ahead Asset Schedule Volume is the market cleared bid and<br>offered generation or Load schedule by asset. A positive schedule<br>represents a load obligation and a negative schedule represents a<br>supply obligation.|
|*DA_VSCHD|Hourly Day-Ahead Net Virtual Schedule Volume(MWh); the Day-Ahead<br>Net Virtual Schedule Volume is the net market cleared Bid and Offered|

Virtual Schedules by AO by Commercial Pricing Node. A positive volume represents a net Load obligation and a negative volume represents a net supply obligation.

*SCHEDULE_17_ASSET

<u>Administrative Charge Daily Exemption Flag for an Asset ("Exempt" or</u> not shown); whenever an asset is exempt from administrative (Schedule 17 and 24) charges, this flag will display as an attribute of the asset on the Day-Ahead and Real-Time statements and is equal to "EXEMPT". When an asset is not exempted, this tag will not be shown and it is to be assumed that the asset is subject to Day-Ahead and Real-Time administrative charges.

### **B.5.2 Intermediate Calculations for DA_SCHD_24_ALC**

DA_NET_BUY_S24_ADMIN <u>An AO's Hourly S24 Administration Volume at Non-Interface Commercial Pricing Nodes (MWh); this equation is performed for each Commercial</u> Pricing Node that is not defined as an Interface Commercial Pricing Node, for each Hour for an AO.  Carved-Out Grandfathered Transaction volumes are removed from the Day Ahead Schedule and therefore not subject to Schedule 24 Administrative charges.

= IF [   SCHEDULE_17_ASSET   =   "EXEMPT" for the AO's asset, THEN   0   ,

ELSE    (   MAX {   MAX (   0 ,

DA_SCHD   –   DA_DRRII_SCHD_VOL  -   Σ ( DA_GFACOBuyer ) )  , (   Σ ( DA_FINBuyer )   +   Σ ( DA_GFAOBBuyer )   )   }   )   ]

DA_NET_BUY_S24_ADMIN_INT <u>An AO's Hourly Administration Volume at Interface Commercial Pricing Nodes (MWh); this equation is performed for each Commercial</u> Pricing Node that is defined as an Interface Commercial Pricing Node, for each Hour for an AO.  GFACO volumes, which are treated like PBTs, are excluded from the calculation and therefore not subject to Schedule

24 Administrative charges.

= MAX   {   [   Σ ( DA_FINBuyer )   +   Σ ( DA_GFAOBBuyer )   ]   ,   Σ ( DA_PHYSBuyer )  }

DA_NET_SELL_S24_ADMIN <u>An AO's Hourly S24 Administration Volume at Non-Interface Commercial Pricing Nodes (MWh); this equation is performed for each Commercial</u> Pricing Node that is not defined as an Interface Commercial Pricing Node, for each Hour for an AO. Carved-Out Grandfathered Transaction volumes are removed from the Day Ahead Schedule and therefore not subject to Schedule 24 Administrative charges. = IF [   SCHEDULE_17_ASSET   =   "EXEMPT" for the AO's asset, THEN   0   ,

ELSE   (   MAX (   ABS {   MIN (   0 ,

DA_SCHD – DA_DRRII_SCHD_VOL + Σ ( DA_GFACOSeller )  )  } ,

[  Σ ( DA_FINSeller )  +   Σ ( DA_GFAOBSeller )  ]   )  )   ]

DA_NET_SELL_S24_ADMIN_INT <u>An AO's Hourly Administration Volume at Interface Commercial Pricing Nodes (MWh); this equation is performed for each Commercial</u> Pricing Node that is defined as an Interface Commercial Pricing Node, for each Hour for an AO.  GFACO volumes, which are treated like PBTs, are excluded from the calculation and therefore not subject to Schedule 24 Administrative charges.

= MAX   {   [   Σ ( DA_FINSeller )   +   Σ ( DA_GFAOBSeller )   ]   ,   Σ ( DA_PHYSSeller )  }

DA_VSCHD_VOL

<u>The Hourly Day-Ahead Net Virtual Schedule Volume at a Commercial Pricing Node for an AO (MWh); All Virtual Schedules volumes, whether</u> Bid or Offer, are summed for each AO at each Commercial Pricing Node. =  Σ [   ABS ( DA_VSCHD )  ]

*DA_S24_ADMIN_VOL <u>Day-Ahead Market Schedule 24 Administration Volume for an AO (MWh)</u> =  ΣCN (   DA_NET_SELL_S24_ADMIN +DA_NET_SELL_S24_ADMIN_INT   + DA_NET_BUY_S24_ADMIN   + DA_NET_BUY_S24_ADMIN_INT   +   DA_VSCHD_VOL   )

### **B.5.3 Charge Type Calculation for DA_SCHD_24_ALC**

*^DA_SCHD_24_ALC_HR <u>Hourly Day-Ahead Schedule 24 Allocation Amount ($); per AO. The</u> result represents the AO's hourly Day-Ahead Schedule 24 Allocation charge for their Day-Ahead Energy and Operating Reserve Market Participation and rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement. = DA_S24_ADMIN_VOL    *   SCHD_24_ALC_RATE

- *^DA_SCHD_24_ALC

<u>Day-Ahead Schedule 24 Allocation Amount ($); per AO. The result</u> represents the AO's total Operating Day Day-Ahead Schedule 24 Allocation charge for their Day-Ahead Energy and Operating Reserve Market Participation. The formula result is displayed in dollars and is rounded to the nearest cent.

- = ΣH ( DA_SCHD_24_ALC_HR )

## **B.6 Day-Ahead Non-Asset Energy Amount (DA_NASSET_EN)**

The Day-Ahead Non-Asset Energy Amount represents an AO's daily Day-Ahead net energy cost (or credit) related to Commercial Pricing Nodes where the AO does not own assets for that Operating Day. This Day-Ahead Non-Asset Energy Amount is calculated hourly for each AO at each Commercial Pricing Node where the AO does not own generation, Load Zone, or DRR. The AO's hourly energy obligation volume at each Commercial Pricing Node is calculated, multiplied by the LMP for the Commercial Pricing Node, and is summed into an Operating Day amount. In addition, energy wheeled across High-Voltage Direct-Current (HVDC) transmission facilities contributes to the AO’s energy obligation. These transactions are represented by an energy purchase at the transaction source CPNode and a sale at the transaction sink CPNode during the operating hour. Virtual Schedule energy obligations and their charge/credit are calculated separately from this Charge Type. The hourly energy obligation volume at a Commercial Pricing Node where the AO does not own an asset is equal to:

- 1) Day-Ahead PBT purchases, less

- 2) Day-Ahead PBT sales, plus

- 3) Day-Ahead FBTs sales, less

- 4) Day-Ahead FBTs purchases, plus

- 5) Day-Ahead Carved-Out GFA Transaction sales at non-interface Commercial Pricing Nodes, minus

- 6) Day-Ahead Carved-Out GFA Transaction purchases at non-interface Commercial Pricing Nodes.

PBTs can only be scheduled at Interface Commercial Pricing Nodes or EAR Commercial Pricing Nodes and represent energy being sold into or purchased out of MISO by an AO. At the close of the Day-Ahead Energy and Operating Reserve Market, all Day-Ahead PBTs are evaluated, possibly modified, and cleared by the Day-Ahead Energy and Operating Reserve Market. PBTs can be modified by the clearing of the Day-Ahead Energy and Operating Reserve Market based on the type of transaction submitted and the quantity of Bids/Offers in the market. All Day-Ahead PBTs cleared, even if they are cleared to zero volume, are sent to Market Settlements and settled in this charge type. No participant can make changes to Day-Ahead PBTs after the DayAhead Energy and Operating Reserve Market closes.

FBTs may be scheduled between most Commercial Pricing Nodes. The MP entering FBT with MISO determines whether the transaction is for the Day-Ahead or Real-Time Energy and Operating Reserve Market along with the Source and Sink. When the seller of an FBT has the source defined at a Commercial Pricing Node where does not own an asset, the energy volume for the transaction is settled in this Charge Type. When the buyer of an FBT has the sink defined at a Commercial Pricing Node where it does not own an asset, the energy volume for the transaction is settled in this Charge Type.

Day-Ahead Carved-Out Grandfathered Transactions allow a participant to deliver energy into MISO, receive energy out of MISO, or move energy within MISO. With PBTs, energy is brought into or out MISO at defined Interfaces Commercial Pricing Nodes or EAR Commercial Pricing Nodes. The energy moved in PBTs is settled at the Interface Commercial Pricing Nodes and MISO is assumed to be the counterparty to the transaction. Carved-Out Grandfathered Transactions are not PBTs because there is always a source and sink along with a buyer and seller. Characteristics of Carved-Out Grandfathered Transactions are:

- There is a specifically defined buyer and seller,

- The transaction source and sink can be any settlement Commercial Pricing Node,

- The transaction has a Delivery Point for settling congestion and losses like FBTs, but the Delivery Point is always defined as the source Commercial Pricing Node. This results in the transaction buyer being charged congestion and losses between the sink and source.

- All congestion and losses charges between the sink and source are rebated.

- When an Interface Commercial Pricing Node is defined as the sink or source, it is assumed that the transaction continues beyond that Commercial Pricing Node. For example if there is a transaction between a Generator and an Interface Commercial Pricing Node, it is assumed that the energy is received at the Generator Commercial Pricing Node, travels to the Interface Commercial Pricing Node, and then continues out of MISO. This results in the energy being settled only at the Generator.

- Transactions are scheduled through the WebTrans.

- Transactions entered in the Day-Ahead Market flow through to the Real-Time Market similar to PBTs.

When an AO has a Carved-Out GFA Transaction with a sink or source defined at a Commercial Pricing Node where the AO owns the asset, the energy is settled in the Asset Energy Charge Type. When an AO has a Carved-Out GFA Transaction with a sink or source at a Commercial Pricing Node where the AO does not own the asset, the energy is settled in the Non-Asset Energy Charge Type.

The Day-Ahead Non-Asset Energy Amount, including determinants, is displayed on the Day-Ahead Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Day-Ahead statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM.

### **Settlement of GFAOB Related Day-Ahead FBTs**

There are three types of Day-Ahead FBTs:

- IBS - Refers to the standard FBTs.

- GFAOB - Refers to the standard type of GFAOB related FBTs. These transactions have both the “Pre 888 Congestion Flag” and the “Pre 888 Loss Flag” equal to “B”. GFAOB transaction volumes are validated hourly, receive full congestion rebates, and are rebated half the losses charged or credited. Load served by the standard GFAOB transactions are not eligible for RealTime Losses Rebate.

- GFAOB ECCH - A type of GFAOB transaction. The ECCH provides participants with a congestion hedge in NCAs of the market. These transactions have the “Pre 888 Congestion Flag” equal to “B” and the “Pre 888 Loss Flag” equal to “N”. ECCH transaction volumes are validated hourly, receive full congestion rebates, and do not receive any loss rebates. Load served by ECCH GFAOB transactions are eligible for Real-Time Losses Rebate.

### **IBS FBTs**

IBS FBTs can exist between any two AOs at any of the following Commercial Pricing Nodes types: Hubs (HUB), Interface (INT), generation (GND), Load Zone (LZN), DRR and Aggregate Generation (FXD).

### **GFAOB FBTs**

GFAOB FBTs are used specifically for MPs with a MISO recognized GFAOB who have chosen (Option B) of the Tariff. MISO defines the transaction buying and selling AO, the source and sink Commercial Pricing Node, and the transaction (contract) date range per a participant's GFA. The transaction buyer and seller are unable to change any transaction parameter except for the hourly transaction volume, which must be provided prior to the close of the Day-Ahead Energy and Operating Reserve Market. Option B Grandfathered FBTs can only occur in the Day-Ahead Energy and Operating Reserve Market between the following Commercial Pricing Nodes:

- A generation source and a Load Zone,

- A generation source and an Interface Commercial Pricing Node, or

- An Interface Commercial Pricing Node and a Load Zone.

All GFAOB FBT hourly volumes are validated prior to settlement. The validation process verifies the scheduled volume of GFAOB FBTs do not exceed the available generation supply and Load consumption. Validations are performed only once and one transaction invalidation cannot then make another transaction valid.

- GFAOB FBT sellers must provide sufficient supply volume for all their transactions with a generation asset or through PBTs.

When the GFAOB FBT seller is supplying the volume from a generation asset, the generation volume supplied is verified to be equal to or greater than the sum of all their GFAOB FBTs sold from that generation asset for the Hour. If the generation volume is less than the total GFAOB FBT volume being supplied, then all the AO's GFAOB FBT volumes that are being supplied by that generation source for that Hour are reduced to zero.

When the GFAOB FBT seller is supplying one or more GFAOB FBTs from one or more PBTs where they are the seller, the total PBT volume supplied is verified to be equal to or greater than the sum of all their GFAOB FBTs sold from that Commercial Pricing Node for the Hour. The volume comparison at the Commercial Pricing Node is made only with PBTs where the AO is the seller and is not netted against any PBTs where the AO may be the buyer. If the PBT volume is less than the total GFAOB FBT volume at a Commercial Pricing Node in the Hour, then all the AO's GFAOB FBTs at the Commercial Pricing Node for the Hour are reduced to zero.

For validations associated with a Combined Cycle and Cross Compound registered generation asset, the validation is performed at the aggregate Commercial Pricing Node. All generation and GFAOB FBT volumes at any individual generation asset are rolled up to the aggregate node for the Combined Cycle and Cross Compound Asset. This allows individual offered and cleared Generators to supply a GFAOB at the aggregate Commercial Pricing Node.

- GFAOB FBT buyers must fully consume all transaction volume with a Load Zone asset or through PBTs.

When the GFAOB FBT buyer is consuming the volume at a Load Zone asset, the Load Zone asset volume consumption is verified to be equal to or greater than the sum of all their GFAOB FBTs provided to that Load Zone asset for the Hour. If the Load Zone asset volume is less than the total GFAOB FBT volume, then all the AO's GFAOB FBT volume that is being provided to that Load Zone asset for that Hour is reduced to zero.

When the GFAOB FBT buyer is consuming the volume of one or more GFAOB FBTs with one or more PBTs where it is the buyer, the total PBT volume consumed is verified to be equal to or greater than the sum of all its GFAOB FBTs provided to that Commercial Pricing Node for the Hour. The volume comparison at the Commercial Pricing Node is made only with PBTs where the AO is the buyer and is not netted against any PBTs where the AO

may be the seller. If the PBT volume is less than the total GFAOB FBT volume at a Commercial Pricing Node in the Hour, then all the AO's GFAOB FBTs at the Commercial Pricing Node for the Hour are reduced to zero.

### **GFAOB ECCH FBTs**

MISO defines the transaction buying and selling AO, the source and sink Commercial Pricing Node, and the transaction (contract) date range. The transaction buyer and seller are unable to change any transaction parameter except for the hourly transaction volume, which must be provided prior to the close of the Day-Ahead Energy and Operating Reserve Market. Option B ECCH FBTs can only occur in the Day-Ahead Energy and Operating Reserve Market between the following Commercial Pricing Nodes:

- A generation source and a Load Zone,

- A generation source and an Interface Commercial Pricing Node, or

- An Interface Commercial Pricing Node and a Load Zone.

All Option B ECCH FBT hourly volumes are validated prior to settlement. The validation process verifies the scheduled volume of Option B ECCH FBTs do not exceed the available generation supply and Load consumption. Validations are performed only once and one transaction invalidation cannot then make another transaction valid.

- Option B ECCH FBT sellers must provide sufficient supply volume for all their transactions with a generation asset or with PBTs.

When the Option B ECCH FBT seller is supplying the volume from a generation asset, the generation volume supplied is verified to be equal to or greater than the sum of all their Option B ECCH FBTs sold from that generation asset for the Hour. If the generation volume is less than the total Option B ECCH FBT volume being supplied, then all the AO's Option B ECCH FBT volumes that are being supplied by that generation source for that Hour are reduced to zero.

When the Option B ECCH FBT seller is supplying one or more ECCH FBTs from one or more PBTs where it is the seller, the total PBT volume supplied is

verified to be equal to or greater than the sum of all its Option B ECCH FBTs sold from that Commercial Pricing Node for the Hour. The volume comparison at the Commercial Pricing Node is made only with PBTs where the AO is the seller and is not netted against any PBTs where the AO may be the buyer. If the PBT volume is less than the total Option B ECCH FBT volume at a Commercial Pricing Node in the Hour, then all the AO's Option B ECCH FBTs at the Commercial Pricing Node for the Hour are reduced to zero.

For validations associated with a Combined Cycle and Cross Compound registered generation asset, the validation is performed at the aggregate Commercial Pricing Node. All generation and Option B ECCH FBT volumes at any individual generation asset are rolled up to the aggregate node for the Combined Cycle and Cross Compound Asset. This allows individual offered and cleared Generators to supply an Option B ECCH at the aggregate Commercial Pricing Node.

- Option B ECCH FBT buyers must fully consume all transaction volume at a Load Zone asset (asset withdrawal volume and cleared virtual bid volume) or through PBTs.

When the Option B ECCH FBT buyer is consuming the volume at a Load Zone asset, the Load Zone asset volume consumption is verified to be equal to or greater than the sum of all their ECCH FBTs provided to that Load Zone asset for the Hour. The Load Zone asset volume is equal to the cleared energy withdrawal for the asset (injections are ignored) and the net cleared energy virtual megawatts withdrawn at the asset (injections are ignored) by the AO of the Asset. If the Load Zone asset volume is less than the total Option B ECCH FBT volume, then all the AO's Option B ECCH FBT volume that is being provided to that Load Zone asset for the that Hour is reduced to zero.

When the Option B ECCH FBT buyer is consuming the volume of one or more Option B ECCH FBTs with one or more PBTs where they are the buyer, the total PBT volume consumed is verified to be equal to or greater than the

sum of all their Option B ECCH FBTs provided to that Commercial Pricing Node for the Hour. The volume comparison at the Commercial Pricing Node is made only with PBTs where the AO is the buyer and is not netted against any PBTs where the AO may be the seller. If the PBT volume is less than the total Option B ECCH FBT volume at a Commercial Pricing Node in the Hour, then all the AO's Option B ECCH FBTs at the Commercial Pricing Node for the Hour are reduced to zero.

### **Settlement of HVDC Energy Transactions**

For transactions involving energy wheeled across a High-Voltage Direct-Current (HVDC) transmission line the Day-Ahead Non-Asset Energy amount is calculated in the following manner: a purchase and offsetting sale are calculated by multiplying the Day-Ahead hourly transaction volume by the LMP at the transaction source CPNode and by the inverse of the LMP at the transaction sink CPNode. The net amount is added to the Day-Ahead Non-Asset energy amount for the hour.

### **B.6.1 Calculation Inputs for DA_NASSET_EN**

*DA_FINBuyer

<u>Hourly Day-Ahead IBS FBT Volume at a Commercial Pricing Node where the AO is the Transaction Buyer and does not own an Asset at the Commercial Pricing Node (MWh); the Buyer is defined as the AO that</u> receives the FBT volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value. Note these FBTs will display on the settlement statement above the AO’s Assets. If the AO is both the buyer and seller, the FBT will be listed once for each end of the transaction.

*DA_FINSeller

<u>Hourly Day-Ahead IBS FBT Volume at a Commercial Pricing Node where the AO is the Transaction Seller and does not own an Asset at the Commercial Pricing Node (MWh); the Seller is defined as the AO that</u> supplies the FBT volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. Note these FBTs will display on the settlement statement above the AO’s Assets. If the AO is both the buyer and seller, the FBT will be listed once for each end of the transaction.

|*DA_GFACOBuyer|Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO<br>is the buyer and does not own an Asset at the Commercial Pricing Node<br>(MWh); a transaction related to a contract that has been specifically<br>classified as a Grandfathered Carved-Out Transaction. The buyer is<br>defined as the AO that receives the transaction volume at the sink<br>Commercial Pricing Node. The transaction volume is always presented<br>as a positive value. Note these transactions will display on the settlement<br>statement above the AO’s Assets. If the AO is both the buyer and seller,<br>the transaction will be listed once for each end of the transaction.|
|---|---|
|*DA_GFACOSeller|Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO<br>is the seller and does not own an Asset at the Commercial Pricing Node<br>(MWh); a transaction related to a contract that has been specifically<br>classified as a Grandfathered Carved-Out Transaction. The seller is<br>defined as the AO that provides the transaction volume at the source<br>Commercial Pricing Node. The transaction volume is always presented<br>as a positive value. Note these transactions will display on the settlement<br>statement above the AO’s Assets. If the AO is both the buyer and seller,<br>the transaction will be listed once for each end of the transaction.|
|*DA_LMP_EN|Hourly Day-Ahead LMP($/MWh); at a Commercial Pricing Node. The<br>Day-Ahead Energy and Operating Reserve Market clearing price for<br>Energy at a given Commercial Pricing Node in the Transmission Provider<br>Region, which is equivalent to the marginal cost of serving demand at<br>the Commercial Pricing Node. The Day-Ahead Locational Margin Price<br>includes the MCC and the MLC.|
|*DA_PHYSBuyer|Hourly Day-Ahead PBT Volume where the AO is the Transaction Buyer<br>(MWh); a Buyer is defined as an AO that receives energy from MISO, at<br>a MISO defined Interface Commercial Pricing Node or EAR Commercial<br>Pricing Node, for export out of MISO. The transaction volume is always<br>presented as a positive value.|
|*DA_PHYSSeller|Hourly Day-Ahead PBT Volume where the AO is the Transaction Seller<br>(MWh); a Seller is defined as an AO that supplies energy to MISO, at a<br>MISO defined Interface Commercial Pricing Node, for import into MISO.<br>The transaction volume is always presented as a positive value.|

*DA_PHYSHVDC <u>Hourly Day-Ahead PBT Volume where the AO is wheeling energy across a HVDC transmission line. Applicable volume corresponds to Physical</u> Bilateral transactions with Schedule Type of “HVDC”. *DA_LMP_ENHVDC_SRC <u>Hourly Day-Ahead LMP ($/MWh); at a Commercial Pricing Node, which</u> is the source of HVDC transaction. *DA_LMP_ENHVDC_SNK <u>Hourly Day-Ahead LMP ($/MWh); at a Commercial Pricing Node, which</u> is the sink of HVDC transaction. **B.6.2 Intermediate Calculations for DA_NASSET_EN** *DA_GFAOBBuyer <u>Hourly Day-Ahead Valid Option B (GFA or ECCH) Transaction Volume</u> (MWh); at a Commercial Pricing Node where the AO is the Transaction Buyer. The equation represents a single validated transaction at a single Commercial Pricing Node. Please refer to the previously defined calculation definition of this component. DA_GFAOBSeller <u>Hourly Day-Ahead Valid Option B (GFA or ECCH) Transaction Volume</u> (MWh); at a Commercial Pricing Node where the AO is the Transaction Seller. The equation represents a single validated transaction at a single Commercial Pricing Node. Please refer to the previously defined calculation definition of this component. DA_FIN_NASSET_VOLSeller <u>Total Hourly Day-Ahead FBT Load obligation volume for an AO at a single Commercial Pricing Node where the AO is sourcing (supplying) FBTs (MWh); this calculation is only performed for Commercial Pricing</u> Nodes where the AO does not own an asset. = Σ Transactions-CN ( DA_FINSeller )   +   Σ Transactions-CN (DA_GFAOBSeller ) DA_FIN_NASSET_VOLBuyer <u>Total Hourly Day-Ahead FBT supply obligation volume for an AO at a single Commercial Pricing Node where the AO is sinking (receiving) FBT</u> (MWh); this calculation is only performed for Commercial Pricing Nodes where the AO does not own an asset. = [   Σ Transactions-CN ( DA_FINBuyer )   +   Σ Transactions-CN ( DA_GFAOBBuyer )   ] *   ( -1 )

DA_GFACO_NASSET_VOLSeller The Total Hourly Carved-Out GFA Transaction Volume for an AO at a <u>single Commercial Pricing Node where the AO is sourcing (supplying) the transactions and does not own an Asset at the Commercial Pricing Node (MWh); This calculation is only performed for non-Interface defined</u> Commercial Pricing Nodes where the AO does not own generation, Load Zone, or DRR assets. If the source Commercial Pricing Node is defined as an Interface Commercial Pricing Node, it is assumed the energy is being delivered to MISO to the defined sink Commercial Pricing Node; hence, the energy volume at the Interface Commercial Pricing Node is not settled. = IF [   Commercial Pricing Node Type = Interface ,   THEN   0 , ELSE   Σ Transactions-CN ( DA_GFACOSeller )   ]

DA_GFACO_NASSET_VOLBuyer The Total Hourly Carved-Out GFA Transaction Volume for an AO at a <u>single Commercial Pricing Node where the AO is sinking (receiving) the transactions and does not own an Asset at the Commercial Pricing Node</u> (MWh); This calculation is only performed for non-Interface defined Commercial Pricing Nodes where the AO does not own generation, Load Zone, or DRR assets. If the sink Commercial Pricing Node is defined as an Interface Commercial Pricing Node, it is assumed the energy is being removed from MISO at the defined source Commercial Pricing Node; hence, the volume at the Interface Commercial Pricing Node is not settled. = IF { Commercial Pricing Node Type = Interface ,   THEN   0 , ELSE   [   Σ Transactions-CN ( DA_GFACOBuyer )   *   ( -1 )   ]   }

DA_PHYS_VOLBuyer <u>Total Hourly Day-Ahead PBT load obligation volume for an AO at a single Interface Commercial Pricing Node or EAR Commercial Pricing</u> Node where the AO is buying PBTs from MISO (MWh).

= Σ Transactions-CN ( DA_PHYSBuyer )

DA_PHYS_VOLSeller

<u>Total Hourly Day-Ahead PBT supply obligation volume for an AO at a single Interface Commercial Pricing Node where the AO is selling PBTs to MISO (MWh).</u> = Σ Transactions-CN [   ( -1 )    *    DA_PHYSSeller   ]

DA_NASSET_VOL

<u>Hourly Day-Ahead Non-Asset Energy Volume (MWh); for an AO. This</u> calculation represents the sum of all schedules and transactions for a Commercial Pricing Node for the AO. This equation is performed for all Commercial Pricing Nodes where the AO does not have an asset. The

result represents the AO's total hourly net non-asset market energy activity other than Virtual Schedules at each Commercial Pricing Node. = DA_PHYS_VOLBuyer    +   DA_PHYS_VOLSeller   + DA_FIN_NASSET_VOLSeller   +  DA_FIN_NASSET_VOLBuyer   + DA_GFACO_NASSET_VOLSeller   +   DA_GFACO_NASSET_VOLBuyer

### **B.6.3 Charge Type Calculation for DA_NASSET_EN**

*^DA_NASSET_EN_HR

<u>Hourly Day-Ahead Non-Asset Energy Amount ($); for an AO. This</u> calculation is only performed for Commercial Pricing Nodes where the AO does not have an asset. The result represents the AO's total hourly charge or credit for all their Non-Asset Market energy activity other than Virtual Schedules and is rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

- = Σ CN (   DA_NASSET_VOL *   DA_LMP_EN   )   +

- [   (   DA_PHYSHVDC   *   DA_LMP_ENHVDC_SRC   )   -

- (   DA_PHYSHVDC   *   DA_LMP_ENHVDC_SNK   )   ]

*DA_NASSET_EN

<u>Day-Ahead Non-Asset Energy Amount ($); for an AO. The result</u> represents the AO's total Operating Day charge or credit for all their transactions and schedules at Commercial Pricing Nodes where they do not own an asset. The formula result is displayed in dollars. = Σ H ( DA_NASSET_EN_HR )

## **B.7 Day-Ahead Congestion Rebate on Carved-Out Grandfathered Agreements (DA_GFACO_RBT_CG)**

The Day-Ahead Congestion Rebate on Carved-Out GFAs Amount represents an AO's total Operating Day rebate of all congestion charges and credits paid in the Day-Ahead FBT Congestion Amount charge type related to Carved-Out GFAs Transactions. The rebate amount is calculated hourly by AO for every valid Carved-Out GFA Transaction where they are buying and/or selling and then is summed to a daily total. Since the original congestion amount can be a charge or credit, likewise the rebate can be a charge or credit depending upon the Commercial Pricing Nodes that are being settled.

For additional information on Carved-Out GFAs Transactions, please refer to the Market Settlements BPM _._

The Day-Ahead Congestion Rebate on Carved-Out GFAs Amount, including determinants, is displayed on the Day-Ahead Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Day-Ahead statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM.

### **B.7.1 Calculation Inputs for DA_GFACO_RBT_CG**

*DA_GFACOBuyer

<u>Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO is the buyer (MWh); a transaction related to a contract that has been</u> specifically classified as a Grandfathered Carved-Out Transaction. The buyer is defined as the AO that receives the transaction volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value.

*DA_GFACOSeller <u>Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO is the seller (MWh); a transaction related to a contract that has been</u> specifically classified as a Grandfathered Carved-Out Transaction. The seller is defined as the AO that provides the transaction volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. *DA_LMP_CGSO <u>Hourly Day-Ahead Congestion Component of the LMP at the source Commercial Pricing Node ($/MWh).</u> *DA_LMP_CGSI <u>Hourly Day-Ahead Congestion Component of the LMP at the sink Commercial Pricing Node ($/MWh).</u> *DA_LMP_CGDP <u>Hourly Day-Ahead Congestion Component of the LMP at the Delivery Point Commercial Pricing Node ($/MWh).</u>

### **B.7.2 Intermediate Calculations for DA_GFACO_RBT_CG**

DA_GFACO_BUY_CG <u>Hourly Total Day-Ahead Carved-Out GFA Buyer Transaction Congestion Charges ($); the amount is the hourly total calculated congestion</u> charges for all Carved-Out GFA Transactions where the AO is the buyer of the transaction. The buyer is defined as an AO that receives the transaction volume at the sink Commercial Pricing Node. = Σ Transactions [   ( DA_GFACOBuyer )   *   (   DA_LMP_CGSI   - DA_LMP_CGDP   )   ]

DA_GFACO_SELL_CG <u>Hourly Total Day-Ahead Carved-Out GFA Seller Transaction Congestion Charges ($); the amount is the hourly total calculated congestion</u> charges for all Carved-Out GFA Transactions where the AO is the seller of the transaction. The seller is defined as an AO that supplies the transaction volume at the source Commercial Pricing Node. = Σ Transactions [   ( DA_GFACOSeller )   *   (   DA_LMP_CGDP   - DA_LMP_CGSO   )    ]

### **B.7.3 Charge Type Calculation for DA_GFACO_RBT_CG**

*^DA_GFACO_RBT_CG_HR <u>Hourly Day-Ahead Congestion Rebate on Carved-Out GFA Transaction Amounts ($); This calculation is performed for Commercial Pricing Nodes</u> where the AO has Day-Ahead Carved-Out GFA Transactions. The result represents the AO's total hourly congestion rebate of charges and credits that were assessed in the Day-Ahead FBT Congestion Amount charge type related to Day-Ahead Carved-Out GFA Transactions. The result is

rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

= (   DA_GFACO_BUY_CG +   DA_GFACO_SELL_CG   )   *   ( -1 )

- *DA_GFACO_RBT_CG

<u>Day-Ahead Congestion Rebate on Carved-Out GFA Transaction Amount</u> ($); is a daily total amount due MISO from an AO from all rebates of congestion on Day-Ahead Carved-Out GFA Transactions.

- = Σ H ( DA_GFACO_RBT_CG_HR )

## **B.8 Day-Ahead Losses Rebate on Carved-Out Grandfathered Agreements (DA_GFACO_RBT_LS)**

The Day-Ahead Losses Rebate on Carved-Out GFAs Amount represents an AO's total Operating Day rebate of all loss charges and credits paid in the Day-Ahead FBT Loss Amount charge type related to Carved-Out GFAs Transactions. The rebate amount is calculated hourly by AO for every valid Carved-Out GFA Transaction where it is buying and/or selling and then is summed to a daily total. Since the original losses amount can be a charge or credit, likewise the rebate can be a charge or credit depending upon the Commercial Pricing Nodes that are being settled.

For additional information on Carved-Out GFAs Transactions, please refer to the Market Settlements BPM.

The Day-Ahead Losses Rebate on Carved-Out GFAs Amount, including determinants, is displayed on the Day-Ahead Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Day-Ahead statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM.

### **B.8.1 Calculation Inputs for DA_GFACO_RBT_LS**

*DA_GFACOBuyer

<u>Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO is the buyer (MWh); a transaction related to a contract that has been</u> specifically classified as a Grandfathered Carved-Out Transaction. The buyer is defined as the AO that receives the transaction volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value.

*DA_GFACOSeller <u>Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO is the seller (MWh); a transaction related to a contract that has been</u> specifically classified as a Grandfathered Carved-Out Transaction. The seller is defined as the AO that provides the transaction volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. *DA_LMP_LSSO <u>Hourly Day-Ahead Losses Component of the LMP at the source Commercial Pricing Node ($/MWh).</u> *DA_LMP_LSSI <u>Hourly Day-Ahead Losses Component of the LMP at the sink Commercial Pricing Node ($/MWh).</u> *DA_LMP_LSDP <u>Hourly Day-Ahead Losses Component of the LMP at the Delivery Point Commercial Pricing Node ($/MWh).</u>

### **B.8.2 Intermediate Calculations for DA_GFACO_RBT_LS**

DA_GFACO_BUY_LS <u>Hourly Total Day-Ahead Carved-Out GFA Buyer Transaction Losses Charges ($); the amount is the hourly total calculated Loss charges for</u> all Carved-Out GFA Transactions where the AO is the buyer of the transaction. The buyer is defined as an AO that receives the transaction volume at the sink Commercial Pricing Node. = Σ Transactions [   ( DA_GFACOBuyer )   *   (   DA_LMP_LSSI   - DA_LMP_LSDP   )   ]

DA_GFACO_SELL_LS <u>Hourly Total Day-Ahead Carved-Out GFA Seller Transaction Losses Charges ($); the amount is the hourly total calculated loss charges for all</u> Carved-Out GFA Transactions where the AO is the seller of the transaction. The seller is defined as an AO that supplies the transaction volume at the source Commercial Pricing Node. = Σ Transactions [   ( DA_GFACOSeller )   *   (   DA_LMP_LSDP   - DA_LMP_LSSO   )    ]

### **B.8.3 Charge Type Calculation for DA_GFACO_RBT_LS**

*^DA_GFACO_RBT_LS_HR <u>Hourly Day-Ahead Losses Rebate on Carved-Out GFA Transaction Amounts ($); This calculation is performed for Commercial Pricing Nodes</u> where the AO has Day-Ahead Carved-Out GFA Transactions. The result represents the AO's total hourly losses rebate of charges and credits that were assessed in the Day-Ahead FBT Loss Amount charge type related to Day-Ahead Carved-Out GFA Transactions. The result is rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

= (   DA_GFACO_BUY_LS   +   DA_GFACO_SELL_LS ) *   ( -1 )

*DA_GFACO_RBT_LS

<u>Day-Ahead Losses Rebate on Carved-Out GFA Transaction Amount ($);</u> is a daily total amount due MISO from an AO from all rebates of losses on Day-Ahead Carved-Out GFA Transactions.

= Σ H ( DA_GFACO_RBT_LS_HR )

## **B.9 Day-Ahead Congestion Rebate on Option B Grandfathered Agreements (DA_GFAOB_RBT_CG)**

The Day-Ahead Congestion Rebate on Option B (GFA or ECCH) FBTs Amount represents an AO's total Operating Day rebate of all congestion charges and credits paid in the Day-Ahead FBT Congestion Amount charge type related to Option B (GFA or ECCH) FBTs. The rebate amount is calculated hourly by AO for every valid Option B FBT where it is buying and/or selling and then is summed to a daily total. Since the original congestion amount can be a charge or credit, likewise the rebate can be a charge or credit depending upon the Commercial Pricing Nodes that are being settled.

Option B FBT that did not pass validation in the Day-Ahead Option B Financial Schedule Validation described in the Market Settlements BPM are not assessed any congestion charges and credits and as such are not assessed any rebates in this charge type.

For additional information on Option B FBTs, please refer to the Market Settlements BPM.

The Day-Ahead Congestion Rebate on GFAOBs Amount, including determinants, is displayed on the Day-Ahead Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Day-Ahead statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM.

### **B.9.1 Calculation Inputs for DA_GFAOB_RBT_CG**

*DA_LMP_CGSO <u>Hourly Day-Ahead Congestion Component of the LMP at the source Commercial Pricing Node ($/MWh).</u> *DA_LMP_CGSI <u>Hourly Day-Ahead Congestion Component of the LMP at the sink Commercial Pricing Node ($/MWh).</u>

*DA_LMP_CGDP <u>Hourly Day-Ahead Congestion Component of the LMP at the Delivery Point Commercial Pricing Node ($/MWh).</u>

### **B.9.2 Intermediate Calculations for DA_GFAOB_RBT_CG**

*DA_GFAOBBuyer <u>Hourly Day-Ahead Valid Option B (GFA or ECCH) FBT Volume (MWh);</u> at a Commercial Pricing Node where the AO is the Transaction Buyer. The equation represents a single validated transaction at a single Commercial Pricing Node. Please refer to the previously defined calculation definition of this component.

*DA_GFAOBSeller <u>Hourly Day-Ahead Valid Option B (GFA or ECCH) FBT Volume (MWh);</u> at a Commercial Pricing Node where the AO is the Transaction Seller. The equation represents a single validated transaction at a single Commercial Pricing Node. Please refer to the previously defined calculation definition of this component.

DA_FIN_GFAOB_BUY_CG <u>Hourly Total Day-Ahead Option B Buyer FBT Congestion Charge ($); the</u> amount is the hourly total calculated congestion charge for all Option B type Day-Ahead FBTs where the AO is the buyer of the transaction. The buyer is defined as an AO that receives the transaction volume at the sink Commercial Pricing Node. = Σ Transactions [   ( DA_GFAOBBuyer )   *   (   DA_LMP_CGSI   - DA_LMP_CGDP   )   ]

DA_FIN_GFAOB_SELL_CG

<u>Hourly Total Day-Ahead Option B (GFA or ECCH) Seller FBT Congestion Charge ($); the amount is the hourly total calculated</u> congestion charge for all Option B type Day-Ahead FBTs where the AO is the seller of the transaction. The seller is defined as an AO that supplies the transaction volume at the source Commercial Pricing Node. = Σ Transactions [   ( DA_GFAOBSeller )   *   (   DA_LMP_CGDP   - DA_LMP_CGSO   )    ]

### **B.9.3 Charge Type Calculation for DA_GFAOB_RBT_CG**

*^DA_GFAOB_RBT_CG_HR <u>Hourly Day-Ahead Congestion Rebate on GFAOB Transaction Amount</u> ($); this calculation is performed for Commercial Pricing Nodes where the AO has Day-Ahead Option B FBTs. The result represents the AO's total hourly rebate of charges and credits that were assessed in the DayAhead FBT Congestion Amount on GFAOBs. The result is rounded to the nearest cent.

= (   DA_FIN_GFAOB_BUY_CG +   DA_FIN_GFAOB_SELL_CG   )   * ( -1 ) *DA_GFAOB_RBT_CG <u>Day-Ahead Congestion Rebate on GFAOB Transactions Amount ($); is a</u> daily total amount due MISO from an AO from all rebates of congestion on Option B Day-Ahead FBTs. The formula result is displayed in dollars. = Σ H ( DA_GFAOB_RBT_CG_HR )

## **B.10 Day-Ahead Losses Rebate on Option B Grandfathered Agreements (DA_GFAOB_RBT_LS)**

The Day-Ahead Losses Rebate on GFAOBs Amount represents an AO's total Operating Day rebate of the difference between Marginal Losses and System Losses paid in the Day-Ahead FBT Loss Amount charge type related to GFAOBs FBTs. Note that Option B ECCH FBTs do not qualify for the losses rebate. All valid GFAOB FBTs are assessed the full loss charge or credit per the Day-Ahead FBT Loss Amount and receive a rebate of the difference between Marginal Losses and System Average Losses. The rebate amount is calculated hourly by AO for every valid GFAOB FBT where it is buying and/or selling and then is summed to a daily total. Since the original loss amount can be a charge or credit, likewise the rebate can be a charge or credit depending upon the Commercial Pricing Nodes that are being settled.

GFAOB FBT seller Marginal Losses is equal to the transaction volume multiplied by the difference between the MLC of the LMP at the Delivery Point and source Commercial Pricing Nodes. GFA FBT buyer Marginal Losses is equal to the transaction volume multiplied by the difference between the MLC of the LMP at the sink and Delivery Point Commercial Pricing Nodes.

The buying and selling MPs of GFAOBs are refunded a portion of their loss charges (and credits). The refund rate is fixed in the Tariff and is set in the Market Settlement System as a factor that displays on the Day-Ahead Settlement Statement. MISO funds the loss rebates from Day-Ahead Over-Collected Losses fund.

GFAOB FBTs that did not pass the Day-Ahead Option B Financial Schedule Validation described in the Market Settlements BPM , are not assessed any loss charges and credits and as such are not assessed any rebates in this charge type.

For additional information on GFAOBs FBTs, please refer to the Market Settlements BPM.

The Day-Ahead Losses Rebate on GFAOBs Amount, including determinants, is displayed on the Day-Ahead Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Day-Ahead statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM.

### **B.10.1 Calculation Inputs for DA_GFAOB_RBT_LS**

*DA_LMP_LSSO <u>Hourly Day-Ahead Loss Component of the LMP at the source Commercial Pricing Node ($/MW).</u> *DA_LMP_LSSI <u>Hourly Day-Ahead Loss Component of the LMP at sink Commercial Pricing Node ($/MW).</u> *DA_LMP_LSDP <u>Hourly Day-Ahead Loss Component of the LMP at Delivery Point Commercial Pricing Node ($/MW).</u> *GFA_AVG_LOSS_PCT <u>GFA Average Loss Rate Percentage (%); is the percentage of MISO</u> system average loss rate divided by MISO average marginal loss rate.

### **B.10.2 Intermediate Calculations for DA_GFAOB_RBT_LS**

*DA_GFAOBBuyer <u>Hourly Day-Ahead Valid GFAOB FBT Volume (MWh); at a Commercial</u> Pricing Node where the AO is the Transaction Buyer. The equation represents a single validated transaction at a single Commercial Pricing Node. Please refer the previously defined calculation definition of this component. *DA_GFAOBSeller <u>Hourly Day-Ahead Valid GFAOB FBT Volume (MWh); at a Commercial</u> Pricing Node where the AO is the Transaction Seller. The equation represents a single validated transaction at a single Commercial Pricing Node. Please refer to the previously defined calculation definition of this component. DA_FIN_GFAOB_BUY_LS <u>Hourly Total Day-Ahead Buyer GFAOB FBT Loss Charge ($); the</u> amount is the hourly total calculated loss charge for all GFAOB type Day-Ahead FBTs where the AO is the buyer of the transaction. The

buyer is defined as an AO that receives the transaction volume at the sink Commercial Pricing Node.

= Σ Transactions [   (   IF ( Pre 888 Loss Flag = “B” ,

THEN   DA_GFAOBBuyer , ELSE   0   )

<!-- Start of picture text -->
*   (   DA_LMP_LSSI   -   DA_LMP_LSDP   )   ]<br><!-- End of picture text -->

DA_FIN_GFAOB_SELL_LS <u>Hourly Total Day-Ahead Seller GFAOB FBT Loss Charge ($); the</u>

amount is the hourly total calculated loss charge for all GFAOB type Day-Ahead FBTs where the AO is the seller of the transaction. The seller is defined as an AO that supplies the transaction volume at the source Commercial Pricing Node.

<!-- Start of picture text -->
= Σ Transactions [   (  IF ( Pre 888 Loss Flag = “B” ,<br><!-- End of picture text -->

THEN   DA_GFAOBSeller , ELSE   0   )

<!-- Start of picture text -->
*   (   DA_LMP_LSDP   -   DA_LMP_LSSO   )    ]<br><!-- End of picture text -->

### **B.10.3 Charge Type Calculation for DA_GFAOB_RBT_LS**

*^DA_GFAOB_RBT_LS_HR <u>Hourly Day-Ahead Losses Rebate on GFAOB FBTs ($); the sum of all</u> the loss charges and credits that an AO was assessed for GFAOB FBTs in Day-Ahead FBT Loss Amount and calculates the AO's hourly rebate amount. The formula result is per Hour and rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

<!-- Start of picture text -->
= (  DA_FIN_GFAOB_BUY_LS +   DA_FIN_GFAOB_SELL_LS   )   *<br>[   1   -   (   GFA_AVG_LOSS_PCT   /   100   )   ]   *   ( -1 )<br><!-- End of picture text -->

*DA_GFAOB_RBT_LS

<u>Day-Ahead Losses Rebate on GFAOB FBTs ($); a daily total amount for</u> GFAOB FBT loss rebates for an AO. The formula result is displayed in dollars.

<!-- Start of picture text -->
= Σ H ( DA_GFAOB_RBT_LS_HR )<br><!-- End of picture text -->

## **B.11 Day-Ahead Revenue Sufficiency Guarantee Distribution Amount (DA_RSG_DIST)**

The Day-Ahead Revenue Sufficiency Guarantee Make Whole Payment Amount (DA_RSG_MWP) is funded hourly by MISO using the Day-Ahead RSG Distribution Amount (DA_RSG_DIST) charge type.

The total Day-Ahead RSG MWP Amount is summed for each Hour for all AOs and is funded through the Day-Ahead RSG Distribution Amount. The Day-Ahead RSG MWP Amount comprises payments for Resources that are a Voltage and Local Reliability Commitment (VLRC) and other payments for Resources that are not a VLRC.

For a Day-Ahead RSG MWP that is not the result of a VLRC, the distribution amount is charged to each AO in proportion to its daily total Day-Ahead withdrawal volume compared to the total MISO Day-Ahead withdrawal volume. Electrial Storage Resource withdrawals are exempt from this distribution. The Day-Ahead withdrawal volume includes: cleared Day-Ahead fixed demand Bids and price sensitive demand Bids (DA_SCHD), cleared virtual demand Bids (DA_VSCHD), and cleared Day-Ahead export PBTs (DA_PHYSBuyer). Demand Bid volume is, however, reduced by the GFA CarvedOut Load volume (*DA_GFACOBuyer ) when the transaction sinks at a node owned by the AO. Both demand volume and virtual demand Bid volume are ignored when the Asset Owner is exempt from DA_RSG_DIST at the Commercial Pricing Node.

For Day-Ahead RSG MWP that is the result of a VLRC, the distribution amount is charged to each AO within the benefited Local Balancing Authority(s) (LBA), in proportion to its total Real-Time withdrawal value compared to the total Real-Time withdrawal volume for all AOs in the benefited LBA(s).

The Day-Ahead RSG Distribution Amount, including determinants, is displayed on the Day-Ahead Energy and Operating Reserve Market Settlement Statement.

### **B.11.1 Calculation Inputs for DA_RSG_DIST**

*DA_PHYSBuyer <u>Hourly Day-Ahead PBT Volume where the AO is the Transaction Buyer</u> (MWh); a Buyer is defined as an AO that receives energy from MISO, at

a MISO defined Interface Commercial Pricing Node or EAR Commercial Pricing Node, for export out of MISO. The transaction volume is always presented as a positive value. *DA_PHYSSeller <u>Hourly Day-Ahead PBT Volume where the AO is the Transaction Seller</u> (MWh); a Seller is defined as an AO that supplies energy to MISO, at a MISO defined Interface Commercial Pricing Node, for import into MISO. The transaction volume is always presented as a positive value. DA_ELMP_MWP_HR <u>Hourly Total Day-Ahead ELMP MWPs Credit Amount ($); for a given</u> Asset Owner at a Commercial Pricing Node. Please refer to the previous definition. DA_RSG_ASSET_CR_HR <u>Hourly Daily Day-Ahead RSG Credit Amount for a Generation Resource asset ($); Please refer to the calculation of this component located</u> elsewhere in this document. *DA_SCHD <u>Hourly Day-Ahead Asset Schedule Volume (MWh); the Day-Ahead Asset</u> Schedule Volume is the market cleared offered generation, bid Load or offered DRR schedule by asset. A positive schedule represents a Load obligation and a negative schedule represents a supply obligation. There can be only a single schedule per asset. *DA_VSCHD <u>Hourly Day-Ahead Net Virtual Schedule Volume for a Commercial Pricing Node (MWh); the Day-Ahead Net Virtual Schedule Volume is the</u> net Day-Ahead Energy and Operating Reserve Market cleared Bid and Offered Virtual Schedule volume by AO by Commercial Pricing Node by Hour. A positive volume represents a net Load obligation and a negative volume represents a net supply obligation. *DA_GFACOBuyer <u>Hourly Day-Ahead Carved-Out Grandfathered Agreement Transaction Volume where the Asset Owner is the buyer and owns an Asset at the Commercial Pricing Node (MWh); a transaction related to a contract that</u> has been specifically classified as a Grandfathered Carved-Out Transaction. The buyer is defined as the Asset Owner that receives the transaction volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value. Note these transactions will display on the Settlement Statement along with the Asset Owner’s Assets. If the Asset Owner is both the buyer and seller, the transaction will be listed once for each end of the transaction. For additional

||information on Carved-Out Grandfathered Agreements Transactions,<br>please refer to Business Practice Manual for Market Settlements.|
|---|---|
|*DA_RSG_DIST_XMPT|Day-Ahead Revenue Sufficiency Guarantee Exemption for a Commercial<br>Pricing Node(flag); a “Y” value indicates the Commercial Pricing Node is<br>exempt from DA_RSG_DIST charges for the Operating Day.|
|ICPSL_FCT|Daily Internally Commercially Pseudo-tied Load Factor (FCT); The Daily<br>Load Weighing Factor for an EP Node internally commercially pseudo<br>tied to a CP Node. This factor is calculated in DART.|
|*LRS_XMPT|Nodal Exemption of Withdrawal from Load Ratio Share (Flag); a“Y”<br>value indicates that withdrawal at the Commercial Pricing Node is not<br>included in an AO’s Load Ratio Share for the Operating Day.|
|*RT_ICPSL_ACT_MTR|Hourly Real-Time Internally Commercially Pseudo-tied Load Metered<br>Actual Volume (MWh); Hourly meter volume for an EP Node which is<br>internally commercially pseudo tied into an internal LBA different than the<br>associated CP Node's internal LBA. Metered volume may be actual or<br>estimated provided by the MDMA.|
|*RT_GFACO|Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is<br>the Buyer or Seller at a Commercial Pricing Node(MWh); a transaction<br>related to a contract that has been specifically classified as a<br>Grandfathered Carved-Out Transaction. All Day-Ahead Carved-Out GFA<br>Transaction must have a corresponding Real-Time Carved-Out GFA<br>Transaction, but a Real-Timed Carve-Out Grandfathered Transaction<br>does not need to have a corresponding Day-Ahead Transaction. The<br>buyer is defined as the AO that receives the transaction volume at the<br>sink Commercial Pricing Node. The transaction volume is always<br>presented as a positive value. If the AO is both the buyer and seller, the<br>transaction will be listed once for each end of the transaction.|
|* VLR_ALC_FCT|Voltage and Local Reliability Allocation Factor;represents the<br>percentage that a given MWP is attributable to a Voltage and Local<br>Reliability Commitment and that will be allocated to Voltage and Local<br>Reliability.|
|VLR_LBA_DIST_FCT|Voltage and Local Reliability Local Balancing Authority  Distribution<br>Factor; represents for a given, studied Voltage and Local Reliability<br>Issue, the percentage that a given MWP is attributable to a Voltage and|

Local Reliability Commitment, adjusted for the VLR_ALC_FCT, and that will be allocated to a given Local Balancing Authority.

VLR_FL Hourly Day-Ahead Voltage and Local Reliability Flag (flag): A value of ”1” indicates an hourly MWP amount which is the result of a Resource called on for a Voltage and Local Reliability Commitment. A value of ”0” indicates the hourly MWP amount is not the result of a Voltage and Local Reliability Commitment.

### **B.11.2 Intermediate Calculations for DA_RSG_DIST**

AEW

<u>Hourly Actual Energy Withdrawal (MWh); this value represents the</u> billable meter volume, which is actual meter volume, or, if unavailable, Metered Alternate Volume, less LBA residual load volume (RT_ADJ_MTR). = MAX(RT_BLL_MTR – RT_ADJ_MTR,0)

*MISO_DA_NVLR_RSG_MWP (Hourly) MISO Day-Ahead Non Voltage and Local Reliability RSG MWP <u>Amount ($); represents the sum of all Day-Ahead RSG MWPs made to</u> generation resources that result from a Non Voltage and Local Reliability Commitment for a specific Hour. = Σ MISO IF VLR_FL = 1 THEN DA_RSG_ASSET_CR_HR * (1 – VLR_ALC_FCT) ELSE DA_RSG_ASSET_CR_HR

DA_ASSET_DEMD <u>Hourly Total Day-Ahead Cleared Asset Schedule Withdrawal Demand Volume by Asset Owner (MWh); The cleared Asset Schedule withdrawal</u> demand volume represents the sum of all of an Asset Owner's DayAhead Assets that act as a Load on the system reduced by the GFACO transactions Volume at a Commercial Pricing Node owned by the Asset Owner. = Σ AO- CN   MAX   {   [   MAX ( DA_SCHD, 0 )   -   Σ Transactions ( DA_GFACOBuyer ) ], 0   } * IF { DA_RSG_DIST_XMPT=”Y”, THEN 0, ELSE 1 } DA_VIRT_DEMD <u>Hourly Total Day-Ahead Cleared Virtual Withdrawal Demand Volume by Asset Owner (MWh); the cleared virtual withdrawal demand volume</u> represents the sum of all of an Asset Owner's net Virtual Schedules that act as a Load on the system.

= Σ CN [    MAX ( DA_VSCHD, 0 )    ] * IF [ DA_RSG_DIST_XMPT=”Y”, THEN 0, ELSE 1 ] DA_PHYS_TRNS <u>Hourly Day-Ahead PBT Volume per AO by Transaction (MWh);</u> Transactions that only import into MISO result in a negative total. Transactions that only export from MISO result in a positive total. Wheel through transactions (through and out) result in a zero net total. = DA_PHYSBuyer   +   [   DA_PHYSSeller   *   ( -1 )   ] DA_PHYS_EXP <u>Hourly Total Day-Ahead Physical Export Volume for an AO (MWh); the</u> daily sum of PBT export volumes originating inside of MISO. This total results in the exclusion of wheel through transactions and imports. = Σ Transaction [   MAX ( DA_PHYS_TRNS, 0 )   ] *DA_RSG_DIST_VOL <u>Hourly Total Day-Ahead RSG Distribution Volume (MWh); for an AO.</u> = DA_ASSET_DEMD   +   DA_VIRT_DEMD   +   DA_PHYS_EXP *MISO_DA_RSG_DIST_VOL <u>Hourly MISO Day-Ahead RSG Distribution Volume (MWh)</u> = Σ MISO ( DA_RSG_DIST_VOL )

DA_RSG_DIST_FCT <u>Hourly Day-Ahead RSG Distribution Factor by AO (factor); the sum of</u> MWPs for the Day-Ahead Energy and Operating Reserve Market in each Hour is allocated and charged to AOs in proportion to the hourly sum of their Day-Ahead Load Obligations (cleared DA Fixed Demand Bids and Price Sensitive Demand Bids, cleared Virtual Demand Bids, and cleared DA exports) for the Hour. = (   DA_RSG_DIST_VOL   /   MISO_DA_RSG_DIST_VOL   )

* DA_NVLR_RSG_DIST_HR Hourly Day-Ahead RSG Distribution Amount ($); by AO by Hour, represents the AO’s total hourly revenue allocation of the Non Voltage and Local Reliability charge for the DA RSG MWP Amount. =   MISO_DA_NVLR_RSG_MWP   * DA_RSG_DIST_FCT   *   ( -1 )

### **B.11.3 Intermediate Calculation for Day-Ahead Voltage and Local Reliability Revenue Sufficiency Guarantee Distribution (DA_VLR_RSG_DIST)**

*RT_ ICPSL_BLL_MTR <u>Hourly Real-Time Internally Commercially Pseudo-tied Load Billable Metered Volume (MWh); Hourly billable meter volume for an EP Node</u> which is internally commercially pseudo tied into an internal LBA different than the associated CP Node's internal LBA. Actual meter data will be

used if available; otherwise an alternate meter volume will be calculated using the ICPSL_FCT and the associated CP Node(s) RT_BLL_MTR data. = IF (RT_ICPSL_ACT_MTR is Null, THEN RT_BLL_MTR * ICPSL_FCT, ELSE RT_ICPSL_ACT_MTR) * AO_LBA_AEW <u>Hourly Total Asset Owner Real-Time Actual Energy Withdrawal Volume for an LBA (MW): for a given AO in a given LBA. . For an EP Node which</u> is internally commercially pseudo tied into an internal LBA different than the associated CP Node's internal LBA, the RT_ICPSL_BLL_MTR will be subtracted from the CP Node's AO_LBA_AEW and added to the EP Node's AO_LBA_AEW. =  ∑ AO LBA  [IF LRS_XMPT = “Y”, THEN 0, ELSE MAX(AEW – RT_GFACOBuyer + (IF EP Node LBA = AO LBA, THEN RT_ICPSL_BLL_MTR, ELSE – RT_ICPSL_BLL_MTR), 0)] * LBA_AEW <u>Hourly Total Real-Time Actual Energy Withdrawal Volume for an LBA (MW): for a given LBA.</u> =  ∑ LBA (AO_LBA_AEW) DA_VLR_ASSET_CR <u>Hourly Day-Ahead RSG Credit Amount for a Generation Resource committed for Voltage and Local Reliability. ($); for a given Resource</u> and Voltage or Local Reliability Issue, the portion of the MWP that is allocated to Voltage and Local Reliability. = IF VLR_FL =1 THEN DA_RSG_ASSET_CR_HR * VLR_ALC_FCT ELSE 0 * DA_VLR_LBA_ASSET_CR <u>Hourly Day-Ahead MWP Asset Credit for VLR Payable by a Discrete LBA ($/MWh); the portional amount of LBA credits one Asset Credit</u> attributable to VLR for which a given LBA’s load is liable. = _∑ LBA  (_ VLR_LBA_DIST_FCT VLR_LBA * DA_VLR_ASSET_CR ) *AO_LBA_AEW_FCT <u>Hourly Asset Owner Portion of Total LBA AEW (factor); for a given</u> AO and a given LBA. = AO_LBA_AEW / LBA_AEW DA_VLR_AO_DIST <u>Hourly Real-Time RSG Distribution Amount for Voltage and Local Reliability ($); that portion of an LBAs credits for Voltage and Local Reliability Commitment, for which a given AO in one LBA is liable.</u>

   - = DA_VLR_LBA_ASSET_CR * AO_LBA_AEW_FCT

- DA_VLR_RSG_DIST_HR <u>Hourly Day-Ahead Voltage and Local Reliability RSG Distribution Amount ($): for an AO. Total Amount for all VLR commitment Asset</u> Credits payable by an Asset Owner.

   - = ∑ AO (DA_VLR_AO_DIST) * ( -1 )

### **B.11.4 Intermediate Calculations for DA_ELMP_MWP_DIST**

*MISO_DA_ELMP_MWP

<u>Hourly Total MISO Day-Ahead ELMP MWPs Amount ($); represents the</u> sum of all Day-Ahead RSG MWPs made to those price sensitive transactions that result from Day-Ahead Must-Run Commitment, Price Sensitive Demand Bid, Virtual Transaction, Dispatchable Import and Export Schedules including EAR Dispatchable Export Schedules, and UP-to-TUC Interchange Schedules for a specific Hour. = ΣMISO (DA_ELMP_MWP_HR)

- DA_ELMP_MWP_DIST_HR <u>Hourly Day-Ahead ELMP MWP Distribution Amount ($); by AO by Hour,</u>

   - represents the AO’s total hourly revenue allocation of the Non Voltage and Local Reliability charge for the DA ELMP MWP Amount.

   - = MISO_DA_ELMP_MWP * DA_RSG_DIST_FCT * (-1)

### **B.11.5 Charge Type Calculation for Day-Ahead Revenue Sufficiency Guarantee Distribution (DA_RSG_DIST)**

- *^DA_RSG_DIST_HR

<u>Hourly Day-Ahead RSG Distribution Amount ($); by AO by Hour. The</u> result represents the AO's total hourly revenue allocation of the charge for RSG MWP Amount. The formula result is per Hour and rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

   - =   ( DA_NVLR_RSG_DIST_HR + DA_VLR_RSG_DIST_HR + DA_ELMP_MWP_DIST_HR)

- *DA_RSG_DIST

<u>Day-Ahead RSG Distribution Amount ($); is the sum of all hours of an</u> Operating Day for an AO.

= Σ H ( DA_RSG_DIST_HR )

## **B.12 Day-Ahead Revenue Sufficiency Guarantee Make Whole Payment Amount (DA_RSG_MWP)**

Generation Resources, Electric Storage Resources with a Commitment Status of Emergency, and Demand Response Resources – Type II that are economically committed by MISO and scheduled in the Day-Ahead Energy and Operating Reserve Market are guaranteed recovery of their Start-Up, No-Load, Energy, and Operating Reserve Costs, collectively referred to as Total Production Costs. Demand Response Resources – Type I that are committed by MISO and scheduled in the Day-Ahead Energy and Operating Reserve Market are guaranteed recovery of their Shut-Down, Hourly Curtailment, and Energy Costs, collectively referred to as Total Production Costs. On an hourly basis, the Market Settlements Post Operating Processor process determines whether a Resource has met the eligibility requirements to have their Production Costs and Operating Reserve Costs guaranteed. The Day-Ahead settlement calculation compares whether the asset's combined Energy, Regulating Reserve, Spinning Reserve, Supplemental Reserve, Ramp Capability, and Short-Term Reserve market value for all of the eligible hours for the Operating Day exceeds the combined value of the Production Costs and Operating Reserve Costs for those same hours. The asset's value is calculated without regard to FBTs. If the total daily value is less than the total daily Production Cost amount, the difference is credited to the AO as a Day-Ahead RSG MWP Amount.

Day-Ahead RSG MWP Amounts for economic commitment purposes other than Voltage and Local Reliability Commitments (VLRC) may be mitigated for Generation Resources by asset by day when production Offer and Operating Reserve Offer for the Operating Day exceed the Independent Market Monitor's (IMM’s) pre-determined reference tolerances. These actions prevent AOs from exercising undue influence when their Generation Resources are known to be in demand for reliability in a local area. There is no mitigation of Day-Ahead RSG MWP Amounts for Demand Response Resources – Type I and Type II.

Day-Ahead RSG MWP Amounts may also be mitigated for Generation Resources by asset by day for Voltage and Local Reliability Commitment (VLRC) requirements. Mitigation may be warranted when any of the following values exceed the Independent Market Monitor’s (IMM’s) pre-determined reference tolerances:

- Generation Offers

- Economic Minimum

- Minimum Run Time

The settlement statement displays an "IMM RSG MITIGATION" flag indicating when a particular Generation Resource asset Day-Ahead RSG MWP Amount has been mitigated.

An IMM RSG MITIGATION value of "N" indicates no mitigation had been performed; a value of "Y" indicates that the Day-Ahead RSG MWP was mitigated for the Operating Day.

When no mitigation had been performed the IMM values are not displayed on the Settlement Statement.

The Day-Ahead RSG MWP Amount, including determinants, is displayed on the DayAhead Energy and Operating Reserve Market Settlement Statement.

### **B.12.1 Calculation Inputs for DA_RSG_MWP**

*DA_RSG_PC

<u>Day-Ahead RSG Production Cost (Offer) Amount ($); hourly production</u> Offer calculated by DART that includes Start-Up, No-Load, Energy and Operating Reserve Offer for a Generation Resource, Electric Storage Resource and DRR II or Shut-Down, Hourly Curtailment and Energy Offer for a DRR I. DART averages the awarded production Offer across all eligible hours of the Operating Day. Eligible periods spanning midnight have the Start-Up (Shut-Down) value averaged across the prior day to midnight period only. DART determines each Resource's eligibility for full or partial Start-Up (Shut-Down) Offer based upon any previous status including whether it is a hot, intermediate or cold start condition. The total hourly eligible production cost value is calculated by DART for each Resource and provided to Market Settlements. Production Offers are shown as positive values. Day-Ahead production Offers only display on statements when values have been provided by the DART. In the absence of any displayed values, the participant can assume they are zero for every Hour.

*DA_RSG_MIT_PC

<u>Day-Ahead Mitigated RSG Production Cost (Offer) Amount ($); hourly</u> mitigated Start-Up cost, No-Load costs, Energy Offer and Operating Reserve cost amount provided by the IMM for a Generation Resource. Mitigated Production Costs are shown as positive values. Day-Ahead IMM Production Costs only display on statements when values have been provided by the DART or the IMM System. In the absence of any displayed values, the participant can assume they are zero for every Hour.

*DA_RSG_ELIGIBILITY

(Hourly) Day-Ahead RSG Eligibility (flag); an hourly flag that indicates whether an asset is eligible to receive their Production Costs for the Hour. The eligibility is determined by DART when the Day-Ahead Energy and Operating Reserve Market is cleared. A "Y" indicates the asset is eligible for the Hour and an "N" indicates the asset is not eligible for the Hour. Day-Ahead RSG eligibility status only displays on statements when Production Cost values have been provided by DART or the IMM System. In the absence of any displayed values, the participant assumes the unit eligibility is “N”. The DA_RSG_ELIGIBILITY is set to “Y” whenever the asset has been guaranteed to receive their production costs.

*IMM(DA)_RSG_MITIGATION <u>Daily Day-Ahead IMM RSG Mitigation flag (Y or N); a daily flag indicating</u> whether a Generation Resource asset's Day-Ahead revenue sufficiency MWP had been mitigated by the IMM. An IMM RSG MITIGATION value of "N" indicates no mitigation had been performed; a value of "Y" indicates that the Day-Ahead RSG MWP was mitigated for the Operating Day for the generation asset.  Once IMM mitigates a resource this flag will remain with value of “Y”, even in the event of IMM reversing mitigation on an appeal from the asset owner, In this scenario, IMM will re-submit mitigated offers that are equal to the original resource offers. *DA_SCHDGen <u>Hourly Day-Ahead Asset Schedule Volume for a Resource asset (MWh);</u> the Day-Ahead Asset Schedule Volume for a Resource asset is the market cleared Day-Ahead Asset schedule. Only Resource schedules, excluding DRR II Resources, are considered in this charge type. A positive schedule represents a Load obligation and a negative schedule represents a Resource obligation. *DA_IMM_RSG_MWH <u>Hourly Day-Ahead Asset Mitigated Volume for a Resource asset (MWh);</u> hourly mitigated Economic Minimum volume provided by the IMM for a Generation Resource. Day-Ahead IMM RSG MWH values are only displayed on statements when the values have been provided by the IMM. In the absence of any displayed values, the participant can assume they are zero for every Hour. *DA_LMP_EN <u>Hourly Day-Ahead LMP ($/MWh); at a Commercial Pricing Node. The</u> Day-Ahead Energy and Operating Reserve Market clearing price for Energy at a given Commercial Pricing Node in the Transmission Provider Region, which is equivalent to the marginal cost of serving demand at the Commercial Pricing Node. The Day-Ahead Locational Margin Price includes the MCC and the MLC. *DA_SET_REG_VOL <u>Hourly Day-Ahead Regulation Operation Volume (MWh); the amount of</u> Regulating Reserve in the Day-Ahead Energy and Operating Reserve Market for a qualified Resource. *DA_REG_MCP <u>Hourly Day-Ahead Regulation Market Clearing Price ($/MWh); the hourly</u> Regulating Reserve Market Clearing Price at a Commercial Pricing Node.

|*DA_SET_SPIN_VOL|Hourly Day-Ahead Spinning Reserve Operation Volume(MWh); the<br>amount of Spinning Reserve in the Day-Ahead Energy and Operating<br>Reserve Market for a qualified Resource.|
|---|---|
|*DA_SPIN_MCP|Hourly Day-Ahead Spinning Reserve Market Clearing Price($/MWh); the<br>hourly Spinning Reserve Market Clearing Price at a Commercial Pricing<br>Node.|
|*DA_SET_SUPP_VOL|Hourly Day-Ahead Supplemental Reserve Operation Volume(MWh); the<br>amount of Supplemental Reserve in the Day-Ahead Energy and<br>Operating Reserve Market for a qualified Resource.|
|*DA_SUPP_MCP|Hourly Day-Ahead Supplemental Reserve Market Clearing Price<br>($/MWh); the hourly Supplemental Reserve Market Clearing Price at a<br>Commercial Pricing Node.|
|*DA_DRC_VOL|Hourly Day-Ahead Cleared Down Ramp Capability Volume(MWh); the<br>amount of Down Ramp Capability cleared in the Day-Ahead Energy and<br>Operating Reserve Market by a participating Resource.|
|*DA_DRC_MCP|Hourly Day-Ahead Down Ramp Capability Market Clearing Price<br>($/MWh); the hourly Down Ramp Capability Market Clearing Price at a<br>Commercial Pricing Node.|
|*DA_URC_VOL|Hourly Day-Ahead Cleared Up Ramp Capability Volume(MWh); the<br>amount of Up Ramp Capability cleared in the Day-Ahead Energy and<br>Operating Reserve Market by a participating Resource.|
|*DA_URC_MCP|Hourly Day-Ahead Up Ramp Capability Market Clearing Price($/MWh);<br>the hourly Up Ramp Capability Market Clearing Price at a Commercial<br>Pricing Node.|
|*DA_STR_VOL|Hourly Day-Ahead Short-Term Reserve Volume(MWh); the amount of<br>Short-Term Reserve in the Day-Ahead Energy and Operating Reserve<br>Market for a qualified Resource.|
|*DA_STR_MCP|Hourly Day-Ahead Short-Term Reserve Market Clearing Price($/MWh);<br>the hourly Short-Term Reserve Market Clearing Price at a Commercial<br>Pricing Node.|

### **B.12.2 Intermediate Calculations for DA_RSG_MWP**

IF

The “IF” logical statement is a conditional test that returns one value if a condition you specify evaluates to TRUE and another value if it evaluates to FALSE. { An example of the IF ( logical_test, THEN value_if_true, ELSE value_if_false) }

DA_DRRII_SCHD_VOL

Hourly Day-Ahead DRR II Schedule Volume (MWh); the calculated volume representing injection for a DRR II resource in the Day-Ahead Market. This injection volume for the DRR II resource is calculated as minus one times the difference between the Day-Ahead dispatch maximum and the Day-Ahead Schedule withdrawal bid volume for the DRR II. Please refer to the previously defined calculation definition of this component.

DA_RSG_EN_VAL

<u>Hourly Day-Ahead Revenue Sufficiency Market Energy Amount ($); this</u> amount represents the hourly cleared Day-Ahead asset schedule energy value of an asset when it is committed by MISO combined with the revenue obtained for Operating Reserve, Ramp Capability, and ShortTerm Reserve clearing volumes in the Day-Ahead Energy and Operating Reserve Market. The calculation is performed for every Hour where the DART has determined the asset has met the eligibility requirement for the Hour. The value is calculated by multiplying the cleared asset energy schedule by the LMP at the Commercial Pricing Node without regard for FBTs and then adding the Operating Reserve, Ramp Capability, and Short-Term Reserve revenue.

= IF {

(  DA_RSG_ELIGIBILITY   =   "Y" ) ,

THEN   [   (  MIN (   DA_SCHDGEN + DA_DRRII_SCHD_VOL, 0 )  *   DA_LMP_EN  )  +

(   (   (  DA_SET_REG_VOL * DA_REG_MCP  )  +

(  DA_SET_SPIN_VOL * DA_SPIN_MCP  )  +

(  DA_SET_SUPP_VOL * DA_SUPP_MCP  ) +

(  DA_URC_VOL * DA_URC_MCP  ) +

(  DA_DRC_VOL * DA_DRC_MCP  ) +

(  DA_STR_VOL  * DA_STR_MCP  ) )   *   (-1)   )   ] , ELSE   0   }

DA_RSG_EN_VAL_TOTAL <u>Daily Day-Ahead Revenue Sufficiency Market Energy Amount for a Resource asset ($); the daily summation of hourly Day-Ahead Revenue</u> Sufficiency Market Energy Amount. = Σ H ( DA_RSG_EN_VAL )

DA_IMM_RSG_EN_VAL

<u>Hourly Day-Ahead IMM Revenue Sufficiency Market Energy Amount ($);</u> this amount represents the hourly mitigated energy value of an asset combined with the revenue obtained for Operating Reserve, Ramp Capability, and Short-Term Reserve clearing volumes in the Day-Ahead Energy and Operating Reserve Market. The calculation is performed for every Hour where the IMM mitigated a generation resource. The value is calculated by multiplying the mitigated Economic Minimum volume provided by the IMM by the LMP at the Commercial Pricing Node without regard for FBTs and then adding the Operating Reserve, Ramp Capability, and Short-Term Reserve revenue. = IF { (  IMM_(DA)_RSG_MITIGATION = ”Y”) , THEN   [ (  MIN (   DA_IMM_RSG_MWH * -1, 0   )  * DA_LMP_EN  )  + (   (   (  DA_SET_REG_VOL * DA_REG_MCP  )  + (  DA_SET_SPIN_VOL * DA_SPIN_MCP  )  + (  DA_SET_SUPP_VOL * DA_SUPP_MCP  ) + (  DA_URC_VOL * DA_URC_MCP  ) + (  DA_DRC_VOL * DA_DRC_MCP  ) + (  DA_STR_VOL  * DA_STR_MCP  ) )   *   (-1)   )   ] , ELSE   0   }

DA_IMM_RSG_EN_VAL_TOTAL <u>Daily Day-Ahead IMM Revenue Sufficiency Market Energy Amount for a Resource asset ($); the daily summation of hourly Day-</u> Ahead IMM Revenue Sufficiency Market Energy Amount. = Σ H ( DA_IMM_RSG_EN_VAL )

DA_PC_AMT <u>Hourly Day-Ahead RSG Production Cost Amount for a Resource asset</u> ($); the hourly Day-Ahead RSG Production Cost credit amount. = IF {   DA_RSG_ELIGIBILITY   =   "Y", THEN   [   (   DA_RSG_PC   )   *   ( -1 )   ], ELSE   0   }

DA_PC_AMT_MIT

<u>Hourly Day-Ahead Mitigated RSG Production Cost Amount for a Generation Resource asset ($); the hourly Day-Ahead Mitigated RSG</u> Production Cost credit amount for a Generation Resource.

= IF {   IMM(DA)__RSG_MITIGATION = “Y” THEN  [  ( DA_RSG_MIT_PC ) * ( -1 ) ], ELSE   0   } DA_PC_AMT_TOTAL <u>Daily Day-Ahead RSG Production Cost Amount ($); the daily summation</u> of the Hourly Day-Ahead RSG Production Cost Amount. = Σ H ( DA_PC_AMT ) DA_PC_AMT_MIT_TOTAL <u>Daily Day-Ahead Mitigated RSG Production Cost Amount ($); the daily</u> summation of the Hourly Day-Ahead Mitigated RSG Production Cost Amount for a Generation Resource. = Σ H ( DA_PC_AMT_MIT ) DA_MWP_AMT <u>Daily Day-Ahead RSG MWP Amount ($); represents the daily amount of</u> Production Costs not covered by the Asset's energy value. = MIN [  0,  (  DA_PC_AMT_TOTAL  -  DA_RSG_EN_VAL_TOTAL  )  ] DA_MWP_MIT_AMT <u>Daily Day-Ahead RSG Mitigated MWP Amount ($); represents the daily</u> amount of the IMM calculated Production Costs not covered by the Generation Resource asset's energy value. = MIN [   0,   (   DA_PC_AMT_MIT_TOTAL   - DA_IMM_RSG_EN_VAL_TOTAL   )    ] DA_RSG_ELIG_HRS <u>Day-Ahead RSG Eligibility Hour Count by asset (Integer); this integer</u> represents the total number of hours during an Operating Day where the related asset is eligible to receive the Day-Ahead RSG MWP. = Σ Hr-Asset [ IF DA_RSG_ELIGIBILITY  =   "Y" ) , THEN   1 , ELSE   0   ] *^DA_ASOF_MWP <u>Hourly Day-Ahead As Offered MWP ($); the hourly credit the participant</u> will receive if they are not mitigated by the IMM. Note this credit amount is displayed as a positive amount and represents the amount in dollars per Hour MISO will pay the participant if not mitigated. Each Hour is rounded to the nearest cent with any rounding error being carried forward to the next hour of the day. Rounding error does not carry from one Operating Day to another. = IF [   DA_RSG_ELIGIBILITY   =   "Y" , THEN   (   DA_MWP_AMT   /   DA_RSG_ELIG_HRS   )   *   ( -1 ),

##### ELSE   0   ]

*^DA_IMM_MWP <u>Hourly Day-Ahead Mitigated MWP ($); the hourly credit the participant</u> will receive if they are mitigated by the IMM. Note this credit amount is displayed as a positive amount and represents the amount in dollars per Hour MISO will pay the participant if mitigated. Each Hour is rounded to the nearest cent with any rounding error being carried forward to the next hour of the day. Rounding error does not carry from one Operating Day to another. = IF [   DA_IMM_RSG_ELIGIBILITY = “Y” AND IMM(DA)_RSG_MITIGATION = “Y”, THEN  (  DA_MWP_MIT_AMT /  DA_RSG_ELIG_HRS ) * ( -1 ) , ELSE   0   ] DA_RSG_ASSET_CR_HR <u>Hourly Daily Day-Ahead RSG Credit Amount for a Generation Resource asset ($); the following equation determines whether the participant</u> receives their MWP based on their offered data or they receive the IMM’s MWP based on the IMM’s mitigated Offer data. The evaluation to determine if an asset is mitigated is performed by the Operating Day, but the hourly credits may differ based on when a unit is committed, how long it takes to start up, and the cleared LMP in the market. MWPs are only provided in hours where the asset has a Day-Ahead RSG Eligibility of yes (“Y”). = IF [  IMM(DA)__RSG_MITIGATION = ”N” ,   THEN DA_ASOF_MWP * (-1) , ELSE DA_IMM_MWP * (-1)  ]

### **B.12.3 Day-Ahead ELMP Make Whole Payments**

The Day-Ahead ELMP Make Whole Payment (DA_ELMP_MWP) is a make whole payment for Day-Ahead Must-Run Resources (MR_ELMP_MWP), Virtual Transactions (VIRT_ELMP_MWP), Price Sensitive Demand Bids (DA_DB_ELMP_MWP), Dispatchable Interchange Schedule (DISP_ELMP_MWP), and “UP-to-TUC” Interchange Schedules (TUC_ELMP_MWP) in the Day-Ahead Market.

The calculations of MR_ELMP_MWP, VIRT_ELMP_MWP, DA_DB_ELMP_MWP are described in the Post Operating Processor Calculation Guide (MS-OP-031), and the calculations of DISP_ELMP_MWP and TUC_ELMP_MWP are explained in this Section.

### **B.12.3.1 Day-Ahead Must-Run ELMP Make Whole Payment (MR_ELMP_MWP_HR)**

A Day-Ahead Must-Run Resource is eligible for ELMP MWP for a given Market Hour if its DA Schedule is above its achievable minimum MW level for Energy, or any of its DA Cleared Operating Reserves is above the corresponding DA Self-Schedule volume.

### **B.12.3.1.1 Calculation Inputs for MR_ELMP_MWP**

*DA_CONTROL_STATUS <u>Hourly Day-Ahead Unit Dispatch System Control Status for Must-Run Resources: “0” represents offline, “1” represents online following non-</u> Regulation, “2” represents online for Regulation; and, “3” represents online but off control.

*MR_MWP_ELIG_FL

<u>Hourly Day-Ahead Must-Run ELMP MWP Eligibility Flag; represents the</u> Day-Ahead ELMP MWP eligibility for a given Market Hour for a MustRun Resource. “Y” represents that the Resource is eligible for DA ELMP MWP; “N” represents that the Resource is ineligible for DA ELMP MWP.

* MR_ELMP_MWP

<u>Hourly Day-Ahead Must-Run Resource ELMP MWP Amount ($); for a</u> Commercial Pricing Node.

**B.12.3.2 Virtual Transaction ELMP Make Whole Payment (VIRT_ELMP_MWP)**

* VIRT_ELMP_MWP

<u>Hourly Virtual Transaction ELMP MWP Amount ($); for an AO at a</u> Commercial Pricing Node. The Day-Ahead Virtual Transaction ELMP MWP is the sum of Virtual Offer MWP and Virtual Bid MWP.

### **B.12.3.3 Price Sensitive Demand Bid ELMP Make Whole Payment (DA_DB_ELMP_MWP)**

*DA_DB_ELMP_MWP

<u>The Hourly Price Sensitive Demand Bid ELMP MWP Amount ($); for a</u> Commercial Pricing Node. The Day-Ahead Price Sensitive Demand Bid, including EAR Wheel-Out Interchange Schedule, ELMP MWP is credit to an AO for its Price Sensitive Demand Bid when the Day-Ahead Charge Amount is greater than its Willing-To-Pay Amount.

### **B.12.3.4 Day-Ahead Dispatchable Interchange Schedule Make Whole Payment (DISP_ELMP_MWP)**

Day-Ahead Dispatchable Interchange Schedule ELMP MWP is the Make-Whole Payment to an Asset Owner for its Day-Ahead Wheel-In and Wheel-Out Dispatchable Interchange Schedules.

### **B.12.3.4.1 Calculation Inputs for DISP_ELMP_MWP**

*DA_PHYSBuyer

<u>Hourly Day-Ahead Wheel-Out Dispatchable Interchange Schedule Volume where the AO is the Buyer (MWh); a Buyer is defined as an AO</u> that receives energy from MISO, at a MISO defined Sink Commercial Pricing Node. The transaction volume is presented as a positive value.

- *DA_PHYSSeller

<u>Hourly Day-Ahead Wheel-In Dispatchable Interchange Schedule Volume where the AO is the Seller (MWh); a Seller is defined as an AO that</u> supplies energy to MISO, at a MISO defined Source Commercial Pricing Node. The transaction volume is presented as a positive value.

DA_BID_PRICE

<u>Hourly Day-Ahead Wheel-Out Dispatchable Interchange Schedule Price</u> ($/MWh); represents Buyer bid price.

DA_OFFER_PRICE

<u>Hourly Day-Ahead Wheel-In Dispatchable Interchange Schedule Price</u> ($/MWh); represents Seller offer price.

- *DA_LMPSi

<u>Day-Ahead LMP ($/MWh); at a Sink Commercial Pricing Node for Wheel-</u> Out Dispatchable Interchange Schedule.

*DA_LMPSo

<u>Day-Ahead LMP ($/MWh); at a Source Commercial Pricing Node for</u> Wheel-in Dispatchable Interchange Schedule.

### **B.12.3.4.2 Intermediate Calculations for DISP_ELMP_MWP**

*DISP_WO_ELMP_MWP <u>Hourly Total Day-Ahead Wheel-Out Dispatchable Interchange Schedule MWP Amount ($); for a given Wheel-Out Dispatchable Interchange</u> Schedule at its Sink Interface Commercial Pricing Node. The Day-Ahead Dispatchable Interchange Schedule WO ELMP MWP is a credit to the Buyer AO when the Day-Ahead Bid Charge Amount is greater than the Day-Ahead Willingness-To-Pay Amount for Day-Ahead Wheel-Out Dispatchable Interchange Schedule.

= {MIN [0, (DA_BID_PRICE - DA_LMPSi )] × DA_PHYSBuyer}

*DISP_WI_ELMP_MWP

<u>Hourly Total Day-Ahead Wheel-In Dispatchable Interchange Schedule MWP Amount ($); for a given Wheel-In Dispatchable Interchange</u> Schedule at its Source Interface Commercial Pricing Node. The DayAhead Dispatchable Interchange Schedule WI_ELMP_MWP is a credit to the Seller AO when the Day-Ahead Production Cost Amount is greater

than the Day-Ahead LMP Revenue Amount for Day-Ahead Wheel-In Dispatchable Interchange Schedule. = {MIN [0, (DA_LMPSo - DA_OFFER_PRICE)] × DA_PHYSSeller}

DISP_ELMP_MWP <u>Hourly Total Dispatchable Interchange Schedule ELMP MWP ($);</u> represents the total hourly Dispatchable Interchange Schedule ELMP MWP for a given Asset Owner at a Commercial Pricing Node. = ΣTransactions (DISP_WO_ ELMP_MWP) + ΣTransactions (DISP_WI_ELMP_MWP)

### **B.12.3.5 Day-Ahead “UP-to-TUC” Interchange Schedule ELMP Make Whole Payment (TUC_ELMP_MWP)**

The Day-Ahead “UP-to-TUC” Interchange Schedule ELMP MWP is a credit to an Asset Owner when the transmission usage costs are greater than the Transmission Usage Charge Bid or Offer for Day-Ahead Wheel-In, Wheel-Out, and Wheel-Though Interchange Schedules.

### **B.12.3.5.1 Calculation Inputs for UTC_ELMP_MWP**

|*DA_PHYSBuyer|Hourly Day-Ahead Wheel-Out“UP-to-TUC”Interchange Schedule<br>Volume where the AO is the Buyer(MWh); at a single Sink Interface<br>Commercial Pricing Node where the AO is buying “UP-to-TUC”<br>Interchange Schedules from MISO. The Transaction volume is presented<br>as a positive value.|
|---|---|
|*DA_PHYSSeller|Hourly Day-Ahead Wheel-In“UP-to-TUC”Interchange Schedule Volume<br>where the AO is the Seller(MWh); at a MISO defined Source Interface<br>Commercial Pricing Node where AO is selling “UP-to-TUC” Interchange<br>Schedules to MISO. The Transaction volume is presented as a positive<br>value.|
|*DA_PHYSWT|Hourly Day-Ahead Wheel-Though“UP-to-TUC”Interchange Schedule<br>Volume where the AO is both the Seller and the Buyer(MWh); the<br>Transaction volume is presented as a positive value.|
|DA_BID_PRICE|Hourly Day-Ahead Wheel-Out“UP-to-TUC”Interchange Schedule Price<br>($/MWh).|
|DA_OFFER_PRICE|Hourly Day-Ahead Wheel-In“UP-to-TUC”Interchange Schedule Price<br>($/MWh).|
|DA_WT_PRICE|Hourly Day-Ahead Wheel-Though“UP-to-TUC”Interchange Schedule<br>Price($/MWh).|
|*DA_LMPsi|Day-Ahead LMP($/MWh) at a Sink Commercial Pricing Node.|
|*DA_LMPso|Day-Ahead LMP($/MWh) at a Source Commercial Pricing Node.|

### **B.12.3.5.2 Intermediate Calculations for TUC_ELMP_MWP**

*^TUC_WO_ELMP_MWP <u>Hourly Wheel-Out MWP Amount ($); for Day-Ahead Wheel-Out “UP-to-</u> TUC” Interchange Schedule between a Sink and Source Commercial Pricing Nodes.

= MIN {0, [DA_BID_PRICE – (DA_LMPsi – DA_LMPso)]} × DA_PHYSBuyer

*^TUC_WI_ELMP_MWP <u>Hourly Wheel-In MWP Amount ($); for Day-Ahead Wheel-In “UP-to-TUC”</u> Interchange Schedule between a Sink and Source Commercial Pricing Nodes.

= MIN {0, [DA_OFFER_PRICE – (DA_LMPsi – DA_LMPso)]} × DA_PHYSSeller

*^TUC_WT_ELMP_MWP <u>Hourly Wheel-Through MWP Amount ($); for Day-Ahead Wheel-Though</u> “UP-to-TUC” Interchange Schedule between a Sink and Source Commercial Pricing Nodes.

= MIN {0, [DA_WT_PRICE – (DA_LMPsi – DA_LMPso)]} × DA_PHYSWT

TUC_ELMP_MWP

<u>Hourly Total Day-Ahead “UP-to-TUC” Interchange Schedule ELMP MWP Amount ($); represents total hourly “UP-to-TUC” Interchange Schedule</u> ELMP MWP for a given Asset Owner at a Commercial Pricing Node. = ΣTransactions (TUC_WO_ELMP_MWP) +

ΣTransactions (TUC_WI_ELMP_MWP) + ΣTransactions (TUC_WT_ELMP_MWP)

### **B.12.3.6 Intermediate Calculation for DA_ELMP_MWP**

DA_ELMP_MWP_HR

<u>Hourly Total Day-Ahead ELMP MWPs Amount ($); for a given Asset</u> Owner at a Commercial Pricing Node. It is the sum of MR_ELMP_MWP, VIRT_ ELMP_ELMP, DB_ ELMP_MWP, DISP_ ELMP_MWP, and TUC_ELMP_MWP.

= (-1) * MR_ ELMP_MWP + (-1) * VIRT_ELMP_MWP +

(-1) * DA_DB_ ELMP_MWP + DISP_ ELMP_MWP + TUC_ ELMP_MWP

### **B.12.4 Charge Type Calculation for DA_RSG_MWP**

*DA_RSG_MWP_HR

<u>Hourly Day-Ahead RSG MWP Amount ($); is the hourly AO total credit</u> amount for all their assets. The formula result is per Hour. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

= Σ Assets ( DA_RSG_ASSET_CR_HR ) for Generation Resources + Σ Assets [ DA_ASOF_MWP   *   ( -1 ) ] for Demand Response Resources – Type I and Type II

- *AO_DA_ELMP_MWP_HR

<u>Hourly Total Day-Ahead ELMP MWP Amount ($); is the hourly AO total</u> ELMP MWP credit amount for all their assets.

   - = ΣAO (DA_ ELMP_MWP_HR)

- *DA_RSG_MWP

<u>Day-Ahead RSG MWP Amount ($); is the hourly asset credit amount</u> summed for all hours of the day for an AO.

= Σ H ( DA_RSG_MWP_HR )  + Σ H (AO_DA_ELMP_MWP_HR)

## **B.13 Day-Ahead Virtual Energy Amount (DA_VIRT_EN)**

The Day-Ahead Virtual Energy Amount represents an AO's total Day-Ahead net energy cost (or credit) associated with all its struck virtual Bids and Offers. The Day-Ahead Virtual Amount is calculated hourly for each AO by Commercial Pricing Node and is summed to determine a daily total. The hourly amount by Commercial Pricing Node is the net Day-Ahead Struck Virtual Bid and Offer volume multiplied by the associated LMP for the Commercial Pricing Node.

For each AO, the Settlement Statement shows the total net cleared Bid and Offer volume by Commercial Pricing Node by Hour.

The Day-Ahead Virtual Energy Amount, including determinants, is displayed on the Day-Ahead Energy and Operating Reserve Market Settlement Statement.

### **B.13.1 Calculation Inputs for DA_VIRT_EN**

*DA_LMP_EN

<u>Hourly Day-Ahead LMP ($/MWh); at a Commercial Pricing Node. The</u> Day-Ahead Energy and Operating Reserve Market clearing price for Energy at a given Commercial Pricing Node in the Transmission Provider Region, which is equivalent to the marginal cost of serving demand at the Commercial Pricing Node. The Day-Ahead Locational Margin Price includes the MCC and the MLC.

*DA_VSCHD

<u>Hourly Day-Ahead Net Virtual Schedule Volume at a Commercial Pricing Node (MWh); for an AO. The Day-Ahead Net Virtual Schedule Volume is</u> the net Day-Ahead Energy and Operating Reserve Market cleared Bid and Offered Virtual Schedule volume by AO by Commercial Pricing Node by Hour. A positive volume represents a net Load obligation and a negative volume represents a net supply obligation.

### **B.13.2 Intermediate Calculations for DA_VIRT_EN**

There are no intermediate calculations.

### **B.13.3 Charge Type Calculation for DA_VIRT_EN**

*^DA_VIRT_EN_HR

<u>Hourly Day-Ahead Virtual Energy Amount ($); for an AO. The result</u> represents the AO's total hourly charge or credit for all cleared Virtual Energy Bids and Offers for all Commercial Pricing Nodes in the Day-

Ahead Energy and Operating Reserve Market. The formula result is per Hour and rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement. = Σ Transactions   (   DA_VSCHD   *   DA_LMP_EN )

- *DA_VIRT_EN

<u>Day-Ahead Virtual Energy Amount ($); for an AO. This is a daily total</u> amount due MISO from an AO from all the AO's net Day-Ahead Virtual Schedules.

- = Σ H   ( DA_VIRT_EN_HR )

## **B.14 Day Ahead Regulation Amount (DA_ASM_REG)**

The Day-Ahead Regulation Amount represents an AO’s remuneration for the availability of its regulation-capable Assets to provide regulation and frequency response service in the Day-Ahead Energy and Operating Reserve Market when instructed by MISO.

The Day-Ahead Regulation Amount, including billing determinants, is displayed on the Day-Ahead Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Day-Ahead statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM _._

### **B.14.1 Calculation Inputs for DA_ASM_REG**

*DA_SET_REG_VOL

<u>Hourly Day-Ahead Regulation Operation Volume (MWh); the amount of</u> Regulating Reserve in the Day-Ahead Energy and Operating Reserve Market for a qualified Resource.

*DA_REG_MCP <u>Hourly Day-Ahead Regulation Market Clearing Price ($/MWh); the hourly</u> Regulating Reserve Market Clearing Price at a Commercial Pricing Node.

### **B.14.2 Intermediate Calculations for DA_ASM_REG**

No Intermediate calculations

### **B.14.3 Charge Type Calculation for DA_ASM_REG**

*^ DA_ASM_REG_HR

<u>Hourly Day-Ahead Regulation Amount ($); for an AO. Calculation is</u> performed for asset Commercial Pricing Nodes clearing megawatts in Day-Ahead Market. The hourly amount is the product of cleared Regulating Reserve megawatts and Day-Ahead Regulation Market Clearing Price. Amount is presented as hourly total for the AO. =∑CN   (   -1   *   DA_SET_REG_VOLCN   *   DA_REG_MCPCN   )

* DA_ASM_REG

<u>Day-Ahead Regulation Amount ($); the total daily amount due to the</u> Asset Owner that owns the qualified Resources with cleared Regulating Reserve.

= ∑H   (   DA_ASM_REG_HR   )

## **B.15 Day Ahead Spinning Reserve Amount (DA_ASM_SPIN)**

The Day-Ahead Spinning Reserve Amount represents an AO’s remuneration for the Day-Ahead total cleared Spinning Reserve from its qualified Resources including Regulating Reserve for Spinning Reserve substitution.

The Day-Ahead Spinning Reserve Amount, including billing determinants, is displayed on the Day-Ahead Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Day-Ahead statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM.

### **B.15.1 Calculation Inputs for DA_ASM_SPIN**

*DA_SET_SPIN_VOL

<u>Hourly Day-Ahead Spinning Reserve Operation Volume (MWh); the</u> amount of Spinning Reserve after product substitution in the Day-Ahead Energy and Operating Reserve Market for a qualified Resource.

*DA_SPIN_MCP <u>Hourly Day-Ahead Spinning Reserve Market Clearing Price ($/MWh); the</u> hourly Spinning Reserve Market Clearing Price at a Commercial Pricing Node.

### **B.15.2 Intermediate Calculations for DA_ASM_SPIN**

There are no intermediate calculations.

### **B.15.3 Charge Type Calculation for DA_ASM_SPIN**

- *^ DA_ASM_SPIN_HR

<u>Hourly Day-Ahead Spinning reserve Amount ($); for an AO. Calculation</u> is performed for asset Commercial Pricing Nodes clearing megawatts in Day-Ahead Market. The hourly amount is the product of cleared DayAhead Spinning Reserve megawatts and Day-Ahead Spinning Reserve Market Clearing Price. Amount is presented as hourly total for the AO. = ∑CN  ( -1 * DA_SET_SPIN_VOL * DA_SPIN_MCP )

- DA_ASM_SPIN

<u>Day-Ahead Spinning Reserve Amount ($); the total daily amount due to</u> the Asset Owner that owns the qualified Resources with cleared Spinning Reserve.

- = ∑H  ( DA_ASM_SPIN_HR )

## **B.16 Day Ahead Supplemental Reserve Amount (DA_ASM_SUPP)**

The Day-Ahead Supplemental Reserve Amount represents an AO’s remuneration for the DA total cleared Supplemental Reserve from its qualified Resources.

The Day-Ahead Supplemental Reserve Amount, including billing determinants, is displayed on the Day-Ahead Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Day-Ahead statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM.

### **B.16.1 Calculation Inputs for DA_ASM_SUPP**

*DA_SET_SUPP_VOL <u>Hourly Day-Ahead Supplemental Reserve Operation Volume (MWh); the</u> amount of Supplemental Reserve after product substitution in the DayAhead Energy and Operating Reserve Market by a Supplemental Reserve Qualified Resource.

*DA_SUPP_MCP <u>Hourly Day-Ahead Supplemental Reserve Market Clearing Price</u> ($/MWh); the hourly Supplemental Reserve Market Clearing Price at a Commercial Pricing Node.

### **B.16.2 Intermediate Calculations for DA_ASM_SUPP**

There are no intermediate calculations.

### **B.16.3 Charge Type Calculation for DA_ASM_SUPP**

*^ DA_ASM_SUPP_HR <u>Hourly Day-Ahead Supplemental reserve Amount ($); for an AO.</u> Calculation is performed for asset Commercial Pricing Nodes clearing megawatts in Day-Ahead Market. The hourly amount is the product of cleared Supplemental Reserve megawatts and Day-Ahead Supplemental Reserve Market Clearing Price. Amount is presented as hourly total for the AO.

= ∑CN  ( -1 * DA_SET_SUPP_VOL * DA_SUPP_MCP )

* DA_ASM_SUPP <u>Day-Ahead Supplemental Reserve Amount ($); the total daily amount</u> due to the Asset Owner that owns the qualified Resources with cleared Supplemental Reserve.

- = ∑H  ( DA_ASM_SUPP_HR )

## **B.17 Day Ahead Ramp Capability Amount (DA_RC_AMT)**

The Day-Ahead Ramp Capability Amount represents an AO’s compensation for Up Ramp Capability and/or Down Ramp Capability in the Day-Ahead Energy and Operating Reserve Market.

The Day-Ahead Ramp Capability Amount, including billing determinants, is displayed on the Day-Ahead Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Day-Ahead statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM.

### **B.17.1 Calculation Inputs for DA_RC_AMT**

*DA_URC_VOL <u>Hourly Day-Ahead Cleared Up Ramp Capability Volume (MWh); the</u> amount of Up Ramp Capability cleared in the Day-Ahead Energy and Operating Reserve Market by a participating Resource.

*DA_URC_MCP <u>Hourly Day-Ahead Up Ramp Capability Market Clearing Price ($/MWh);</u> the hourly Up Ramp Capability Market Clearing Price at a Commercial Pricing Node.

*DA_DRC_VOL <u>Hourly Day-Ahead Cleared Down Ramp Capability Volume (MWh); the</u> amount of Down Ramp Capability cleared in the Day-Ahead Energy and Operating Reserve Market by a participating Resource.

*DA_DRC_MCP <u>Hourly Day-Ahead Down Ramp Capability Market Clearing Price</u> ($/MWh); the hourly Down Ramp Capability Market Clearing Price at a Commercial Pricing Node.

### **B.17.2 Intermediate Calculations for DA_RC_AMT**

DA_URC

<u>Hourly Day-Ahead Up Ramp Capability Amount ($); This amount</u> represents the Hourly Day-Ahead Up Ramp Capability Volume multiplied by the Day-Ahead Up Ramp Capability Market Clearing Price. = ( DA_URC_VOL * DA_URC_MCP )

DA_DRC

<u>Hourly Day-Ahead D Ramp Capability Amount ($); This amount</u> represents the Hourly Day-Ahead Down Ramp Capability Volume multiplied by the Day-Ahead Down Ramp Capability Market Clearing Price.

= ( DA_DRC_VOL * DA_DRC_MCP )

### **B.17.3 Charge Type Calculations for DA_RC_AMT**

^ DA_RC_AMT_HR

<u>Hourly Day-Ahead Ramp Capability Amount ($); at a Commercial Pricing</u> Node. Calculation is performed for Commercial Pricing Nodes clearing Ramp Capability volumes in the Day-Ahead Energy and Operating Reserves Market. The hourly amount is the sum of the Day-Ahead Up Ramp Capability and Day-Ahead Down Ramp Capability Amounts. Amount is presented as hourly total for the AO.

= ∑CN  ((  DA_URC   +   DA_DRC ) * -1  )

* DA_RC_AMT

<u>Day-Ahead Ramp Capability Amount ($); the total daily amount due to</u> the Asset Owner that owns the participating Resource(s) clearing Ramp Capability.

= ∑H  (   DA_RC_AMT_HR   )

## **B.18 Day Ahead Short-Term Reserve Amount (DA_ASM_STR)**

The Day-Ahead Short-Term Reserve Amount represents an AO’s compensation for the Day-Ahead total cleared Short-Term Reserve from its qualified Resources.

The Day-Ahead Short-Term Reserve Amount, including billing determinants, is displayed on the Day-Ahead Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Day-Ahead statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM.

### **B.18.1 Calculation Inputs for DA_ASM_STR**

*DA_STR_VOL

<u>Hourly Day-Ahead Short-Term Reserve Volume (MWh); the amount of</u> Short-Term Reserve cleared in the Day-Ahead Energy and Operating Reserve Market for a qualified Resource.

*DA_STR_MCP

<u>Hourly Day-Ahead Short-Term Reserve Market Clearing Price ($/MWh);</u> the hourly Short-Term Reserve Market Clearing Price at a Commercial Pricing Node.

### **B.18.2 Intermediate Calculations for DA_ASM_STR**

There are no intermediate calculations.

### **B.18.3 Charge Type Calculation for DA_ASM_STR**

- *^ DA_ASM_STR_HR

<u>Hourly Day-Ahead Short-Term Reserve Amount ($); for an AO.</u> Calculation is performed for asset Commercial Pricing Nodes clearing megawatts in Day-Ahead Market. The hourly amount is the product of cleared Day-Ahead Short_Term Reserve megawatts and Day-Ahead Short-Term Reserve Market Clearing Price. Amount is presented as hourly total for the AO.

= ∑CN  ( -1 * DA_ STR_VOL * DA_STR_MCP )

* DA_ASM_STR

<u>Day-Ahead Short-Term Reserve Amount ($); the total daily amount due</u> to the Asset Owner that owns the qualified Resources with cleared Short-Term Reserve.

= ∑H  ( DA_ASM_STR_HR )

## **C. Financial Transmission Rights Charge Types**

## **C.1 Financial Transmission Rights Hourly Allocation Amount (FTR_HR_ALC)**

Market Settlement of FTR Hourly Allocation Amount is calculated for each FTR and summed into a daily total per AO. The FTR is a financial instrument that entitles the holder to receive compensation, or possible pay charges depending on the type of FTR, for congestion along an energy flow path. This instrument can be used to help hedge Day-Ahead congestion costs.

FTRs can be owned by entities at the AO level and are categorized as:

- An obligation or option

- Point-to-Point (PTP) or Flowgate Right (FGR)

- On-Peak or Off-Peak type

- AO held or MISO held

An obligation type of FTR pays AOs when the energy flow path is from a lower cost congestion area to a higher cost congestion area, but it also requires AOs to pay congestion charges when the flow path is from a higher cost congestion area to a lower cost congestion area. An option type of FTR pays AOs when the energy flow path is from a lower cost congestion area to a higher cost congestion area, but never charges the AOs when congestion occurs in the opposite direction. Only obligation type FTRs are currently available for Market Participants in MISO.

A PTP FTR determines congestion based on two Commercial Pricing Nodes. A FGR FTR determines congestion based on a pre-determined flow path constrained point on the system. FGRs can only be the option type.

An On-Peak type FTR only applies during the hours ending from 0700 hours through 2200 Eastern Standard Time (no regard for Daylight Savings) Monday through Friday. During Off-Peak times on Saturday, Sunday, New Year's, Memorial Day, Fourth of July, Labor Day, Thanksgiving Day, Christmas Day or if the holiday occurs on a Sunday, the Monday immediately following the holiday, On-Peak FTRs are set to zero.

The special provision that excluded Counterflow FTRs from financial settlement during a forced or scheduled outage of the FTR source (Section 43.2.5.b), as well as the concept of Counterflow FTRs, were removed from the Tariff effective on 6/1/2008 with the implementation of the new ARR/FTR methodology. However, the special provision was inadvertently left in place post 6/1/2008. For the period from 6/1/2008 to 1/31/2009, FTRs which were identified as Counterflow FTRs will remain as such. From 2/1/2009 forward, all FTRs will be settled as standard FTRs.

An AO held FTR is eligible for funding through the hourly, monthly, and yearly revenue allocation process. MISO will hold FTRs for Option B (GFA or ECCH) FBTs and for Carved-Out GFAs. MISO held FTRs are only funded with the hourly revenue allocation process with shortfalls never being eligible for funding through the monthly and yearly revenue allocation processes. MISO held FTRs can only be of the option type and are used as the primary instrument to fund the Day-Ahead Rebate of Congestion on GFAs Amount for Day-Ahead GFA FBTs. All MISO held FTRs are used to collectively fund all the Day-Ahead Rebate of Congestion on GFAs Amounts paid to AOs. Any funding shortfall is collected through the Real-Time GFA Congestion Rebate Distribution Amount.

The FTR settlement dollar revenue allocation process (i.e., payments to FTR holders from MISO) occurs for an FTR in three processes:

- **Hourly revenue allocation process (FTR_HR_ALC)** – The hourly revenue allocation process determines the amount of congestion dollars available in a single Hour and then allocates those dollars to holders of FTRs for the same Hour. For each AO and MISO held FTR, Market Settlements calculates the hourly target revenue allocation value based on the Day-Ahead Energy and Operating Reserve Market. The hourly revenue allocation target is the amount of credit that an FTR is paid if there are sufficient congestion dollars available. When there are sufficient congestion dollars available to pay an FTR with its full credit, it is referred to as being a fully funded FTR. If less congestion dollars are collected in an Hour than is needed to pay all FTR holders their target value, then all FTR holders are paid on a prorated basis for that Hour. The difference between an AO's target revenue allocation and

the actual credit paid is referred to as shortfall. When AOs are not fully funded by the hourly available congestion dollars, AOs are eligible to receive additional revenue allocations to cover their shortfall in the monthly and/or the yearly revenue allocations. For example, if $10,000 is collected in congestion for an Hour, but total FTRs are owed $20,000, then each FTR holder is only credited 50% of what they are owed during that Hour. The hourly FTR revenue allocation process is performed each time an Operating Day is settled whether it is a normally scheduled settlement or an additional nonstandard settlement. A non-standard settlement is defined as a settlement that is not 7, 14, 55, or 105 days after the Operating Day.

The Day-Ahead hourly FTR revenue allocation process is funded from:

- The hourly positive sum of (grouping A):

   - Total Hourly Congestion Collections from the Day-Ahead FBT Congestion Amount, plus

   - Total Hourly Congestion Collections from all Day-Ahead energy schedules, plus

   - Total Hourly Congestion Collections from all Obligation FTRs.

- Plus the following (grouping B):

   - Hourly Day-Ahead Joint Operating Agreement (JOA) Excess Funds

- Less the following (grouping C):

   - Hourly Day-Ahead JOA Shortfall

Whenever the sum of grouping A is negative, this shortfall rolls over to the Day-Ahead Congestion Fund to be netted out during the monthly FTR revenue allocation process. The FTR hourly allocation process only occurs when there are positive funds available for an Hour; this occurs after grouping C is subtracted from groups A and B. Hourly FTR funding can still occur if the sum of grouping A is negative provided the net of grouping C from grouping B is positive. At the conclusion of the hourly FTR funding, all unallocated DayAhead congestion funds roll into the Monthly FTR revenue allocation process.

The hourly FTR revenue allocation fund cannot be reduced below zero by either Day-Ahead JOA Shortfall or by Day-Ahead Revenue Inadequacy Shortfall.

▪ **Monthly revenue allocation process (FTR_MN_ALC)** – The monthly revenue allocation determines the amount of excess congestion dollars available in the calendar month and allocates those dollars on a pro rata basis to all AO FTR holders who did not receive their full FTR target revenue allocation during the hourly process for the same calendar month. Excess congestion dollars occur when the total congestion for an Hour exceed the 100% FTR revenue allocation for that Hour. The FTR Monthly Revenue allocation Amount only calculates when the last Operating Day of the month is settled for S7, S14, S55, and S105. The Monthly FTR revenue allocation process is never performed on a non-standard settlement, which does not cause the monthly revenue allocation process to occur.

- **Yearly revenue allocation process (FTR_YR_ALC)** – After the last FTR Monthly Revenue allocation is completed for a calendar month (day 105 settlement for the last calendar day of the month), any unallocated excess congestion dollars go into the FTR Yearly Revenue allocation process. Whenever a settlement is performed after the S105 for the last calendar day of the month has been completed, any congestion and FTR revenue allocation changes that occur impact the FTR Yearly Excess Congestion fund (whether positive or negative). The yearly revenue allocation determines the amount of excess congestion dollars available as of December 31<sup>st</sup> , after the hourly and monthly revenue allocations have completed for that day. Those dollars are then allocated on a pro rata basis to all AO FTR holders who did not receive their full FTR target revenue allocation during the same calendar year. The yearly revenue allocation process is performed on the S7, S14, S55 and S105 of December 31<sup>st</sup> . When a non-standard settlement has been performed for an Operating Day prior to the calendar year, any congestion charge changes and hourly FTR revenue allocation changes impact the next yearly FTR revenue allocation process.

The FTR Hourly Revenue allocation Charge, including billing determinants, is displayed on the FTR Market Settlement Statement.

**C.1.1 Calculation Inputs for FTR_HR_ALC** *DA_LMP_CG <u>Hourly Day-Ahead Congestion Component of LMP ($/MWh)</u> *DA_LMP_CGSI <u>Hourly Day-Ahead Congestion Component of LMP at Sink Commercial Pricing Node ($/MWh)</u> *DA_LMP_CGSO <u>Hourly Day-Ahead Congestion Component of LMP at Source Commercial Pricing Node ($/MWh)</u> *DA_LMP_ENFG <u>Hourly Day-Ahead LMP ($/MWh); at Flowgate. The Day-Ahead Energy</u> and Operating Reserve Market clearing price for a Flowgate is equivalent to the cost of congestion across the defined flowgate. DA_VSCHD <u>Hourly Day-Ahead Net Virtual Schedule Volume for a Commercial Pricing Node for an AO (MWh); the Day-Ahead Net Virtual Schedule</u> Volume is the net Day-Ahead Energy and Operating Reserve Market cleared Bid and Offered Virtual Schedule volume by AO by Commercial Pricing Node by Hour. A positive volume represents a net Load obligation and a negative volume represents a net supply obligation. *AO_FTR_PRF <u>Hourly AO FTR Profile Volume (MWh); these include all flowgate and</u> PTP FTRs. MISO_OB_FTR_PRF <u>Hourly MISO Held FTR Profile Volume for an Option B (GFA or ECCH) Transactions (MWh); a PTP, option type FTR held by MISO as a primary</u> funding mechanism for GFAOB (FBTs) Congestion Rebate. MISO_CO_FTR_PRF <u>Hourly MISO Held FTR Profile Volume for a Carved-Out GFA (MWh); a</u> PTP, option type FTR held by MISO as a primary funding mechanism for Carved-Out GFA Congestion Rebate.

### **C.1.2 Intermediate Calculations for FTR_HR_ALC**

### **C.1.2.1 Intermediate Calculations for FTR Hourly Congestion Fund Portion of FTR_HR_ALC**

^DA_FIN_CG_HR

<u>Hourly Day-Ahead FBT Congestion Hourly Amount ($); the result</u> represents the AO's total hourly congestion charge or credit for all their Day-Ahead FBTs and is rounded to the nearest cent. Please refer to the previously defined calculation definition of this component.

DA_ASSET_VOL

<u>Hourly Day-Ahead Asset Volume (MWh); for an AO for a Commercial</u> Pricing Node. This calculation is only performed for Commercial Pricing Nodes where the AO has a generation, Load Zone, or DRR asset. The result represents the AO's total hourly net energy volume at each of its assets. Please refer to the previously defined calculation definition of this component.

DA_NASSET_VOL

<u>Hourly Day-Ahead Non-Asset Energy Amount (MWh); for an AO for a</u> Commercial Pricing Node. This calculation is only performed for Commercial Pricing Nodes where the AO does not have one or more assets. The result represents the AO's total hourly net non-asset market energy activity other than Virtual Schedules at each Commercial Pricing Node. Please refer to the previously defined calculation definition of this component.

AO_FTR_ADJ_PRF <u>Hourly AO FTR Adjusted Profile Volume (MWh); this is the hourly AO</u> FTR Profile volume. This calculation is performed for each FTR for every Hour. = AO_FTR_PRF

FTR_PTP_OBL_CHARGE <u>Total Hourly PTP Obligation FTR Charge for an AO ($)</u> =  Σ AO {   MAX [   (   DA_LMP_CGSO   –   DA_LMP_CGSI   )   * AO_FTR_ADJ_PRF ,   0   ]   }

MISO_DA_HR_CG <u>Total MISO Day-Ahead Hourly Congestion Amount ($); the amount of</u> congestion dollars available from the Day-Ahead Energy and Operating Reserve Market for hourly FTR revenue allocation. A positive value represents congestion funds available for distribution. = Σ MISO (  DA_ASSET_VOL   *   DA_LMP_CG   )   + Σ MISO ( DA_FIN_CG_HR )   + Σ MISO (   DA_NASSET_VOL   *   DA_LMP_CG   )   + Σ MISO (   DA_VSCHD   *   DA_LMP_CG   )   + Σ MISO ( FTR_PTP_OBL_CHARGE )  MISO_DA_POS_CG <u>Total MISO Day-Ahead Hourly Positive Congestion Amount ($); the</u> amount of positive congestion dollars available for the hourly revenue allocation. Negative hourly Day-Ahead congestion fund dollars are transferred to the Day-Ahead Excess Congestion Fund in order to be offset by other positive hours. = MAX (   0 ,   MISO_DA_HR_CG   ) MISO_DA_JOA <u>Total MISO Day-Ahead Hourly JOA Charges ($); the total hourly net</u> dollars collected by MISO for JOA seams coordinated dispatching. In the Day-Ahead Market, ISOs may request that MISO redispatch generation to relieve a constrained path. Likewise MISO can request other ISOs to redispatch to relieve a constrained path. Please refer to the previously defined calculation definition of this component. MISO_DA_JOA_AR <u>Net MISO Day-Ahead Hourly JOA Account Receivable ($); the total</u> hourly net dollars collected by MISO for JOA seams coordinated dispatching. =MIN (   0 ,   MISO_DA_JOA   )   *   (-1) MISO_DA_JOA_AP <u>Net MISO Day-Ahead Hourly JOA Account Payable ($); the total hourly</u> net dollars paid by MISO for JOA seams coordinated dispatching. = MAX (   0 ,   MISO_DA_JOA   )

MISO_DA_HR_CG_FOR_JOA <u>Total MISO Day-Ahead Hourly Congestion Fund Available to Fund DayAhead JOA Account Payable ($); represents the total available dollars</u> for funding JOA shortfalls. In the event this fund is not sufficient to fully fund the Day-Ahead JOA Accounts Payable, any additional funds are collected through the Day-Ahead Revenue Neutrality Uplift Charge Type. = MISO_DA_POS_CG   +   MISO_DA_JOA_AR

MISO_DA_HR_CG_FOR_FTR <u>Total MISO Day-Ahead Hourly Congestion Fund Available to Fund Hourly FTR Revenue Allocation ($); In the event this fund is not sufficient</u> to fully fund the hourly FTRs, the FTRs may still be funded through the Monthly and Yearly FTR Charge Types.

= MAX [  0 ,  (  MISO_DA_HR_CG_FOR_JOA  -  MISO_DA_JOA_AP  ) ]

### **C.1.2.2 Intermediate Calculations for FTR Hourly Funding Factor Portion of FTR_HR_ALC**

AO_FTR_TARG_CR

<u>Total Hourly FTR and FGR Target Credit Revenue Allocation Amount for an AO ($); this value represents the total hour FTR and FGR credits</u> payable to an AO provided there are sufficient congestion dollars available.

- = Σ AO-FTR {   MIN [   (   DA_LMP_CGSO   –   DA_LMP_CGSI   )   * AO_FTR_ADJ_PRF ,   0    ]   }   + Σ AO-FG [   ( -1 )   *   MAX (   DA_LMP_ENFG   * AO_FTR_ADJ_PRF , 0   )   ]

MISO_OB_FTR_TARG_CR

<u>Total Hourly Option B FTR Target Credit Revenue Allocation Amount for MISO Held FTRs ($); this value represents the total target hourly FTR</u> credits for MISO held Option B related FTRs provided there are sufficient congestion dollars available.

- = Σ MISO_OB-FTR (  MIN {   [  (   DA_LMP_CGSO  –  DA_LMP_CGSI   )   * MISO_OB_FTR_PRF   ] ,   0    }   )

MISO_CO_FTR_TARG_CR <u>Total Hourly Carved-Out FTR Target Credit Revenue Allocation Amount for MISO Held FTRs ($); this value represents the total target hourly FTR</u> credits for MISO held FTRs provided there are sufficient congestion dollars available.

- = Σ MISO_CO-FTR (  MIN {   [  (   DA_LMP_CGSO  –  DA_LMP_CGSI   )   * MISO_CO_FTR_PRF   ] ,   0    }   )

*FTR_HR_ALC_FCT <u>Hourly MISO FTR Allocation Factor (factor); this factor determines on an</u> hourly basis the pro rata payout of collected congestion dollars divided by the total target FTR credits for the same hour. = MIN [   1 , (   MISO_DA_HR_CG_FOR_FTR   / {   ( -1 )   *   [   Σ MISO ( AO_FTR_TARG_CR )   + MISO_OB_FTR_TARG_CR   + MISO_CO_FTR_TARG_CR ]   }   )   ]

### **C.1.2.3 Intermediate Calculations for FTR Hourly Funding Allocation Portion of FTR_HR_ALC**

FGR_OPT_CR <u>Hourly FGR (Option) Credit for an AO ($); adjusted based on the Hourly</u> MISO FTRs Allocation Factor.

= Σ AO-FG [ FTR_HR_ALC_FCT   *   ( -1 )   *   MAX (   DA_LMP_ENFG   * AO_FTR_ADJ_PRF ,   0   )   ]

FTR_PTP_OBL_CR

<u>Hourly PTP Obligation FTR Credit for an AO ($); adjusted based on the</u> Hourly MISO FTRs Allocation Factor.

= Σ AO-FTR {   FTR_HR_ALC_FCT   *

MIN [   (   DA_LMP_CGSO   –   DA_LMP_CGSI   )   * AO_FTR_ADJ_PRF ,   0   ]   }

FTR_PTP_OPT_CR <u>Hourly PTP Option FTR Credit for an AO($)</u> = Σ AO-FTR {   FTR_HR_ALC_FCT   *

MIN [   (   DA_LMP_CGSO   –   DA_LMP_CGSI   )   * AO_FTR_ADJ_PRF ,   0   ]   }

### **C.1.3 Charge Type Calculation for FTR_HR_ALC**

*^FTR_HR_ALC_HR

<u>Hourly FTR Hourly Allocation Amount for an AO ($); represents the</u> hourly total credit or charge for an AO for all its FTRs (inclusive of flowgates). The formula result is per Hour and rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

= FTR_PTP_OBL_CHARGE   +   FTR_PTP_OBL_CR   + FGR_OPT_CR   +   FTR_PTP_OPT_CR

*FTR_HR_ALC

<u>FTR Hourly Allocation Amount for an AO ($); the result is an AO's daily</u> total credit or charge for an AO for all its FTRs (inclusive of flowgates). = Σ H    (FTR_HR_ALC_HR )

## **C.2 Financial Transmission Rights Market Administration Amount (FTR_ADMIN)**

The FTR Market Administration Amount, referred to as Tariff Schedule 16, recovers from AOs the cost of operating the FTR Markets. A flat rate administration charge is assessed per megawatt of FTR Profile Volume and per megawatt of scheduled, validated Option B (GFA or ECCH) FBT volume. The charge is summed by AO for the Operating Day. The administration charge rate is subject to change based on costs incurred by MISO.

The Option B FBT buyer is considered to be the GFA Responsible Entity for the collection of the administration amount for Schedule 16 when the transaction Delivery Point is defined as the transaction source Commercial Pricing Node. The GFAOB FBT seller is considered to be the GFA Responsible Entity for the collection of the administration amount for Schedule 16 when the transaction Delivery Point is defined as the transaction sink Commercial Pricing Node.

As with any market determinant, Market Settlements uses the FTR Market Administration Rate in effect at the time of the Operating Day to calculate the FTR Market Administration Amount.

The FTR Market Administration Amount, including determinants, is displayed on the FTR Market Settlement Statement.

### **Settlement of GFA Related Day-Ahead FBTs**

GFAOB FBTs are used specifically for MPs with a MISO recognized GFA (Option B) of the Tariff. Option B ECCH FBTs are used specifically for MPs for ECCH. MISO defines the transaction buying and selling AO, the source, sink and delivery Commercial Pricing Nodes, and the transaction (contract) date range per a participant's GFA. Grandfathered FBTs can only occur in the Day-Ahead Energy and Operating Reserve Market between the following Commercial Pricing Nodes:

- A generation source and a Load Zone,

- A generation source and an Interface Commercial Pricing Node, or

▪ An Interface Commercial Pricing Node and a Load Zone.

All Option B FBT hourly volumes are validated prior to settlement. Transactions that are invalidated are not subject to MISO administration charges. Validations are performed only once and one transaction invalidation cannot then make another transaction valid.

- Option B FBT sellers must provide sufficient supply volume for all their transactions with a generation asset or through PBTs.

- Option B FBT buyers must fully consume all transaction volume with a Load Zone asset or through PBTs.

### **C.2.1 Calculation Inputs for FTR_ADMIN**

- *FTR_ADMIN_RATE <u>Hourly FTR Market Administration Rate ($/MWh).</u>

### **C.2.2 Intermediate Calculations for FTR_ADMIN**

*AO_FTR_PRF <u>Hourly AO FTR Profile Volume (MWh); these include all flowgate and</u> PTP FTRs.

*DA_GFAOBBuyer

<u>Hourly Day-Ahead Validated Option B (GFA or ECCH) FBT Volume</u> (MWh); at a Commercial Pricing Node where the AO is the Transaction Buyer. The equation represents a single validated transaction at a single Commercial Pricing Node. The Option B FBT Volume is validated to ensure there is sufficient supplied energy volume at the source and sufficient energy consumption at the sink Commercial Pricing Nodes. In absence of sufficient volume at both ends of the transaction, then the transaction volume is reduced to zero. This equation is performed for each AO Option B FBT where the AO is the transaction buyer. Please refer to the previously defined calculation definition of this component.

FTR_DA_GFAOBBuyer

<u>FTR Admin Hourly Day-Ahead Valid Option B (GFA or ECCH) FBT Buying Volume (MWh); for all buying Option B transactions for an AO.</u> The buyer is only responsible for paying administrative charges on the transaction volume when the transaction Delivery Point is defined as the source Commercial Pricing Node. This equation sums all the Day-Ahead Option B FBTs where the AO is the buyer and is responsible for paying FTR Administrative charges.

- = Σ Transactions(   IF (   Option B Transaction Buyer = True,   THEN IF ( Option B Transaction Delivery Commercial Pricing Node  = Option

- B Transaction Source Commercial Pricing Node, THEN   DA_GFAOBBuyer  , ELSE   0   )

*DA_GFAOBSeller

FTR_DA_GFAOBSeller

<u>Hourly Day-Ahead Validated Option B (GFA or ECCH) FBT Volume</u> (MWh); at a Commercial Pricing Node where the AO is the Transaction Seller. The equation represents a single intermediate validated transaction at a single Commercial Pricing Node. The Option B FBT Volume is validated to ensure there is sufficient supplied energy volume at the source and sufficient energy consumption at the sink Commercial Pricing Nodes. In absence of sufficient volume at both ends of the transaction, then the transaction volume is reduced to zero. This equation is performed for each AO Option B FBT where the AO is the transaction seller. Please refer to the previously defined calculation definition of this component.

<u>FTR Admin Hourly Day-Ahead Valid Option B (GFA or ECCH) FBT Seller Volume (MWh); for all selling Option B transactions for an AO. The</u> seller is only responsible for paying administrative charges on the transaction volume when the transaction Delivery Point is defined as the sink Commercial Pricing Node. This equation sums all the Day-Ahead Option B FBTs where the AO is the seller and is responsible for paying FTR Administrative charges.

- = Σ Transactions (   IF (   Option B Transaction Buyer = True,   THEN IF ( Option B Transaction Delivery Commercial Pricing Node  = Option

- B Transaction Source Commercial Pricing Node, THEN   DA_GFAOBSeller  , ELSE   0   )

*FTR_ADMIN_VOL

<u>Hourly FTR Market Administration Volume (MWh); for an AO. This value</u> is the hourly volume from PTP and flowgate FTRs along with the hourly volume from all validated GFAOB FBTs for an AO. = Σ ( AO_FTR_PRF )   +   FTR_DA_GFAOBBuyer   + FTR_DA_GFAOBSeller

### **C.2.3 Charge Type Calculation for FTR_ADMIN**

- *^FTR_ADMIN_HR

<u>Hourly FTR Market Administration Amount per AO ($); the formula result</u> is per Hour and is rounded to the nearest cent.

   - = FTR_ADMIN_RATE   *   FTR_ADMIN_VOL

- *FTR_ADMIN

<u>FTR Market Administration Fee Amount per AO; the formula result is</u> displayed in dollars ($).

- = Σ H ( FTR_ADMIN_HR )

## **C.3 Financial Transmission Rights Monthly Allocation Amount (FTR_MN_ALC)**

The FTR Monthly Allocation Amount is the distribution of excess congestion dollars collected during a calendar month, but not allocated in the FTR Hourly Revenue allocation process, to FTR holders that did not receive their full hourly credit revenue allocation. The excess congestion funds are distributed to all AOs based on the amount of FTR credits not yet received for the calendar month. Residual dollars from the FTR monthly auction are added to the funds distributed in this charge type. MISO held FTRs for Option B and Carved-Out GFAs are exempt from the monthly revenue allocation process.

The FTR settlement dollar revenue allocation process (i.e., payments to FTR holders from MISO) occurs for an FTR in three processes:

- **Hourly revenue allocation process (FTR_HR_ALC)** – The hourly revenue allocation process determines the amount of congestion dollars available in a single Hour and then allocates those dollars to holders of FTRs for the same Hour. For each AO and MISO held FTR, Market Settlements calculates the hourly target revenue allocation value based on the Day-Ahead Energy and Operating Reserve Market. The hourly revenue allocation target is the amount of credit that an FTR is paid if there are sufficient congestion dollars available. When there are sufficient congestion dollars available to pay an FTR with its full credit, it is referred to as being a fully funded FTR. If less congestion dollars are collected in an Hour than are needed to pay all FTR holders their target value, then all FTR holders are paid on a prorated basis for that Hour. The difference between an AO's target revenue allocation and the actual credit paid is referred to as shortfall. When AOs are not fully funded by the hourly available congestion dollars, AOs are eligible to receive additional revenue allocations to cover their shortfall in the monthly and/or the yearly revenue allocations. For example, if $10,000 is collected in congestion for an Hour, but total FTRs are owed $20,000, then each FTR holder is only credited 50% of what they are owed during that Hour. The hourly FTR revenue allocation process is performed each time an Operating Day is settled, whether it is a normally scheduled settlement or an additional non-

   - standard settlement. A non-standard settlement is defined as a settlement that is not 7, 14, 55, or 105 days after the Operating Day.

- **Monthly revenue allocation process (FTR_MN_ALC)** – The monthly revenue allocation determines the amount of excess congestion dollars available in the calendar month and allocates those dollars on a pro rata basis to all AO FTR holders who did not receive their full FTR target revenue allocation during the hourly process for the same calendar month. Excess congestion dollars occur when the total congestion for an hour exceed the 100% FTR revenue allocation for that Hour. The FTR Monthly Revenue Allocation Amount only calculates when the last Operating Day of the month is settled for S7, S14, S55, and S105. The Monthly FTR revenue allocation process is never performed on a non-standard settlement, which does not cause the monthly revenue allocation process to occur. The monthly FTR revenue allocation process is funded from the Day-Ahead hourly unallocated and shortfall congestion dollars for the calendar month. The FTR monthly allocation process only occurs when there are positive (surplus) funds available for the month. At the conclusion of the monthly FTR funding, all unallocated funds roll over to the Yearly FTR revenue allocation process.

- **Yearly revenue allocation process (FTR_YR_ALC)** – After the last FTR Monthly Revenue allocation is completed for a calendar month (day 105 settlement for the last calendar day of the month), any unallocated excess congestion dollars go into the FTR Yearly Revenue allocation process. Whenever a settlement is performed after the S105 for the last calendar day of the month has been completed, any congestion and FTR revenue allocation changes that occur impact the FTR Yearly Excess Congestion fund (whether positive or negative). The yearly revenue allocation determines the amount of excess congestion dollars available as of December 31<sup>st</sup> , after the hourly and monthly revenue allocations have completed for that day. Those dollars are then allocated on a pro rata basis to all AO FTR holders who did not receive their full FTR target revenue allocation during the same calendar year. The yearly revenue allocation process is performed on the S7, S14, S55 and S105 of December 31<sup>st</sup> .  When a non-standard settlement has been performed for an Operating Day prior to the calendar year, any congestion

charge changes and hourly FTR revenue allocation changes impact the next yearly FTR revenue allocation process.

On every FTR statement, the following information is displayed related to the upcoming monthly FTR revenue allocation process:

- A monthly revenue allocation flag indicating whether the monthly revenue allocation was performed on the Operating Day

- The total MISO monthly excess congestion dollar amount collected during the calendar month (up through the Operating Day) that will be used for the monthly revenue allocation process at the end of the month

- The total FTR monthly credited shortfall for all AOs for the calendar month

- The total FTR monthly credited shortfall for the AO for the calendar month

These determinants permit AOs to estimate what their potential future FTR monthly revenue allocation credit may be. The estimated credit amount can change with each Operating Day. Only AOs that are registered with MISO on the Operating Day when the monthly FTR revenue allocation is performed are eligible to receive credits from the FTR monthly revenue allocation.

The FTR Monthly Allocation Charge, including billing determinants, is displayed on the FTR Market Settlement Statement.

### **C.3.1 Calculation Inputs for FTR_MN_ALC**

No calculation inputs for this charge type.

### **C.3.2 Intermediate Calculation for FTR_MN_ALC**

### **C.3.2.1 Intermediate Calculations for determining Day-Ahead Excess Congestion Fund for FTR_MN_ALC**

FGR_OPT_CR <u>Hourly FGR (Option) Credit for an AO ($); please refer to the previously</u> defined calculation definition of this calculation component.

MISO_ FGR_OPT_CR <u>Hourly FGR (Option) Credit for all of MISO ($)</u> = ΣMISO ( FGR_OPT_CR )

|FTR_PTP_OBL_CR|Hourly PTP Obligation FTR Credit for an AO($); please refer to the<br>previously defined calculation definition of this calculation component.|
|---|---|
|MISO_FTR_PTP_OBL_CR|Hourly PTP Obligation FTR Credit for all of MISO($).<br>= ΣMISO( FTR_PTP_OBL_CR )|
|FTR_PTP_OPT_CR|Hourly PTP Option FTR Credit for an AO($); please refer to the<br>previously defined calculation definition of this calculation component.|
|MISO_FTR_PTP_OPT_CR|Hourly PTP Option FTR Credit for all of MISO($).<br>= ΣMISO( FTR_PTP_OPT_CR )|
|AO_FTR_TARG_CR|Total Hourly FTR and FGR Target Credit Revenue allocation Amount for<br>an AO($); this value represents the total hour FTR and FGR credits<br>payable to an AO provided there are sufficient congestion dollars<br>available. Please refer to the previously defined calculation definition of<br>this calculation component.|
|MISO_OB_FTR_TARG_CR|Total Hourly Option B related FTR Target Credit Revenue allocation<br>Amount for MISO Held FTRs($); this value represents the total target<br>hourly Option B related FTR credits for MISO held FTRs provided there<br>are sufficient congestion dollars available. Please refer to the previously<br>defined calculation definition of this calculation component.|
|MISO_CO_FTR_TARG_CR|Total Hourly Carved-Out related FTR Target Credit Revenue allocation<br>Amount for MISO Held FTRs($); this value represents the total target<br>hourly Carved-Out related FTR credits for MISO held FTRs provided<br>there are sufficient congestion dollars available. Please refer to the<br>previously defined calculation definition of this calculation component.|
|FTR_HR_ALC_FCT|Hourly MISO FTR Allocation Factor(factor); this factor determines on an<br>hourly basis the pro rata payout of collected congestion dollars divided<br>by the total target FTR credits for the same Hour. Please refer to the<br>previously defined calculation definition of this calculation component.|
|MISO_OB_FTR_CR|Hourly Option B related FTR Credit Revenue allocation for MISO Held<br>FTRs($); this value represents the total hourly Option B FTR credits for<br>MISO held FTRs.|
||= MISO_OB_FTR_TARG_CR   *   FTR_HR_ALC_FCT|

MISO_CO_FTR_CR <u>Hourly Carved-Out related FTR Credit Revenue allocation for MISO Held FTRs ($); this value represents the total hourly Carved-Out FTR credits</u> for MISO held FTRs. = MISO_CO_FTR_TARG_CR   *   FTR_HR_ALC_FCT *AO_FTR_MN_SHORTFALL <u>Total FTR and FGR Shortfall Amount for the calendar month for an AO</u> ($); a positive value represents the amount of funding that the AO has not been paid, but will be get paid if there are sufficient monthly congestion funds available. = ΣMonth {   Σ H [   Σ AO (   AO_FTR_TARG_CR   -   FTR_PTP_OBL_CR   - FGR_OPT_CR   -    FTR_PTP_OPT_CR )   ]   } ***** ( -1 ) *MISO_FTR_MN_SHORTFALL <u>Total FTR and FGR Shortfall Amount for a calendar month for all of MISO ($); the shortfall does not include shortfall from MISO held FTRs. A</u> positive amount represents the total funding that all AOs have not been paid, but will be paid if there are sufficient monthly congestion funds available. = ΣMISO ( AO_FTR_MN_SHORTFALL ) MISO_DA_HR_CG <u>Total MISO Day-Ahead Hourly Congestion Amount ($); the amount of</u> congestion dollars available from the Day-Ahead Energy and Operating Reserve Market for hourly FTR revenue allocation. The total congestion amount is equal to the congestion charges collected for both the DayAhead and Real-Time Energy and Operating Reserve Markets. A positive value represents congestion funds available for distribution. Please refer to the previously defined calculation definition of this calculation component. MISO_DA_POS_CG <u>Total MISO Day-Ahead Hourly Positive Congestion Amount ($); the</u> amount of positive congestion dollars available for the hourly revenue allocation. Negative hourly Day-Ahead congestion fund dollars are transferred to the Day-Ahead Excess Congestion Fund in order to be offset by other positive hours. Please refer to the previously defined calculation definition of this calculation component. MISO_DA_HR_CG_FOR_FTR <u>Total MISO Day-Ahead Hourly Congestion Fund Available to Fund Hourly FTR Revenue Allocation ($); In the event this fund is not sufficient</u> to fully fund the hourly FTRs, the FTRs may still be funded through the Monthly and Yearly FTR Charge Types. Please refer to the previously defined calculation definition of this calculation component.

MISO_GFAOB_RBT_CG <u>Hourly MISO GFAOB Congestion Rebates ($); the total of all congestion</u> dollars rebated on Option B Grandfathered Day-Ahead Transactions per hour. Please refer to the previously defined calculation definition of this calculation component. MISO_OB_CG_EXCESS <u>MISO Held FTRs for Option B Total Excess Congestion Fund Dollars Not Used to Fund Rebates ($); this value represents all unused congestion</u> dollars from MISO held Option B FTRs for an hour when the amount of the congestion fund available for refund exceeds the refunds. =   ( -1 )   *   MIN (   0 ,   MISO_OB_FTR_CR   - MISO_GFAOB_RBT_CG   ) MISO_DA_GFACO_RBT_CG <u>Hourly MISO Day-Ahead Carved-Out GFA Congestion Rebates ($); the</u> Day-Ahead total of all congestion dollars rebated on Carved-Out Grandfathered Day-Ahead Transactions per hour. Please refer to the previously defined calculation definition of this calculation component. MISO_RT_GFACO_RBT_CG  Hourly MISO Real-Time Carved-Out GFA Congestion Rebates ($); the Real-Time total of all congestion dollars rebated on Carved-Out Grandfathered Real-Time Transactions per hour. Please refer to the previously defined calculation definition of this calculation component. MISO_CO_CG_EXCESS <u>MISO Held FTRs for Carved-Out GFAs Total Excess Congestion Fund Dollars Not Used to Fund Rebates ($); this value represents all unused</u> congestion dollars from MISO held Carved-Out FTRs for an Hour when the amount of the congestion fund available for refund exceeds the refunds. =   ( -1 )   *   MIN (   0 ,   MISO_CO_FTR_CR   -   ( MISO_DA_GFACO_RBT_CG + MISO_RT_GFACO_RBT_CG  ) MISO_DA_MN_CG_FND <u>Total MISO Day-Ahead Congestion Fund Available to Fund Monthly FTR Revenue Allocation ($); the total funding is the sum of all excess</u> congestion funds where funding exceeded hourly FTR revenue allocation requirement, plus any Hour that had negative congestion. The result is summed for the entire calendar month. = Σ Month [  MIN (   0 ,   MISO_DA_HR_CG   -   MISO_DA_POS_CG   )   + MISO_DA_HR_CG_FOR_FTR   +   MISO_FTR_PTP_OBL_CR   + MISO_ FGR_OPT_CR +   MISO_FTR_PTP_OPT_CR   + MISO_OB_FTR_CR   +   MISO_CO_FTR_CR   + MISO_OB_CG_EXCESS   +   MISO_CO_CG_EXCESS   ]

### **C.3.2.2 Intermediate Calculations for FTR Monthly Funding Allocation Portion of FTR_MN_ALC**

^*FTR_MO_TXN FTR Transaction Amount ($); Monthly amount for an AO.

MISO_FTR_MO_TXN MISO FTR Transaction Amount ($); MISO total monthly amount.

= Σ MISO FTR_MO_TXN

FTR_MN_ALC_FCT

<u>Monthly MISO FTR Allocation Factor (factor); this factor determines on a</u> monthly basis the pro rata payout of excess collected congestion dollars plus the FTR monthly auction residual dollars divided by the total FTR shortfall for the month.

= MIN {  ( [  MISO_DA_MN_CG_FND + MISO_FTR_MO_TXN ]  / MISO_FTR_MN_SHORTFALL ) , 1 }

*FTR_MN_ALC_FL

<u>Monthly FTR Revenue Allocation Flag ("Y" or "N"); a flag that indicates</u> whether the FTR Monthly Revenue Allocation Charge Type is calculated. This flag is set to "Y" when the last Operating Day of a calendar month is settled.

= IF ( _Operating Day_ = _Last Day of the Calendar Month ,_ THEN   "Y" , ELSE   "N"   )

### **C.3.3 Charge Type Calculation for FTR_MN_ALC**

^*FTR_MN_ALC

<u>FTR Monthly Allocation Amount for an AO ($); This charge type is only</u> calculated when settling the S7, S14, S55, and S105 for the last day of the calendar month The formula rounded to the nearest cent and is displayed in dollars.

= IF {   FTR_MN_ALC_FL   = "Y" ,

THEN    [   FTR_MN_ALC_FCT   *   AO_FTR_MN_SHORTFALL *   ( -1 )   ] ,   ELSE   0   }

## **C.4 Financial Transmission Rights Transaction Amount (FTR_TXN)**

The FTR Transaction Amount is used to: 1) settle and invoice FTR purchases and sales, and 2) facilitate dollar exchanges between AOs originally allocated FTR(s) holding FTR Auction Revenue Rights, and AOs with retail choice Load obligations.

MPs may buy or sell FTRs through FTR auctions. Records of purchases and sales of FTRs are simply passed from the FTR system to Market Settlements where purchases and sales are netted into a daily settlement value, and then passed to the Financial System for inclusion on Invoices. FTR Transactions are not resettled, they are assumed to be final when posted to Market Settlements; any change to the sale price of an FTR purchased or sold is conveyed to Market Settlements as an adjustment.

For retail choice states, AOs originally allocated FTR(s) in an allocation may be assigned FTR Auction Revenue Rights. The auction value of these rights may be allocated to different AOs based on LRS. The actual determination of ratio share is calculated by the original AO. MISO facilitates the dollar exchange between the original AO that held the FTRs, and the other AOs to which the auction value is allocated, by permitting the original entity to record on a website the ratio share to allocate to the new AOs. This information is passed to Market Settlements and shows up in the FTR Market Settlement Statement as FTR Transaction Records. Each time a new designation is made, FTR Transaction Records will be sent to Market Settlements and processed on the next Operating Day initial settlement (S7), thus transferring the credits and charges.

FTR Transaction Records are always settled on the first Operating Day initial settlement (S7) after they are received by the settlement system.

The FTR Transaction Amount, including billing determinants, is displayed on the FTR Market Settlement Statement.

### **C.4.1 Calculation Inputs for FTR_TXN**

FTR_TXN_RECORD <u>FTR Transaction Record purchase ($).</u>

### **C.4.2 Intermediate Calculations for FTR_TXN**

There are no intermediate calculations for FTR_TXN.

### **C.4.3 Charge Type Calculation for FTR_TXN**

*FTR_TXN <u>FTR Transaction Amount ($); the formula result is displayed in dollars.</u>

=  ( FTR_TXN_RECORD )

## **C.5 Financial Transmission Rights Yearly Allocation Amount (FTR_YR_ALC)**

The FTR Yearly Allocation Amount is a distribution of excess congestion funds from prior calendar years to FTR Holders during the prior year that did not receive their fulltargeted credit revenue allocation. The excess congestion funds are distributed on a prorated basis to all AOs based on the amount of FTR credit shortfall each has remaining after the hourly and monthly revenue allocation processes for the previous calendar year. MISO held FTRs for Option B and Carved-Out GFAs are excluded from the yearly revenue allocation process.

The FTR settlement dollar revenue allocation process (i.e., payments to FTR holders from MISO) occurs for an FTR in three processes:

- **Hourly revenue allocation process (FTR_HR_ALC)** – The hourly revenue allocation process determines the amount of congestion dollars available in a single Hour and then allocates those dollars to holders of FTRs for the same Hour. For each AO and MISO held FTR, Market Settlements calculates the hourly target revenue allocation value based on the Day-Ahead Energy and Operating Reserve Market. The hourly revenue allocation target is the amount of credit that an FTR is paid if there are sufficient congestion dollars available. When there are sufficient congestion dollars available to pay an FTR with its full credit, it is referred to as being a fully funded FTR. If less congestion dollars are collected in an Hour than is needed to pay all FTR Holders their target value, then all FTR Holders are paid on a prorated basis for that Hour. The difference between an AO's target revenue allocation and the actual credit paid is referred to as shortfall. When AOs are not fully funded by the hourly available congestion dollars, AOs are eligible to receive additional revenue allocations to cover their shortfall in the monthly and/or the yearly revenue allocations. For example, if $10,000 is collected in congestion for an Hour, but total FTRs are owed $20,000, then each FTR Holder is only credited 50% of what they are owed during that Hour. The hourly FTR revenue allocation process is performed each time an Operating Day is settled, whether it is a normally scheduled settlement or an additional non-

   - standard settlement. A non-standard settlement is defined as a settlement that is not 7, 14, 55, or 105 days after the Operating Day.

- **Monthly revenue allocation process (FTR_MN_ALC)** – The monthly revenue allocation determines the amount of excess congestion dollars available in the calendar month and allocates those dollars on a pro rata basis to all AO FTR Holders who did not receive their full FTR target revenue allocation during the hourly process for the same calendar month. Excess congestion dollars occur when the total congestion for an Hour exceed the 100% FTR revenue allocation for that Hour. The FTR Monthly Revenue allocation Amount only calculates when the last Operating Day of the month is settled for S7, S14, S55, and S105. The Monthly FTR revenue allocation process is never performed on a non-standard settlement, which does not cause the monthly revenue allocation process to occur.

- **Yearly revenue allocation process (FTR_YR_ALC)** – After the last FTR Monthly Revenue allocation is completed for a calendar month (day 105 settlement for the last calendar day of the month), any unallocated excess congestion dollars go into the FTR Yearly Revenue allocation process. Whenever a settlement is performed after the S105 for the last calendar day of the month has been completed, any congestion and FTR revenue allocation changes that occur impact the FTR Yearly Excess Congestion fund (whether positive or negative). The yearly revenue allocation determines the amount of excess congestion dollars available as of December 31<sup>st</sup> , after the hourly and monthly revenue allocations have completed for that day. Those dollars are then allocated on a pro rata basis to all AO FTR Holders who did not receive their full FTR target revenue allocation during the same calendar year. The yearly revenue allocation process is performed on the S7, S14, S55 and S105 of December 31<sup>st</sup> . When a non-standard settlement is performed for an Operating Day prior to the calendar year, any congestion charge changes and hourly FTR revenue allocation changes impact the next yearly FTR revenue allocation process.

On every FTR statement, the following information is displayed related to the upcoming yearly FTR revenue allocation process:

- A yearly revenue allocation flag indicating whether the yearly revenue allocation was performed on the Operating Day

- The total MISO yearly excess congestion dollar amount collected during the calendar year (up through the Operating Day) that will be used for the yearly revenue allocation process at the end of the year

- The total FTR yearly credited shortfall for all AOs for the calendar year

- The total FTR yearly credited shortfall for the AO for the calendar year

These determinants permit AOs to estimate what their potential future FTR yearly revenue allocation credit may be. The estimated credit amount can change with each Operating Day. Only AOs that are registered with MISO on the Operating Day when the yearly FTR revenue allocation is performed are eligible to receive credits from the FTR yearly revenue allocation.

The FTR Yearly Allocation Charge, including billing determinants, is displayed on the FTR Market Settlement Statement.

### **C.5.1 Calculation Inputs for FTR_YR_ALC**

There are no calculation inputs.

### **C.5.2 Intermediate Calculations for FTR_YR_ALC**

### **C.5.2.1 Intermediate Calculations for determining Excess Congestion Fund for FTR_YR_ALC**

MISO_MN_CG_FND <u>MISO Accumulated Excess Congestion for <Month></u> ($); this is equal to all the congestion funds collected during the month less all the FTR Hourly Revenue allocations and those revenue allocations for MISO held FTRs. Please refer the previously defined calculation definition of this component.

PRIOR_YR_CG_CHG <u>Prior Years Congestion Dollar Changes ($); any change in congestion</u> dollars due to additional settlements performed for Operating Days prior to January 1st of the calendar year that were not performed prior to the last yearly FTR revenue allocation. The dollar changes are tracked by MISO Market Settlements and provided as an input to the next FTR Yearly Revenue allocation in order to maintain MISO revenue neutral.

FTR_MN_ALC <u>FTR Monthly Allocation Amount for an AO; the formula result is</u> displayed in dollars ($); the formula result is for the month, rounded to the nearest cent and is displayed in dollars. Please refer to the previously defined calculation definition of this calculation component. AO_FTR_MN_SHORTFALL <u>Total FTR and FGR Shortfall Amount for the calendar month for an AO</u> ($); the shortfall is determined for a calendar month by calculating the hourly target credit amount and then subtracting from that value all the credits given in the hourly revenue allocation. Please refer to the previously defined calculation definition of this calculation component.. *AO_FTR_YR_SHORTFALL <u>Total FTR and FGR Shortfall Amount for a calendar year for an AO ($);</u> the annual shortfall for an AO is equal to the sum of its monthly shortfalls less the credits it received in the monthly FTR revenue allocations. = ΣYear (   AO_FTR_MN_SHORTFALL +   FTR_MN_ALC   ) *MISO_FTR_YR_SHORTFALL <u>Total FTR and FGR Shortfall Amount for a calendar year for all of MISO</u> ($); the shortfall does not include shortfall from MISO held FTRs. The annual shortfall for all MISO is equal to the sum of the AO yearly shortfalls. = ΣMISO ( AO_FTR_YR_SHORTFALL )

^*MISO_YR_CG_FND <u>MISO Accumulated Excess Congestion for <Year></u> ($); is the total excess congestion fund dollars collected during the calendar year less all the FTR Hourly Revenue allocations, hourly revenue allocations for MISO held FTRs, FTR Monthly Revenue allocations, and any change in congestion dollars due to additional settlements performed for Operating Days prior to January 1st of the calendar year that were not performed prior to the last yearly FTR revenue allocation. The calculation is performed for each month, summed to a calendar year total, and rounded to two decimal places.

- = ΣYear [   MISO_MN_CG_FND   +   ΣMISO ( FTR MN_ALC )   ]   + PRIOR_YR_CG_CHG

### **C.5.2.2 Intermediate Calculations for FTR Yearly Funding Allocation Portion of FTR_YR_ALC**

*FTR_YR_ALC_FCT

<u>Yearly MISO FTR Allocation Factor (factor); this factor determines for the</u> prior calendar year the pro rata payout of excess collected congestion dollars divided by the total FTR shortfall of all AOs for the year.

= MIN {  (  MISO_YR_CG_FND  /  MISO_FTR_YR_SHORTFALL  ) ,  1  }

*FTR_YR_ALC_FL

<u>Yearly FTR Revenue Allocation Flag ("Y" or "N"); a flag that indicates</u> whether the FTR Yearly Revenue Allocation Charge Type is calculated. This flag is set to "Y" when the last Operating Day of a calendar year is settled for the last regularly scheduled settlement (i.e., S105).

= IF ( _Operating Day_ = _Last Regular Settlement Day of the Calendar Year ,_ THEN   "Y" ,   ELSE   "N"   )

### **C.5.3 Charge Type Calculation for FTR_YR_ALC**

^*FTR_YR_ALC

<u>FTR Yearly Allocation Amount for an AO; this charge type is only</u> calculated when settling the S105 for the last day of the calendar year. The formula result is rounded to the nearest cent and is displayed in dollars.

= IF {   FTR_YR_ALC_FL   = "Y" ,

THEN    [   FTR_YR_ALC_FCT   *   AO_FTR_YR_SHORTFALL *   ( -1 )   ] ,   ELSE   0   }

## **C.6 Financial Transmission Rights Monthly Transaction Amount (FTR_MO_TXN)**

Effective January 1, 2008, the FTR Monthly Transaction Amount is used to settle and invoice FTR purchases and sales from each monthly auction.

MPs may buy or sell FTRs through FTR auctions. Records of purchases and sales of FTRs are simply passed from the FTR system to Market Settlements where purchases and sales are netted into a daily settlement value, and then passed to the Financial System for inclusion on Invoices. During the settlement of these transactions only a portion of the AO’s total settlement is processed depending on the duration of the FTR. This calculation is performed upon settlement or resettlement of the first calendar day of the month

FTR Monthly Transaction Records are included in each settlement of the first Operating Day of the Calendar Month.

The net AO FTR Monthly Transaction Amount and individual transactions are displayed on the FTR Market Settlement Statement.

### **C.6.1 Calculation Inputs for FTR_MO_TXN**

*MO_FTR_TXN Monthly FTR Transaction Record purchase or sale ($).

### **C.6.2 Intermediate Calculations for FTR_MO_TXN**

FTR_DUR <u>FTR Duration; the number of months between the *STARTTIME and</u> *STOPTIME of the MO_FTR_TXN.

### **C.6.3 Charge Type Calculation for FTR_MO_TXN**

^*FTR_MO_TXN <u>FTR Transaction Amount ($); the formula result is displayed in dollars.</u> = Σ AO ((1 / FTR_DUR) * MO_FTR_TXN)

## **C.7 Financial Transmission Rights Full Funding Guarantee Amount (FTR_FFG)**

The FTR Full Funding Guarantee Amount is constructed of Hourly, Monthly and Yearly components. The Hourly component is the compliment to the actual value of FTRs determined in the hourly process (FR_HR_ALC) to bring the total to the target value. The FTR_FFG amount is continued to be carried as shortfall, which may be offset by the monthly or yearly true-up funding processes (FTR_MN_ALC & FTR_YR_ALC). When an AO receives monthly or yearly true-up an adjustment to the FTR_FFG amount is made to keep the AO at 100% funding through all charge types.

The three components of Full Funding Guarantee:

- 1) Amount calculated in the hourly funding process on every Operating Day

- 2) Guarantee credit reduction when offset by the monthly FTR true-up process, calculated only on settlements when a monthly true-up is performed

- 3) Guarantee credit reduction when offset by the yearly FTR true-up process, calculated only on settlements when a yearly true-up is performed

### **C.7.1 Calculation Inputs for FTR_FFG**

FTR_PTP_OBL_CHARGE <u>Total Hourly PTP Obligation FTR Charge for an AO ($); Please refer to</u> the previously defined calculation definition of this component.

AO_FTR_TARG_CR <u>Total Hourly FTR and FGR Target Credit Revenue Allocation Amount for an AO ($); Please refer to the previously defined calculation definition of</u> this calculation component. *^FTR_HR_ALC_HR <u>Hourly FTR Hourly Allocation Amount for an AO ($); Please refer to the</u> previously defined calculation definition of this calculation component. ^*FTR_MN_ALC <u>FTR Monthly Allocation Amount for an AO ($); Please refer to the</u> previously defined calculation definition of this calculation component. ^*FTR_YR_ALC <u>FTR Yearly Allocation Amount for an AO ($); Please refer to the</u> previously defined calculation definition of this calculation component.

### **C.7.2 Intermediate Calculations for FTR_FFG**

FTR_FFG_HR

<u>Financial Transmission Rights Full Funding Guarantee Hourly Amount for an AO ($).</u>

= ( AO_FTR_TARG_CR   +   FTR_PTP_OBL_CHARGE   – FTR_HR_ALC_HR)

FTR_FFG_MN

<u>Financial Transmission Rights Full Funding Guarantee Monthly Amount for an AO ($).</u>

= ( -1 ) * FTR_MN_ALC

FTR_FFG_YR

<u>Financial Transmission Rights Full Funding Guarantee Yearly Amount for an AO ($).</u> = ( -1 ) * FTR_YR_ALC

### **C.7.3 Charge Type Calculation for FTR_FFG**

^*FTR_FFG <u>FTR Full Funding Guarantee Amount for an AO ($); the result is an AO's</u> daily total credit for all their FTRs (inclusive of flowgates). **=** Σ H    (FTR_FFG_HR ) + FTR_FFG_MN + FTR_FFG_YR

## **C.8 Financial Transmission Rights Guarantee Uplift Amount (FTR_GUL)**

The FTR Guarantee Uplift Amount distributes the cost of the Full Funding Guarantee to AOs pro rata by their total credit target FTR value for the period. On an hourly basis this results in a charge equal and opposite to the FFG credit the AO received. On a Monthly and Yearly basis the uplift is adjusted such that the amount paid by an AO is proportional to its total FTR credit target allocation for the period. Since this is a different basis than the Monthly and Yearly FTR funding true-ups, this may result in an AO bearing a larger portion of the cost than it received in the FFG for the period.

FTR Guarantee Uplift has 3 components:

- 1) Amount calculated in the hourly funding process on every Operating Day; when the monthly or yearly components are calculated this amount is 0.

- 2) Uplift charge reduction when offset by the monthly FTR true-up process, (FTR_MN_ALC), calculated only on settlements when a monthly true-up is performed – interim bill determinants are also only displayed when a monthly true-up is performed.

- 3) Uplift charge reduction when offset by the yearly FTR true-up process, (FTR_YR_ALC), calculated only on settlements when a yearly true-up is performed – interim bill determinants are also only displayed when a yearly true-up is performed.

### **C.8.1 Calculation Inputs for FTR_GUL**

FTR_FFG_HR

<u>Financial Transmission Rights Full Funding Guarantee Hourly Amount for an AO ($); please refer to the previously defined calculation definition</u> of this calculation component.

AO_FTR_TARG_CR

<u>Total Hourly FTR and FGR Target Credit Revenue Allocation Amount for an AO ($); please refer to the previously defined calculation definition of</u> this calculation component.

^*FTR_FFG <u>FTR Full Funding Guarantee Amount for an AO ($); please refer to the</u> previously defined calculation definition of this calculation component.

### **C.8.2 Intermediate Calculations for FTR_GUL**

|FTR_GUL_HR|Financial Transmission Rights Guarantee Uplift Hourly Amount for an AO<br>($).<br>= ( -1 )  *  FTR_FFG_HR|
|---|---|
|*AO_FTR_M_TARG_CR|Asset Owner FTR Monthly Target Credit Allocation Amount($).<br>=ΣMonth ( AO_FTR_TARG_CR )|
|*AO_FTR_Y_TARG_CR|Asset Owner FTR Yearly Target Credit Allocation Amount($).<br>= ΣYear( AO_FTR_TARG_CR )|
|*MISO_FTR_M_TARG_CR|MISO FTR Monthly Target Credit Allocation Amount($).<br>= ΣMISO( AO_FTR_M_TARG_CR   )|
|*MISO_FTR_Y_TARG_CR|MISO FTR Yearly Target Credit Allocation Amount($).<br>= ΣMISO( AO_FTR_Y_TARG_CR  )|
|*MISO_FTR_FFG_M|MISO FTR Full Funding Guarantees for the Month ($).<br>= ΣMISO-Month( FTR_FFG )|
|*MISO_FTR_FFG_Y|MISO FTR Full Funding Guarantees for the Year($).<br>= ΣMISO-Year( FTR_FFG )|
|*AO_FTR_GUL_M_PVS|Asset Owner Guarantee Uplift for the Month (Previous to current OD<br>being settled)($).<br>= ΣAO-Month( FTR_GUL )|
|*AO_FTR_GUL_Y_PVS|Asset Owner Guarantee Uplift for the Year (Previous to current OD being<br>settled)($).<br>= ΣAO-Year( FTR_GUL )|
|^FTR_GUL_MN|Financial Transmission Rights Guarantee Uplift Monthly Amount for an<br>AO($);<br>= ( -1 ) * ( AO_FTR_M_TARG_CR   / MISO_FTR_M_TARG_CR ) * (|
|MISO_FTR_FFG_M)|–   AO_FTR_GUL_M_PVS|
|^FTR_GUL_YR|Financial Transmission Rights Guarantee Uplift Yearly Amount for an AO<br>($);|
||= ( -1 ) * ( AO_FTR_Y_TARG_CR   / MISO_FTR_Y_TARG_CR ) * (|

MISO_FTR_FFG_Y)

-   AO_FTR_GUL_Y_PVS

### **C.8.3 Charge Type Calculation for FTR_GUL**

^*FTR_GUL

<u>FTR Guarantee Uplift Amount for an AO ($); the result is an AO's daily</u> total charge for all their FTRs (inclusive of flowgates).

- **=** Σ H    (FTR_GUL_HR ) + FTR_GUL_MN + FTR_GUL_YR

## **C.9 Financial Transmission Rights Annual Transaction Amount (FTR_ARR_FTR_TXN)**

The FTR Annual Transaction Amount is used to settle and invoice FTR purchases and sales from the Annual FTR Auction. The transaction amount includes the results from the peak and off-peak auctions for each of the four seasons.

MPs may buy and/or sell FTRs through annual FTR auctions. MPs may also selfschedule their ARRs in Annual FTR Auctions in order to purchase the underlying FTR instrument. Records of purchases and sales of FTRs are simply passed from the FTR system to Market Settlements where purchases and sales are netted into a daily settlement value and then passed to the Financial System for inclusion on Invoices. During the settlement of these transactions only a portion of the AO’s total settlement is processed depending on the duration of the FTR. This calculation is performed upon settlement or resettlement of the first calendar day of the month.

The AO’s net FTR Annual Transaction Amount and individual transactions are displayed on the FTR Market Settlement Statement.

### **C.9.1 Calculation Inputs for FTR_ARR_FTR_TXN**

*SEA_FTR_TXN <u>Seasonal FTR Transaction; FTR purchased and/or sold in the Annual</u> FTR Auction by an AO. FTR_TXN_AMT <u>FTR Transaction Amount ($); purchase/sale price (VAL) of the</u> SEA_FTR_TXN.

### **C.9.2 Intermediate Calculations for FTR_ARR_FTR_TXN**

FTR_DUR <u>FTR Duration; the number of months between the STARTTIME and</u> STOPTIME of the SEA_FTR_TXN.

### **C.9.3 Charge Type Calculation for FTR_ ARR_FTR _TXN**

^*FTR_ ARR_FTR _TXN <u>FTR Annual Transaction Amount ($); the formula result is displayed in</u> dollars.

= Σ AO ((1 / FTR_DUR) * FTR_TXN_AMT)

## **C.10 Auction Revenue Rights Transaction Amount (FTR_ARR_ARR_TXN)**

The ARR Transaction Amount is the net credit or charge from the monthly revenue settlement of ARRs. An MP holding an ARR is entitled to the auction revenue associated with the underlying FTR. The value of the ARR is determined by the clearing price of the associated FTR in the Annual FTR Auction. A MPs total ARR Transaction Amount is comprised of both feasible and infeasible ARRs. The MW volume of each ARR may be adjusted due to retail load shifting that has occurred in the ARR Zone. A discount factor is applied to the feasible ARRs if the Annual FTR Auction revenue is less than the target value of the feasible ARRs. The full value of the infeasible ARRs, which is uplifted to LTTR holders, is included in the calculation. During the settlement of these transactions only a portion of the AO’s total settlement is processed depending on the duration of the ARR. This calculation is performed upon settlement or resettlement of the first calendar day of the month.

Note: The calculations below are performed separately for Peak and Off-Peak ARRs and then aggregated together for the total FTR_ARR_ARR_TXN amount.

### **C.10.1 Calculation Inputs for FTR_ARR_ARR_TXN**

|*ARR_TXN|ARR Transaction;ARR allocated to the AO in the Annual ARR<br>Allocation.|
|---|---|
|ARR_PRC|ARR Price($); Price (PRC) per MW of the ARR_TXN.|
|ARR_FEAS_MW|Feasible ARR MWs (MW); MW value (VOL) of an ARR_TXN where<br>STAGE is either 1AF, 1BF, or 1B.|
|ARR_INFEAS_MW|Infeasible ARR MWs (MW); MW value (VOL) of an ARR_TXN where<br>STAGE is 1BIF.|
|PK_TYP|Peak Type(“On Peak” or “Off Peak”); variable that indicates whether the<br>ARR_TXN is for On Peak or Off Peak based on the PEAK_FL on the<br>ARR_TXN. A PEAK_FL of "Y" indicates the ARR_TXN is On Peak. A<br>PEAK_FL of "N" indicates the ARR_TXN is Off Peak.|

*FTR_ARR_FTR_TXN <u>FTR Transaction Amount ($); please refer to the previously defined</u> calculation definition of this calculation component. *ARR_TXN_RLS_ADJ <u>ARR Transaction Adjustment for Retail Load Shift; for a given peak type</u> and stage. A summarized adjustment transaction representing the net MW volume and average price for all ARR’s gained or lost by an AO of the stated peak type and stage due to Retail Load Shift. ARR_RLS_MW <u>ARR MW volume from Retail Load Shift (MW); the net adjustment</u> volume (VOL from the ARR_TXN_RLS_ADJ) of ARR MWs gainned or lost by an AO due to Retail Load Shift. This may be a positive or negative value.

ARR_RLS_PRC <u>ARR Price per MW from Retail Load Shift (MW); the average price (PRC</u> from the ARR_TXN_RLS_ADJ) per MW for ARRs gainned or lost by an AO due to Retail Load Shift. MISO Discount Factor for Feasible ARRs is applied to the dollar amounts transferred from Feasible ARRs.

### **C.10.2 Intermediate Calculations for FTR_ARR_ARR_TXN**

ARR_DUR <u>ARR Duration; The number of months between the STARTTIME and</u> STOPTIME of the ARR_TXN.

AO_FEAS_TARG PK_TYP <u>Target Amount for an AO’s Feasible ARRs ($);</u> = Σ AO ((1 / ARR_DUR PK_TYP) * (ARR_FEAS_MW PK_TYP  * ARR_PRC PK_TYP)) *MISO_FEAS_ TARG PK_TYP <u>Target Amount for all MISO’s Feasible ARRs ($); The associated</u> determinant on the FTR statement for on peak is MISO_ARR_FEAS_PK_TARG_DLS and for off peak is MISO_ARR_FEAS_TARG_DLS. = Σ MISO ((1 / ARR_DUR PK_TYP) * (ARR_FEAS_MW PK_TYP * ARR_PRC PK_TYP))

*MISO_FTR_TXN PK_TYP <u>FTR Transaction Amount for all MISO ($); The associated determinant</u> on the FTR statement for on peak is MISO_ARR_FTR_PK_SEAS_TXN_DLS and for off peak is MISO_ARR_FTR_SEAS_TXN_DLS. = Σ MISO (FTR_ARR_FTR_TXN PK_TYP)

MISO_FEAS_DISC_FCTPK_TYP <u>MISO Discount Factor for Feasible ARRs (factor).</u>

IF MISO_FEAS_TARG PK_TYP >= 0, THEN 1, ELSE

MIN ((MISO_FTR_TXN PK_TYP / (MISO_FEAS_TARG PK_TYP * -1)), 1)

AO_FEAS_ACT PK_TYP

<u>Actual Amount for an AO’s Feasible ARRs ($).</u>

= AO_FEAS_TARG PK_TYP * MISO_FEAS_DISC_FCT PK_TYP

AO_INFEAS PK_TYP

<u>Amount for an AO’s Infeasible ARRs ($).</u>

= Σ AO ((1 / ARR_DUR PK_TYP) * (ARR_INFEAS_MW PK_TYP  * ARR_PRC PK_TYP))

AO_ARR_MO_RLS_ADJ

<u>Monthly ARR RLS Adjustment Amount ($); for a peak type and stage. An</u> AOs monthly increase or decrease in ARR revenue for ARRs gained or lost in the previous month due to Retail Load Shift, summarized by peak type and stage, total volume times average price per megawatt.

= Σ ARR_TXN_RLS_ADJ (ARR_RLS_MW * ARR_RLS_PRC)

### **C.10.3 Charge Type Calculation for FTR_ARR_ARR_TXN**

^*FTR_ARR_ARR_TXN <u>ARR Transaction Amount for an AO ($); the result is an AO's monthly</u> total charge or credit for all their ARRs including adjustments for Retail Load Shift.

= ((AO_FEAS_ACT ON PEAK + AO_INFEAS ON PEAK) + (AO_FEAS_ACT OFF PEAK + AO_INFEAS OFF PEAK) + AO_ARR_MO_RLS_ADJ)

## **C.11 Auction Revenue Rights Infeasible Uplift Amount (FTR_ARR_INF_UPL)**

Infeasible ARRs are funded via uplift to LTTR holders based on a ratio share of LTTR MWs held by an AO against all LTTR MWs in MISO. The LTTR MWs are those ARRs allocated as Stage 1A and 1B Feasible and Stage 1B Infeasible and excludes Stage 1B and Stage 2. The MW volume of each ARR owned by an AO may be adjusted due to retail load shifting that has occurred in the ARR Zone. During the settlement of these transactions only a portion of the AO’s total settlement is processed depending on the duration of the ARR. This calculation is performed upon settlement or resettlement of the first calendar day of the month.

During the Second Planning Area transition period, Infeasible ARRs will be uplifted by Planning Area (Region) – to the First Plannng Area (MISO Classic or “MPA”) or Second Planning Area (Southern Region or “SPA”). Each ARR will have a zero percent, fifty percent or 100 percent association to each region and will aggregate to one or both Planning Area totals. An AO’s ratio share of each Planning Area’s total Infeasible LTTR megawatts will determine the their uplift amount for each Planning Areas’s total Infeasible dollars.

Note: In year 1 of the new Annual ARR Allocation methodology, there will not be any Infeasible ARRs.

Note: The calculations below are performed separately for Peak and Off-Peak ARRs and then aggregated together for the total FTR_ARR_INF_UPL amount.

### **C.11.1 Calculation Inputs for FTR_ARR_INF_UPL**

*ARR_TXN <u>ARR Transaction; ARR allocated to the AO in the Annual ARR</u> Allocation. SRC_PA Planning Area Association for ARR_TXN source node (“MPA” or “SPA”); There is such an association for all node types except interface nodes. When the source node is an interface node, the Planning Area Association for the ARR_TXN is determined by the sink node’s association.

SNK_PA Planning Area Association for ARR_TXN source node (“MPA” or “SPA”); There is such an association for all node types except interface nodes. When the source node is an interface node, the Planning Area Association for the ARR_TXN is determined by the source node’s association ARR_PRC <u>ARR Price ($); Price (PRC) per MW of the ARR_TXN.</u> ARR_LTTR_MW <u>LTTR MW (MW); MW value (VOL) of an ARR_TXN where STAGE is</u> 1AF, 1BF, or 1BIF. ARR_INFEAS_MW <u>Infeasible ARR MWs (MW); MW value (VOL) of an ARR_TXN where</u> STAGE is 1BIF. PK_TYP <u>Peak Type (“On Peak” or “Off Peak”); variable that indicates whether the</u> ARR_TXN is for On Peak or Off Peak based on the PEAK_FL on the ARR_TXN. A PEAK_FL of "Y" indicates the ARR_TXN is On Peak. A PEAK_FL of "N" indicates the ARR_TXN is Off Peak. *ARR_TXN_RLS_ADJ <u>ARR Transaction Adjustment for Retail Load Shift; for a given peak type</u> and stage. A summarized adjustment transaction representing the net MW volume and average price for all ARR’s gained or lost by an AO of the stated peak type and stage due to Retail Load Shift. ARR_RLS_LTTR_MW <u>LTTR ARR MW volume from Retail Load Shift (MW); for a given peak</u> type and stage. The net adjustment volume from LTTR ARRs gained or lost by an AO for stage 1AF, 1BF, and 1BIF ARRs due to Retail Load Shift. This may be a positive or negative value.

### **C.11.2 Intermediate Calculations for FTR_ARR_INF_UPL**

ARR_DUR <u>Duration of the ARR; The number of months between the STARTTIME</u> and STOPTIME of the ARR_TXN.

ARR_PCT SPA ARR Percentage Allocation to Second Planning Area (SPA) (ratio). The percentage of an Infeasible ARR which will be allocated to the SPA. = IF SRC_PA = SPA AND SNK_PA = SPA THEN 100 ELSE

IF SRC_PA = SPA AND SNK = INT THEN 100

ELSE IF SNK_PA = SPA AND SRC = INT THEN 100 ELSE IF SRC_PA = SPA OR SNK_PA = SPA THEN 50 ELSE 0 ARR_PCT NPA ARR Percentage Allocation to First Planning Area (NPA) (ratio). The percentage of an Infeasible ARR which will be allocated to the NPA. = IF SRC_PA = NPA AND SNK_PA = NPA THEN 100 ELSE IF SRC_PA = NPA AND SNK = INT THEN 100 ELSE IF SNK_PA = NPA AND SRC = INT THEN 100 ELSE IF SRC_PA = NPA OR SNK_PA = NPA THEN 50 ELSE 0 AO_LTTR_MW PK_TYP <u>NPA LTTR MW Amount for an AO (MW).</u> = Σ AO ( (ARR_LTTR_MW PK_TYP + ARR_RLS_LTTR_MW PK_TYP) * ARR_PCT NPA ) *MISO_LTTR_MW PK_TYP <u>NPA LTTR MW Amount for all MISO (MW); the associated determinant</u> on the FTR statement for on peak is MISO_ARR_PK_STG1A_VOL and for off peak is MISO_ARR_STG1A_VOL. = Σ MISO ( ARR_LTTR_MW PK_TYP) AO_LTTR_RS PK_TYP <u>NPA LTTR Ratio Share for an AO (ratio).</u> = (AO_LTTR_MW PK_TYP / MISO_LTTR_MW PK_TYP) *MISO_INFEAS_DLS PK_TYP <u>NPA Dollar Amount for all MISO’s Infeasible ARRs ($); the associated</u> determinant on the FTR statement for on peak is MISO_ARR_PK_INFEAS_DLS and for off peak is MISO_ARR_INFEAS_DLS. = Σ MISO ((1 / ARR_DUR PK_TYP) * (ARR_INFEAS_MW PK_TYP * ARR_PCT NPA * ARR_PRC PK_TYP))

AO_SPA_LTTR_MW PK_TYP <u>SPA LTTR MW Amount for an AO (MW).</u> = Σ AO ( (ARR_LTTR_MW PK_TYP + ARR_RLS_LTTR_MW PK_TYP) * ARR_PCT SPA )

*MISO_SPA_LTTR_MW PK_TYP <u>SPA LTTR MW Amount for all MISO (MW); the associated determinant</u> on the FTR statement for on peak is MISO_SPA_ARR_PK_STG1A_VOL and for off peak is MISO_SPA _ARR _STG1A_VOL.

= Σ MISO (SPA_ARR_LTTR_MW PK_TYP)

AO_SPA_LTTR_RS PK_TYP

##### <u>SPA LTTR Ratio Share for an AO (ratio).</u>

= (AO_SPA_LTTR_MW PK_TYP / MISO_SPA_LTTR_MW PK_TYP)

*MISO_SPA_INFEAS_DLS PK_TYP <u>Dollar Amount for all MISO SPA’s Infeasible ARRs ($); the</u>

associated determinant on the FTR statement for on peak is MISO_SPA_ARR_PK_INFEAS_DLS and for off peak is MISO_SPA_ARR_INFEAS_DLS.

= Σ MISO ((1 / ARR_DUR PK_TYP) * ARR_INFEAS_MW PK_TYP * ARR_PCT SPA * ARR_PRC PK_TYP))

### **C.11.3 Charge Type Calculation for FTR_ARR_INF_UPL**

^*FTR_ARR_INF_UPL

<u>ARR Infeasible Uplift Amount for an AO ($); the result is an AO's monthly</u> total charge for infeasible ARRs.

- = [ (AO_LTTR_RS ON PEAK * MISO_INFEAS_DLS ON PEAK) +

- (AO_LTTR_RS OFF PEAK * MISO_INFEAS_DLS OFF PEAK) +

(AO_SPA_LTTR_RS ON PEAK * MISO_SPA_INFEAS_DLS ON PEAK) + (AO_SPA_LTTR_RS OFF PEAK * MISO_SPA_INFEAS_DLS OFF PEAK) ] * -1

## **C.12 Auction Revenue Rights Stage 2 Distribution Amount (FTR_ARR_STG2_DIST)**

The residual revenue (dollar amount left over after funding feasible ARRs) from the Annual FTR Auction is used to fund Stage 2 ARRs when funds exist. The funds are distributed pro-rata based on an AO’s share of all Stage 2 MWs. The FTR system provides Market Settlements with the Nomination Cap and Allocated MW’s per AO per ARR Zone. The Nomination Cap and Allocated MWs may be adjusted due to retail load shifting that has occurred in the ARR Zone. The difference between the Nomination Cap and Allocated MWs is the Stage 2 MWs. During the settlement of these transactions only a portion of the AO’s total settlement is processed depending on the duration of the ARR. This calculation is performed upon settlement or resettlement of the first calendar day of the month.

Note: The calculations below are performed separately for Peak and Off-Peak ARRs and then aggregated together for the total FTR_ARR_STG2_DIST amount.

### **C.12.1 Calculation Inputs for FTR_ARR_STG2_DIST**

|*ARR_TXN|ARR Transaction;ARR allocated to the AO in the Annual ARR<br>Allocation.|
|---|---|
|PK_TYP|Peak Type(“On Peak” or “Off Peak”); variable that indicates whether the<br>ARR_TXN is for On Peak or Off Peak based on the PEAK_FL on the<br>ARR_TXN. A PEAK_FL of "Y" indicates the ARR_TXN is On Peak. A<br>PEAK_FL of "N" indicates the ARR_TXN is Off Peak.|
|*MISO_FTR_TXNPK_TYP|FTR Transaction Amount for all MISO($); please refer to the previously<br>defined calculation definition of this component.|
|*MISO_FEAS_ TARGPK_TYP|Target Amount for all MISO’s Feasible ARRs($); please refer to the<br>previously defined calculation definition of this component.|
|MISO_FEAS_DISC_FCTPK_TYP|MISO Discount Factor for Feasible ARRs(factor); please refer to the<br>previously defined calculation definition of this component.|
|*AO_ARR_STG2_DET|ARR Stage2 Distribution Determinants;Nomination and Allocation<br>information for an AO per ARR Zone.|

AO_AZ_CAP_SHIFTPK_TYP

<u>ARR Zone Shifting Nomination Cap for an AO (MW); Nomination Cap</u> (SHIFT_NOM) for Shifting MWs for an AO in an ARR Zone.

AO_AZ_CAP_NON_SHIFTPK_TYP

<u>ARR Zone Non-Shifting Nomination Cap for an AO (MW);</u> Nomination Cap (NON_SHIFT_NOM) for Non-Shifting MWs for an AO in an ARR Zone.

AO_AZ_ALC_SHIFTPK_TYP

<u>ARR Zone Shifting Allocation for an AO (MW); Allocation</u> (SHIFT_ALLOC) of Shifting MWs for an AO in an ARR Zone.

AO_AZ_ALC_NON_SHIFTPK_TYP <u>ARR Zone Non-Shifting Allocation for an AO (MW); Allocation</u> (NON_SHIFT_ALLOC) of Non-Shifting MWs for an AO in an ARR Zone.

- *AO_ARR_STG2_DET_ADJ <u>ARR Stage2 Distribution Determinants Adjustments; Nomination and</u> Allocation adjustments due to Retail Load Shift in an ARR Zone.

AO_AZ_CAP_RLS_DLTPK_TYP <u>ARR Zone Nomination Cap Delta (MW); the delta volume (SHIFT_NOM</u> from the AO_ARR_STG2_DET_ADJ) to be applied to the AO’s Shifting Nomination Cap (AO_AZ_CAP_SHIFT) in the ARR Zone due to Retail Load Shift.

AO_AZ_ALC_RLS_DLTPK_TYP <u>ARR Zone Allocation Delta (MW); the delta volume (SHIFT_ALLOC from</u> the AO_ARR_STG2_DET_ADJ) to be) applied to the AO’s Shifting Allocation (AO_AZ_ALC_SHIFT) in the ARR Zone due to Retail Load Shift.

### **C.12.2 Intermediate Calculations for FTR_ARR_STG2_DIST**

MISO_FEAS_ACT PK_TYP <u>Actual dollar amount of feasible ARRs for all MISO ($);</u> = Σ MISO (MISO_FEAS_TARG PK_TYP * MISO_FEAS_DISC_FCT PK_TYP )

MISO_STG2_DLS PK_TYP <u>Stage 2 dollar amount for all MISO ($);</u> = MAX ((MISO_FTR_TXN_ PK_TYP + MISO_FEAS_ACT PK_TYP), 0) AO_STG2_MW PK_TYP <u>Stage 2 MW for an AO (MW);</u> = Σ AO MAX((((AO_AZ_CAP_SHIFT PK_TYP + AO_AZ_CAP_RLS_DLT PK_TYP) + AO_AZ_CAP_NON_SHIFTPK_TYP) – ((AO_AZ_ALC_SHIFT PK_TYP + AO_AZ_ALC_RLS_DLT PK_TYP) + AO_AZ_ALC_NON_SHIFTPK_TYP)),0) *MISO_STG2_MW PK_TYP <u>Stage 2 MW for all MISO (MW); The associated determinant on the FTR</u> statement for on peak is MISO_ARR_STG2_PK_ALLOC_DENOM_VOL and for off peak is MISO_ARR_STG2_ALLOC_DENOM_VOL. = Σ MISO ((AO_AZ_CAP_SHIFT PK_TYP + AO_AZ_CAP_NON_SHIFT PK_TYP) – (AO_AZ_ALC_SHIFT PK_TYP + AO_AZ_ALC_NON_SHIFT PK_TYP)) AO_STG2_RS PK_TYP <u>Stage 2 Ratio Share for an AO (ratio).</u>

= (AO_STG2_MW PK_TYP / MISO_STG2_MW_ PK_TYP)

AO_STG2_DIST ON_PEAK <u>On Peak Stage 2 Distribution amount for an AO ($).</u> IF { [ MISO_STG2_DLS ON_PEAK > 0 ], THEN  [ -1 * (AO_STG2_RS ON PEAK  *_MISO_STG2_DLS ON_PEAK ) ] , ELSE 0 } AO_STG2_DIST OFF_PEAK <u>Off Peak Stage 2 Distribution amount for an AO ($).</u> IF { [ MISO_STG2_DLS OFF_PEAK > 0 ], THEN  [ -1 * (AO_STG2_RS OFF PEAK  * MISO_STG2_DLS OFF_PEAK) ] , ELSE 0 }

### **C.12.3 Charge Type Calculation for FTR_ARR_STG2_DIST**

^*FTR_ARR_STG2_DIST <u>ARR Stage 2 Distribution Amount for an AO ($); the result is an AO's</u> monthly total credit for Stage 2 ARRs.

= (AO_STG2_DIST ON PEAK + AO_STG2_DIST OFF PEAK)

## **D. Real-Time Charge Types**

## **D.1 Real-Time Asset Energy Amount (RT_ASSET_EN)**

The Real-Time Asset Energy Amount represents an AO's total Real-Time net energy cost (or credit) associated with its Load asset related Commercial Pricing Nodes and the withdrawal volume for DRR II assets for an Operating Day. The Real-Time Asset Energy Amount is the net energy costs for an AO from its Load assets and transactions at those assets. The hourly amounts are summed to determine a daily total. Backed out Day-Ahead Virtual Schedule energy obligations are calculated separately from this Charge Type. The hourly Real-Time Asset Energy Amount is the hourly Real-Time LMP multiplied by the summation of the following AO related items:

- 1) The Hourly Billable Metered Volume at a Commercial Pricing Node, plus

- 2) The sum of the hourly Real-Time FBT Volume, plus

- 3) The LBA Residual Load if applicable, and less

- 4) The hourly Day-Ahead Asset Energy Volume, plus

- 5) The Real-Time Carved-Out Grandfathered Transaction volume, less

- 6) The Day-Ahead Carved-Out Grandfathered Transaction volume.

Hourly Billable Meter Volume is the Real-Time actual meter volume reported by the MP's Meter Data Management Agent (MDMA). In the absence of submitted MDMA Real-Time metered volume for a Load Zone, MISO estimates the volume.

Each LBA has a single AO designated as the LBA Residual Load owner. The LBA Residual Load Owner is assigned the unaccounted for energy (the residual of generation (including SATOA) plus actual schedule interchange, less Load, less MISO State Estimator losses plus DRR adjusted volumes) for each and every hour. The Residual Load can be either positive or negative and is added into the AO's billable meter volume at one of its Commercial Pricing Nodes.

FBTs may be scheduled between most Commercial Pricing Nodes. The MP entering FBT with MISO determines whether the transaction is for the Day-Ahead or Real-Time Energy and Operating Reserve Market along with the Source, Sink and Delivery Point. When the seller of an FBT has the source defined at a Commercial Pricing Node where it owns an asset, the energy volume for the transaction is settled in this Charge Type.

When the buyer of an FBT has the sink defined at a Commercial Pricing Node where it owns an asset, the energy volume for the transaction is settled in this Charge Type.

There are two types of Real-Time FBTs:

- IBS - Refers to the standard FBTs.

- PSEUDO - Refers to FBTs related to pseudo-tied Load and generation.

IBS FBTs can exist between any two AOs at any of the following Commercial Pricing Nodes types: Hubs (HUB), Interface (INT), Generation (GND), Load Zone (LZN), DRR and Aggregate Generation (FXD).

Pseudo FBTs are unique transactions specifically used with generation and Load within MISO that is pseudo-tied to an external Balancing Authority’s Interface Commercial Pricing Node. Pseudo-tied generation and Load is not settled in MISO, but the energy volume is subject to congestion and loss charges between the sink and the source. The pseudo-tied asset is dynamically scheduled by DART. Each hour DART integrates the asset's metered volume into hourly values and then provides the volume to Market Settlements as a pseudo FBT for settlement. Only MISO can establish and schedule pseudo-tie FBTs.

Carved-Out GFA Transactions at a Commercial Pricing Node where the AO owns an Asset is settled in this Charge Type. These are special qualified transactions that permit an AO to schedule energy in either the Day-Ahead and Real-Time Markets, or just the Real-Time Market where they may be modified by responsible parties. All Day-Ahead Carved-Out GFA Transactions flow to the Real Time Market. The Real-Time CarvedOut GFA Transactions are settled only after subtracting out any Day-Ahead volume for the same transaction.

Load zone with fully or partially forced off Loads as a result of an FOA event is eligible for a settlement adjustment. The adjustment is the real-time deviation volume attributed to the event, multiplied by the difference between Real-Time Ex-Post LMP and DayAhead Ex-Post LMP. The adjustment volume excludes Directed Shedding of Load, LMR and EDR Deployment. This adjustment is added to the Real-Time Asset Energy Amount.

The Real-Time Asset Energy Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

### **D.1.1 Calculation Inputs for RT_ASSET_EN**

*CA_LOSS

<u>Hourly Modeled BA Losses Volume (MWh); losses estimated inside each</u> LBA as measured by the State Estimator. LBA Losses will display on the Real-Time Market Settlement statement for the AO that is the Residual Load Holder.

*DA_GFACOBuyer

<u>Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO is the buyer and owns an Asset at the Commercial Pricing Node (MWh);</u> a transaction related to a contract that has been specifically classified as a Grandfathered Carved-Out Transaction. The buyer is defined as the AO that receives the transaction volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value. If the AO is both the buyer and seller, the transaction will be listed once for each end of the transaction.

- *DA_GFACOSeller

<u>Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO is the seller and owns an Asset at the Commercial Pricing Node (MWh);</u> a transaction related to a contract that has been specifically classified as a Grandfathered Carved-Out Transaction. The seller is defined as the AO that provides the transaction volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. If the AO is both the buyer and seller, the transaction will be listed once for each end of the transaction.

*DA_LMP_EN

<u>Hourly Day-Ahead LMP ($/MWh); at a Commercial Pricing Node. The</u> Day-Ahead Energy and Operating Reserve Market clearing price for Energy at a given Commercial Pricing Node in the Transmission Provider Region, which is equivalent to the marginal cost of serving demand at the Commercial Pricing Node. The Day-Ahead LMP includes the Marginal Congestion Component (MCC) and the Marginal Losses Component (MLC).

- *DA_SCHD

<u>Hourly Day-Ahead Asset Schedule Volume (MWh); the Day-Ahead Asset</u> Schedule Volume is the market cleared offered generation, bid Load or offered DRR schedule by asset. A positive schedule represents a Load

||obligation and a negative schedule represents a supply obligation. There<br>can be only a single schedule per asset.|
|---|---|
|*DRR_ADJ_MTR|Demand Response Resource MW Reduction Volume(MWh); These<br>values are derived from submitted Meter Data provided by the Asset<br>Owner of a Demand Response Resource.|
|EDR_VOL|Hourly Load Reduction Volume from an Emergency Demand Response<br>Resource (MWh); for an AO at Load Commercial Pricing Node. This<br>value represents the Load Reduction volume from aEmergency Demand<br>Response Resourceduring an FOA Event.|
|*EXEDRR|Hourly Excessive Resource Energy Volume for a Demand Response<br>Resource(MWh); for an AO at a Commercial Pricing Node. This value<br>represents the energy output of a Resource beyond the Excessive<br>Energy threshold.|
|*FOA_FL|Hourly Forced-Off Asset Flag(flag); for a Commercial Pricing Node.  The<br>flag is set to ‘Y’ when an FOA Event is declared and the resource is<br>located in the FOA Event area and is eligible per Schedule 54.|
|FOA_LOAD_SHED|Hourly MISO Directed Load Shed (MWh); for an AO at Load Commercial<br>Pricing Node. This value represents the MISO directed Load Shed<br>volume during an FOA Event.|
|LMR_VOL|Hourly Load Reduction Volume from a Load Modifying Resource(MWh);<br>for an AO at Load Commercial Pricing Node. This value represents the<br>Load Reduction volume from a Load Modifying Resouce during an FOA<br>Event.|
|*NAI|Hourly Net Actual Interchange (NAI) Volume(MWh); the summed,<br>measured unilateral interchange of an LBA. These values are provided<br>by the LBA operator to MISO. NAI for an LBA will display on the Real-<br>Time Market Settlement statement for the AO that is the Residual Load<br>Holder.|
|*NBPT|Hourly Modeled Net Benefit Price Threshold ($); a market wide price<br>threshold modeled to represent the Hourly LMP price in which Demand<br>Response Resources become beneficial to the Market.|

|*RT_ACT_MTR|Hourly Real-Time Metered Actual Volume(MWh); metered volume may<br>be actual or estimated provided by the MDMA.|
|---|---|
|*RT_ALT_MTR|Hourly Real-Time Metered Alternate Volume(MWh); MISO estimated<br>energy volume at an asset Commercial Pricing Node.|
|*RT_BLL_MTRDRRI|Real-Time Metered Billable Volume at a DRR I Commercial Pricing Node<br>(MWh); billable asset volume. The injection volumes determined for a<br>DRR I unit for a given operating day based on Calculated Baseline data<br>in the Demand Response Tool.|
|*RT_FINBuyer|Hourly Real-Time (non-pseudo) FBT Volume at a Commercial Pricing<br>Node where the AO is the Transaction Buyer(MWh); only transactions at<br>sink Commercial Pricing Nodes where the buyer owns the asset are<br>settled in this charge type. The Buyer is defined as the AO that receives<br>the FBT volume at the sink Commercial Pricing Node. The transaction<br>volume is always presented as a positive value.|
|*RT_FINSeller|Hourly Real-Time (non-pseudo) FBT Volume at a Commercial Pricing<br>Node where the AO is the Transaction Seller(MWh); only transactions at<br>source Commercial Pricing Nodes where the seller owns the asset are<br>settled in this charge type. The Seller is defined as the AO that supplies<br>the FBT volume at the source Commercial Pricing Node. The transaction<br>volume is always presented as a positive value.|
|*RT_GFACOBuyer|Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is<br>the buyer and owns an Asset at the Commercial Pricing Node(MWh); a<br>transaction related to a contract that has been specifically classified as a<br>Grandfathered Carved-Out Transaction. Each Day-Ahead Carved-Out<br>GFA Transaction must have a corresponding Real-Time Carved-Out<br>GFA Transaction, but a Real-Time Carved-Out Grandfathered<br>Transaction does not need to have a corresponding Day-Ahead<br>Transaction. The buyer is defined as the AO that receives the transaction<br>volume at the sink Commercial Pricing Node. The transaction volume is<br>always presented as a positive value. If the AO is both the buyer and<br>seller, the transaction will be listed once for each end of the transaction.|

*RT_GFACOSeller <u>Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is the seller and owns an Asset at the Commercial Pricing Node (MWh); a</u> transaction related to a contract that has been specifically classified as a Grandfathered Carved-Out Transaction. Each Day-Ahead Carved-Out GFA Transaction must have a corresponding Real-Time Carved-Out GFA Transaction, but a Real-Time Carved-Out Grandfathered Transaction does not need to have a corresponding Day-Ahead Transaction. The seller is defined as the AO that provides the transaction volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. If the AO is both the buyer and seller, the transaction will be listed once for each end of the transaction. *RT_LMP_EN <u>Hourly Real-Time LMP ($/MWh); at a Commercial Pricing Node. The</u> Real-Time Energy and Operating Reserve Market clearing price for Energy at a given Commercial Pricing Node in the Transmission Provider Region, which is equivalent to the marginal cost of serving demand at the Commercial Pricing Node. The Real-Time Locational Margin Price includes the MCC and the MLC.

### **D.1.2 Intermediate Calculations for RT_ASSET_EN**

IF The “IF” logical statement is a conditional test and returns one value if a condition you specify evaluates to TRUE and another value if it evaluates to FALSE. { An example of the IF ( logical_test, THEN value_if_true, ELSE value_if_false) }

BA_BLL_MTR <u>The Real-Time BA Meter Asset Volume Total (MWh); the value is used</u> in calculating the Residual Load for an LBA. SATOA volumes are included in this calculation. = ΣBA-ASSETS [ IF (   RT_ACT_MTR   is   Null ,  THEN   RT_ALT_MTR , ELSE   RT_ACT_MTR  )  ] BA_DRR_ADJ_MTR <u>The Real-Time BA DRR ADJ Volume Total (MWh); the value is used in</u> calculating the Residual Load for an LBA. This value comprises DRR I DRR adjustment volumes only. = ΣBA-ASSETS DRR_ADJ_MTR FOA_LOAD_RED <u>The Hourly Reduction of Load at a Load CPNode during an FOA Event</u> (MWh); the value represents Load reduction at a Load CPNode in

response to MISO directed Shedding of Loads, Deployed Load Modifying Resources, and Emergency Demand Response Resources = IF FOA_FL = Y

THEN  ΣCN ( FOA_LOAD_SHED + LMR_VOL + EDR_VOL) ELSE 0

*RT_ADJ_MTR <u>Hourly Real-Time Residual Load Volume (MWh); Residual Load due to</u> unaccounted for energy in an LBA. There is only a single Residual Load meter adjustment per LBA and it is assigned to only one AO Commercial Pricing Node. For all other Commercial Pricing Nodes, this

RT_ADJ_MTR is zero. The adjustment volume is the negative equivalent of summing all the meter volumes in an LBAA, and adding to it the NAI, and total LBA Losses volume.

= (   BA_BLL_MTR +   NAI +   CA_LOSS +  BA_DRR_ADJ_MTR   )   * ( -1 )

*RT_BLL_MTR

<u>Real-Time Metered Billable Volume (MWh); billable asset volume at a</u> Load Zone or DRRII Commercial Pricing Node. When meter data has been submitted by an MDMA, then the actual submitted volume is used for settlements, otherwise alternate volume calculated by the State Estimator is used.

= IF (   RT_ACT_MTR   is   Null ,   THEN   RT_ALT_MTR ,   ELSE RT_ACT_MTR   ) + RT_ADJ_MTR

RT_FIN_NET <u>Hourly Real-Time Net FBT Load Obligation (MWh); for an AO at a Load</u> Commercial Pricing Node; This volume represents any excess of FBT energy sold (and sourcing) less energy purchased (and sinking) at a Load Asset,

= ΣSchedule ( RT_FINSeller )   +   ΣSchedule [   ( -1 )   *   RT_FINBuyer   ] RT_GFACO_NET <u>Hourly Real-Time Net Carved-Out Grandfathered Transactions (MWh);</u> for an AO at a Load Commercial Pricing Node. = ΣSchedule [   ( RT_GFACOSeller )   -   ( DA_GFACOSeller )   ]   - ΣSchedule [   ( RT_GFACOBuyer )   -   ( DA_GFACOBuyer )   ] RT_ASSET_VOL <u>Hourly Real-Time Asset Energy Volume (MWh); for an AO. This</u> calculation is only performed for Commercial Pricing Nodes where the AO has a Load asset or a DRR II asset (for the withdrawal volume).. The result represents the AO's total hourly net Real-Time energy volume at each of its Load Assets. = RT_BLL_MTR   -   DA_SCHD   +   RT_FIN_NET  +   RT_GFACO_NET *FOA_LOAD_VOL <u>Hourly Forced-Off Asset Load Volume (MWh); for an AO with Load</u> CPNode with fully or partially forced off Loads.  This value represents Load reduction below a Load asses’s Day Ahead Schedule as a result of an FOA event, excluding MISO directed Load Reduction actions take during Emergency Event Procedures. = IF FOA_FL = Y THEN IF RT_ASSET_VOL < 0 THEN MIN ( RT_ASSET_VOL + FOA_LOAD_RED , 0) ELSE 0

ELSE 0

*FOA_LOAD_ADJ <u>Hourly Forced-Off Asset Adjustment Amount ($); for an AO with Load</u> CPNode with fully or partially forced off Loads. = FOA_LOAD_VOL * (RT_LMP – DA_LMP) * -1

### **D.1.3 Charge Type Calculation for RT_ASSET_EN**

*^RT_ASSET_EN_HR

<u>Hourly Real-Time Asset Energy Amount ($); for an AO. This calculation</u> is only performed for Commercial Pricing Nodes where the AO has a Load asset or DRR II. The result represents the AO's total hourly charge or credit for all its Load assets. The formula result is per Hour and is rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement. = ΣCN ( (   RT_ASSET_VOL   *   RT_LMP_EN   ) + FOA_LOAD_ADJ )

- *RT_ASSET_EN

<u>Real-Time Asset Energy Amount ($); for all AO related asset Commercial</u> Pricing Nodes. The formula result is displayed in dollars ($).

= ΣH ( RT_ASSET_EN_HR )

## **D.2 Real-Time Distribution of Losses Amount (RT_LOSS_DIST)**

Real-Time Distribution of Losses Amount is the charge type that distributes surplus collected losses to Load Zone AOs. This charge type is calculated hourly. The charge type has three main calculation routines: 1) the determination of the Marginal Losses Surplus to be distributed, 2) the allocation of the surplus into loss pools, and 3) the distribution of the loss pools to each AO within each loss pool.

On an hourly basis, MISO calculates the Marginal Loss Surplus as the sum of:

- The total Real-Time Over-Collected Losses, plus

- The total Day-Ahead Losses Rebate on GFAOBs FBTs Amount, plus

- The total Day-Ahead Losses Rebate on Carved-Out GFAs Charge Type Amount, plus

- The total Real-Time Losses Rebate on Carved-Out GFAs Charge Type Amount.

Real-Time Over-Collected Losses is a dollar value calculated by the DART every 5 minutes as the Real-Time Market is cleared and is aggregated to an hourly value. For additional information on Real-Time Over-Collected Losses, please refer to the Market Settlements BPM.

MISO regional transmission authority area is divided into Loss Pools. A Loss Pool is defined as a collection of LBAs for the purpose of distributing Marginal Losses Surplus. The relationships between LBAs and Loss Pools may vary over time and are maintained historically by Operating Days.

The total Marginal Losses Surplus is distributed among LBAAs based upon a loss (cost) distribution factor. This weighted distribution factor is determined for each Loss Pool by the estimated cost of Marginal Losses in the pool and by the average marginal cost of losses of any imported energy. Estimated Marginal Losses can either be positive or negative based upon the reference Bus that set the MLC for the Hour.

Within each Loss Pool, the hourly total Marginal Losses Surplus is distributed based upon Load consumed within the Loss Pool. All Load supplied by GFAOB FBTs and

Carved-Out GFA Transactions are excluded from surplus loss distributions since their losses are rebated in other Charge Types.

The Real-Time Loss Distribution Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

### **D.2.1 Calculation Inputs for RT_LOSS_DIST**

NAI <u>Hourly Net Actual Interchange Volume for a LBA (MWh).</u>

*RT_GFACOSeller <u>Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is the seller and owns an Asset at the Commercial Pricing Node (MWh); a</u> transaction related to a contract that has been specifically classified as a Grandfathered Carved-Out Transaction. The seller is defined as the AO that provides the transaction volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. If the AO is both the buyer and seller, the transaction will be listed once for each end of the transaction.

*RT_GFACOBuyer <u>Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is the buyer and owns an Asset at the Commercial Pricing Node (MWh); a</u> transaction related to a contract that has been specifically classified as a Grandfathered Carved-Out Transaction. The buyer is defined as the AO that receives the transaction volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value. If the AO is both the buyer and seller, the transaction will be listed once for each end of the transaction. RT_LMP_LS <u>Hourly Real-Time Loss Component of LMP at a Commercial Pricing Node ($/MWh)</u> RT_OCL <u>Hourly Real-Time Over-Collected Losses ($); a total MISO wide</u> calculated over-collected losses dollar value calculated in DART. LRS_XMPT <u>Nodal Exemption of Withdrawal from Load Ration Share (flag); a “Y”</u> value indicates that withdrawal at the Commercial Pricing Node is not included in an AO’s Load Ratio Share for the Operating Day.

### **D.2.2 Intermediate Calculations for RT_LOSS_DIST**

### **D.2.2.1 Intermediate Calculations for Loss Surplus Portion of RT_LOSS_DIST**

DA_GFAOB_RBT_LS_HR

<u>Hourly Day-Ahead Losses Rebate on GFAOB FBTs ($); the sum of all</u> the loss charges and credits that an AO was assessed for GFAOB FBTs in Day-Ahead FBT Loss Amount and calculates the AO's hourly rebate amount. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement. Please refer to the previously defined calculation definition of this component.

*MISO_GFAOB_LS_RBT <u>Hourly MISO total Day-Ahead Losses Rebate on GFAOB FBTs ($); the</u> result is the sum of all AO hourly rebates. = ΣMISO ( DA_GFAOB_RBT_LS_HR )

DA_GFACO_RBT_LS_HR

<u>Hourly Day-Ahead Losses Rebate on Carved-Out GFA Transaction</u>

<u>Amounts ($); this calculation is performed for Commercial Pricing Nodes</u> where the AO has Day-Ahead Carved-Out GFA Transactions. The result represents the AO's total hourly losses rebate of charges and credits that were assessed in the Day-Ahead Asset Energy Amount and Day-Ahead Non-Asset Energy Amount charge types related to Day-Ahead CarvedOut GFA Transactions. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement. Please refer to the previously defined calculation definition of this component.

MISO_DA_GFACO_RBT_LS_HR

<u>Hourly MISO total Day-Ahead Losses Rebate on Carved-Out GFA Transactions ($); the result is the sum of all AO hourly rebates.</u> = ΣMISO ( DA_GFACO_RBT_LS_HR )

RT_GFACO_RBT_LS_HR

<u>Hourly Real-Time Losses Rebate on Carved-Out GFA Transaction Amounts ($); this calculation is performed for Commercial Pricing Nodes</u> where the AO has Real-Time Carved-Out GFA Transactions. The result represents the AO's total hourly losses rebate of charges and credits that were assessed in the Real-Time Asset Energy Amount and Real-Time Non-Asset Energy Amount charge types related to Real-Time CarvedOut GFA Transactions. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement. Please refer to the previously defined calculation definition of this component.

MISO_RT_GFACO_RBT_LS_HR <u>Hourly MISO total Real-Time Losses Rebate on Carved-Out GFA Transactions ($); the result is the sum of all AO hourly rebates.</u> = ΣMISO ( RT_GFACO_RBT_LS_HR ) *MISO_GFACO_LS_RBT <u>MISO Total of Loss Rebates on Carved-Out GFAs ($); total Day-Ahead</u> and Real-Time Hourly MISO GFA Losses Rebate on Carved-Out GFA Transactions. The result is the sum of all AO hourly rebates. = MISO_DA_GFACO_RBT_LS_HR   + MISO_RT_GFACO_RBT_LS_HR *^MISO_LOSS_SURPLUS <u>Hourly MISO Loss Surplus Amount ($); the total hourly loss dollars</u> available for distribution. This value is rounded to the nearest cent. = (RT_OCL   +   MISO_GFAOB_LS_RBT   +   MISO_GFACO_LS_RBT) *   ( -1)

### **D.2.2.2 Intermediate Calculations for Loss Pool to Total MISO Portion of RT_LOSS_DIST**

RT_BLL_MTR <u>Real-Time Metered Billable Volume at a Commercial Pricing Node</u> (MWh); billable asset volume. When generation, Load, or DRR meter data has been submitted by an MDMA, then the actual submitted volume is used for settlements; otherwise alternate volume calculated by the State Estimator is used. Please refer to the previously defined calculation definition of this component.

DA_GFAOBBuyer <u>Hourly Day-Ahead Valid GFAOB Transaction Volume (MWh); at a</u> Commercial Pricing Node where the AO is the Transaction Buyer. The equation represents a single validated transaction at a single Commercial Pricing Node. This equation is performed for each AO GFAOB Transaction where the AO is the transaction buyer. Please refer to the previously defined calculation definition of this component.

DA_GFAOB_BUYER_TOT <u>Hourly Total Day-Ahead Valid Option B Buying GFA Transaction Volume for an asset (MWh); this calculation is performed only at asset</u> Commercial Pricing Nodes and represents the total buying GFAOB Transaction Volume for the asset.

= ΣAsset [ IF ( DA_GFAOBBuyer   =  Asset Commercial Pricing Node   ) , THEN  DA_GFAOB Buyer ,  ELSE  0  ]

DA_GFAOBSeller <u>Hourly Day-Ahead Valid GFAOB Transaction Volume (MWh); at a</u> Commercial Pricing Node where the AO is the Transaction Seller. The equation represents a single validated transaction at a single Commercial Pricing Node. This equation is performed for each AO GFAOB Transaction where the AO is the transaction seller. Please refer to the previously defined calculation definition of this component. DA_GFAOB_SELLER_TOT <u>Hourly Total Day-Ahead Validated Selling GFAOB Transaction Volume for an asset (MWh); this calculation is performed only at asset</u> Commercial Pricing Nodes and represents the total selling GFAOB Transaction Volume for the Asset. = ΣAsset [ IF (  DA_GFAOBSeller   =  Asset Commercial Pricing Node  ) , THEN  DA_GFAOBSeller ,  ELSE   0   ] RT_GFACO_BUYER_TOT <u>Hourly Total Buying Real-Time Carved-Out GFA Transaction Volume for an asset (MWh); this calculation is performed only at asset Commercial</u> Pricing Nodes and represents the total buying Carved-Out GFA Transaction Volume for the asset. = ΣAsset ( RT_GFACOBuyer ) RT_GFACO_SELLER_TOT <u>Hourly Total Selling Real-Time Carved-Out GFA Transaction Volume for an asset (MWh); this calculation is performed only at asset Commercial</u> Pricing Nodes and represents the total Selling Carved-Out GFA Transaction Volume for the asset. = ΣAsset ( RT_GFACOSeller ) N_GFA_ARC <u>Hourly Real-Time Billable Schedule less GFA Transaction Volume and Real-Time ARC Adjustment (MWh); the Real-Time Billable asset volume</u> is adjusted for the impact of GFAs and demand reduction from Demand Response Resources to prevent those transactions from influencing the disbursement of excess losses. For generation and DRRs, the impact of GFA Transactions lowers the total injection volume. For Load Zone Resources, the impact of GFA Transactions lowers the total withdrawal volume. An asset can only be supplying GFA transactions, or be supplied by GFA transactions at one time, not both simultaneously. The following calculation is performed at Commercial Pricing Nodes where there is an asset. = [  IF {   (   RT_BLL_MTR   <   0   ) , THEN [   MIN (   0 , RT_BLL_MTR  +   DA_GFAOB_SELLER_TOT   - RT_GFACO_SELLER_TOT)   ] ,

ELSE [   MAX (   0 , RT_BLL_MTR   -   DA_GFAOB_BUYER_TOT   + RT_GFACO_BUYER_TOT   )   ]   ]  * IF { LRS_XMPT=”Y”, THEN 0, ELSE 1 } WDR_MTR <u>Hourly Withdrawal Meter Volume for an Asset at a Commercial Pricing Node (MWh); this step separates out load volume from all reported meter</u> volume. External Bilateral Schedules, Internal Bilateral Schedules, and Virtual Schedules are not metered Asset volume and as such are not included in this variable. = MAX ( 0, N_GFA_ARC ) LP_WDR_MTR <u>Total Hourly Withdrawal Meter Volume for all assets in a Loss Pool</u> (MWh); this step sums all load volumes within a single Loss Pool. = LP ( WDR_MTR ) INJ_MTR <u>Hourly Injection Meter Volume for an asset at a Commercial Pricing Node (MWh); this step separates out generation and DRR volume from</u> all reported meter volume. External Bilateral Schedules, Internal Bilateral Schedules, and Virtual Schedules are not metered assets and as such are not included in this variable. = MIN ( 0, N_GFA_ARC )   *   ( -1) LP_INJ_MTR <u>Total Hourly Injection Meter Volume for all assets in a Loss Pool (MWh);</u> net of validated GFA volume. = LP ( INJ_MTR ) MISO_INJ_MTR <u>Total Hourly Injection Meter Volume for all assets in MISO (MWh); this</u> step sums all generation volumes within MISO net of validated GFA volume. = MISO ( INJ_MTR )

SCLD_GEN <u>Hourly Scaled Generation Volume for an asset (MWh); this value</u> represents the amount of energy injection from each generation asset that is assumed to supply the Load within a Loss Pool. = IF {   LP_INJ_MTR = 0,    0 ,   INJ_MTR * MIN [   1,   ( LP_WDR_MTR / LP_INJ_MTR )   ]   }

MISO_SCLD_GEN <u>Total Hourly Scaled Generation Volume for all assets in MISO (MWh);</u> this value represents the sum of all Hourly Scheduled Generation Volumes for all assets in MISO. = MISO ( SCLD_GEN ) IMPORT_GEN <u>Hourly Energy Import Volume by asset (MWh); this variable represents</u> the amount of Load or generation volume by asset that is used for determining the total Loss Pool Import Generation. It is assumed that for each asset that either WDR_MTR or SCLD_GEN is zero (both can be zero). =  WDR_MTR - SCLD_GEN LP_IMPORT_GEN <u>Total Hourly Energy Import Volume for a Loss Pool (MWh); this variable</u> represents the amount of generation that must flow from other Loss Pools and/or from Interchange Schedules to make up for the lack of generation in this Loss Pool. For a Loss Pool that has more generation than Load, this value is zero. = LP ( IMPORT_GEN ) MISO_IMPORT_GEN <u>Total Hourly Energy Import Volume for all Loss Pools in MISO (MWh).</u> = MISO ( IMPORT_GEN ) MISO_RT_IMPORT_VOL <u>Total Net Hourly Real-Time Import Volume for MISO (MWh); this</u> equation captures the net energy import volume for the entire MISO. = MIN [   0 ,   MISO ( NAI )   ] EXP_GEN <u>Hourly Energy Export Volume by asset (MWh); this variable represents</u> the amount of excess generation from the asset that is assumed to supply Load in other Loss Pools where they are generation short, but does not account for generation being used for External Bilateral Schedule exports. For a Loss Pool that has less generation than Load, this value is zero. =   ( INJ_MTR - SCLD_GEN )   * [ MISO_IMPORT_GEN  /   (  MISO_INJ_MTR  -   MISO_SCLD_GEN   - MISO_RT_IMPORT_VOL )  ] MISO_EG_MLC <u>Total Hourly MISO Excess Generation MLC from all assets ($); the</u> Excess Generation at each asset is multiplied by the Real-Time Locational MLC of LMP at the Commercial Pricing Node associated with the asset.

||=MISO(   EXP_GEN   *   RT_LMP_LS   )|
|---|---|
|INT_MLC|Hourly Average MLC of all MISO Interface Commercial Pricing Nodes<br>($/MWh); this value is used as an average cost for importing megawatts<br>into MISO.<br>= AVG {   IF [   ( Commercial Pricing Node is an Interface Node Type ) ,<br>THEN   RT_LMP_LSInterface Commercial Pricing Nodes,   ELSE   0   ]   }|
|EG_MLC_EXT|Total Hourly Excess Generation MLC from PBTs($); the net contribution<br>to Excess Generation from all External Bilateral Schedules is calculated<br>to<br>=  MISO_RT_IMPORT_VOL*INT_MLC|
|IMPORT_LOSS_FCT|Hourly Import Loss Factor by Loss Pool($); this value is calculated by<br>Loss Pool and it is the MLC cost of excess generation and net<br>Interchange Schedules to serve a generation deficient Loss Pools. This<br>value is only calculated for Loss Pools and is not calculated for serving<br>Interchange Schedule exports.<br>= (   MISO_EG_MLC   +   EG_MLC_EXT   )   *  (   LP_IMPORT_GEN /<br>MISO_IMPORT_GEN   )|
|MLC_ASSET|Hourly Asset Loss Factor by asset($); this value is the calculated<br>weighted cost of MLC by asset. For Loads it is the entire Load multiplied<br>by the MLC; for generation and DRRs it is the only portion of the metered<br>volume that is assumed to serve Load in the loss pool multiplied by the<br>MLC. The dollar impact of all generation and DRR volume that is not<br>used in a Loss Pool to serve its own Loss Pool load is calculated in the<br>Hourly Import Loss Factor value. This equation calculates a value for<br>every Commercial Pricing Node that has an asset. Since a Commercial<br>Pricing Node cannot have both Load and generation, at least either the<br>Load or Scaled Generation value for each asset is zero.<br>= (   SCLD_GEN   -    WDR_MTR   )   *   RT_LMP_LS|
|LP_LOSS_MLC|Hourly Loss Pool MLC($); this value represents the aggregated cost of<br>losses in a Loss Pool netted against generation and DRR volume costs<br>used to serve the Load. This formula represents the sum of all Hourly<br>Asset Loss Factors within a Loss Pool plus the Hourly Import Loss<br>Factor for the same Loss Pool. Since this value is only used to determine<br>how Loss Distribution Surplus dollars are distributed, the formula result is<br>capped at zero to prevent one Loss Pool from having to pay additional<br>Loss Distribution Surplus to another.|

=  MIN {   [   LP ( MLC_ASSET  )   +   IMPORT_LOSS_FCT   ] ,   0   }

MISO_LOSS_MLC <u>Total Hourly Asset MLC for all MISO ($); this value represents the</u> aggregated cost of losses in all of MISO. = MISO ( LP_LOSS_MLC )

*^LP_FCT <u>Loss Pool to MISO Losses Distribution Factor at Loss Pool (Factor); the</u> resultant value in comparing it to the total of all Loss Pools is used to determine how much Loss Distribution Surplus each Loss Pool gets. = (   LP_LOSS_MLC   /   MISO_LOSS_MLC   )

### **D.2.2.3 Intermediate Calculations for Asset Load Ratio Share Portion of RT_LOSS_DIST**

*^LP_LRS_FCT <u>Hourly Real-Time Distribution Factor for an Asset in a Loss Pool (factor);</u> this factor is rounded to eight decimal places. = (   WDR_MTR   /   LP_WDR_MTR   )

### **D.2.3 Charge Type Calculation for RT_LOSS_DIST**

*^RT_LOSS_DIST_HR <u>Hourly Real-Time Distribution of Losses Amount for an AO ($); the</u> formula result is rounded to the cent by Hour. The Distribution of Losses Amount for an AO is equal to the total dollars available by Hour multiplied by the Loss Pool Factor multiplied by the AO's LRS for each asset. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

= Assets (   MISO_LOSS_SURPLUS   *   LP_FCT   *   LP_LRS_FCT   )

*RT_LOSS_DIST <u>Daily Real-Time Distribution of Losses Amount for an AO ($); is the sum</u> of all hours of an Operating Day. =  ( RT_LOSS_DIST_HR )

## **D.3 Real-Time Financial Schedule Congestion Amount (RT_FIN_CG)**

The Real-Time FBT Congestion Amount represents an AO's total Real-Time FBT congestion costs and Carved-Out GFA Transaction congestion costs for an Operating Day. The Real-Time FBT Congestion Amount is calculated hourly for each buyer and seller of an FBT with the charge amount summed by AO into a daily total. This Charge Type consists of the sum of:

- FBT volume multiplied by the difference between two Commercial Pricing Nodes congestion components (sink minus delivery point for buyers and Delivery Point minus source for sellers), plus

- The net transaction volume of Real-Time Carved-Out GFA less Day-Ahead Carved-Out GFA Transaction volume, multiplied by the difference between two Commercial Pricing Nodes congestion components (sink minus Delivery Point for buyers and Delivery Point minus source for sellers)

Real-Time FBTs and Carved-Out GFA Transactions can exist between any AO and most Commercial Pricing Nodes. Each Transaction has the following elements defined:

- Energy source Commercial Pricing Node

- Energy sink Commercial Pricing Node

- Delivery Point

- Buying AO

- Selling AO

- Energy volume in megawatts

- Date including hours that it is applicable

For FBTs, the concept of a Delivery Point is incorporated to provide the parties to the transaction a location other than the source or sink where responsibility for congestion is transferred from seller to buyer. The Delivery Point can be any Commercial Pricing Node, including either the energy source or sink Commercial Pricing Node.

- The Real-Time FBT seller is responsible for the congestion charge difference between the Delivery Point and the source Commercial Pricing Node. When the Delivery Point is defined as the sink Commercial Pricing Node, the seller is responsible for the congestion between the Commercial Pricing Nodes.

- The Real-Time FBT buyer is responsible for the congestion charge difference between the sink and Delivery Point Commercial Pricing Node. When the Delivery Point is defined as the source Commercial Pricing Node, the buyer is responsible for the congestion between the Commercial Pricing Nodes.

For Carved-Out GFA Transactions, the Delivery Point is always the source Commercial Pricing Node and as such the transaction buyer is responsible for the congestion charge difference between the sink and source Commercial Pricing Nodes.

There are two types of Real-Time FBTs:

- IBS - Refers to the standard FBTs.

- PSEUDO - Refers to FBTs related to pseudo-tied Load and generation.

IBS FBTs can exist between any two AOs at any of the following Commercial Pricing Nodes types: Hubs (HUB), Interface (INT), Generation (GND), Load Zone (LZN), DRR and Aggregate Generation (FXD).

Pseudo FBTs are unique transactions specifically used with generation and Load within MISO that is pseudo-tied to an external Balancing Authority’s Interface Commercial Pricing Node. Pseudo-tied generation and Load are not settled in MISO, but the energy volume is subject to congestion and loss charges between the sink and Delivery Point, and between the Delivery Point and the source. The pseudo-tied asset is dynamically scheduled by DART. Each hour DART integrates the asset's metered volume into hourly values and then provides the volume to Market Settlements as a pseudo FBT for settlement. Only MISO can establish and schedule pseudo FBTs.

The Real-Time FBT Congestion Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

### **D.3.1 Calculation Inputs for RT_FIN_CG**

*RT_FINBuyer <u>Hourly Real-Time (non-pseudo) FBT Volume where the AO is the Transaction Buyer (MWh); the Buyer is defined as the AO that receives</u> the FBT volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value.

*RT_FINSeller <u>Hourly Real-Time (non-pseudo) FBT Volume where the AO is the Transaction Seller (MWh); the Seller is defined as the AO that supplies</u> the FBT volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value.

*RT_FINPseudo_Buyer <u>Hourly Real-Time (pseudo) FBT Volume where the AO is the Transaction Buyer (MWh); the Buyer is defined as the AO that receives</u> the FBT volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value.

*RT_FINPseudo_Seller

<u>Hourly Real-Time (pseudo) FBT Volume where the AO is the Transaction Seller (MWh); the Seller is defined as the AO that supplies</u> the FBT volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value.

- *DA_GFACOBuyer

<u>Hourly Day-Ahead Carved-Out GFA Transaction Volume at the Commercial Pricing Node (MWh); a transaction related to a contract that</u> has been specifically classified as a Grandfathered Carved-Out Transaction. The buyer is defined as the AO that receives the transaction volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value. If the AO is both the buyer and seller, the FBT will be listed for each end of the transaction.

*DA_GFACOSeller <u>Hourly Day-Ahead Carved-Out GFA Transaction Volume at the Commercial Pricing Node (MWh); a transaction related to a contract that</u> has been specifically classified as a Grandfathered Carved-Out Transaction. The seller is defined as the AO that provides the transaction volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. If the AO is both the buyer and seller, the FBT will be listed for each end of the transaction.

*RT_GFACOBuyer

<u>Hourly Real-Time Carved-Out GFA Transaction Volume at the Commercial Pricing Node (MWh); a transaction related to a contract that</u> has been specifically classified as a Grandfathered Carved-Out

Transaction. All Day-Ahead Carved-Out GFA Transaction must have a corresponding Real-Time Carved-Out GFA Transaction, but a Real-Time Carved-Out Grandfathered Transaction does not need to have a corresponding Day-Ahead Transaction. The buyer is defined as the AO that receives the transaction volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value. If the AO is both the buyer and seller, the transaction will be listed once for each end of the transaction. *RT_GFACOSeller <u>Hourly Real-Time Carved-Out GFA Transaction Volume at the Commercial Pricing Node (MWh); a transaction related to a contract that</u> has been specifically classified as a Grandfathered Carved-Out Transaction. Each Day-Ahead Carved-Out GFA Transaction must have a corresponding Real-Time Carved-Out GFA Transaction, but a Real-Time Carved-Out Grandfathered Transaction does not need to have a corresponding Day-Ahead Transaction. The seller is defined as the AO that provides the transaction volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. If the AO is both the buyer and seller, the transaction will be listed once for each end of the transaction. *RT_LMP_CGDP <u>Hourly Real-Time Congestion Component of LMP at Delivery Point Commercial Pricing Node ($/MWh).</u> *RT_LMP_CGSI <u>Hourly Real-Time Congestion Component of LMP at Sink Commercial Pricing Node ($/MWh).</u> *RT_LMP_CGSO <u>Hourly Real-Time Congestion Component of LMP at Source Commercial Pricing Node ($/MWh).</u>

### **D.3.2 Intermediate Calculations for RT_FIN_CG**

RT_FIN_BUY_CG <u>Hourly Total Real-Time Buyer (non-pseudo) FBT Congestion Charge ($);</u> the amount is the hourly total calculated congestion charge for all IBS type Real-Time FBTs where the AO is the buyer of the transaction. The buyer is defined as an AO that receives the transaction volume at the sink Commercial Pricing Node. = ΣTransactions [  ( RT_FINBuyer )  *  (  RT_LMP_CGSI  -  RT_LMP_CGDP  )  ] RT_FIN_SELL_CG <u>Hourly Total Real-Time Seller (non-pseudo) FBT Congestion Charge ($);</u> the amount is the hourly total calculated congestion charge for all IBS type Real-Time FBTs where the AO is the seller of the transaction. The

seller is defined as an AO that supplies the transaction volume at the source Commercial Pricing Node. = ΣTransactions [  ( RT_FINSeller )  *  (  RT_LMP_CGDP  -  RT_LMP_CGSO   )   ] RT_FIN_PSD_BUY_CG <u>Hourly Total Real-Time Buyer Pseudo FBT Congestion Charge ($); the</u> amount is the hourly total calculated congestion charge for all pseudo type Real-Time FBTs where the AO is the buyer of the transaction. The buyer is defined as an AO that receives the transaction volume at the sink Commercial Pricing Node. = ΣTransactions [   ( RT_FINPseudo_Buyer )   *   (   RT_LMP_CGSI   - RT_LMP_CGDP   )   ] RT_FIN_PSD_SELL_CG <u>Hourly Total Real-Time Seller Pseudo FBT Congestion Charge ($); the</u> amount is the hourly total calculated congestion charge for all pseudo type Real-Time FBTs where the AO is the seller of the transaction. The seller is defined as an AO that supplies the transaction volume at the source Commercial Pricing Node. = ΣTransactions [   ( RT_FINPseudo_Seller )   *   (   RT_LMP_CGDP   - RT_LMP_CGSO   )    ] RT_GFACO_BUY_CG <u>Hourly Total Real-Time Buyer Carved-Out GFA Transaction Congestion Charge ($); the amount is the hourly total calculated congestion charge</u> for all Carved-Out GFA Transactions where the AO is the buyer of the transaction. The buyer is defined as an AO that receives the transaction volume at the sink Commercial Pricing Node. = ΣTransactions [   (   RT_GFACOBuyer    -   DA_GFACOBuyer   )   *   ( RT_LMP_CGSI   -   RT_LMP_CGDP   )   ] RT_GFACO_SELL_CG <u>Hourly Total Real-Time Seller Carved-Out GFA Transaction Congestion Charge ($); the amount is the hourly total calculated congestion charge</u> for all Carved-Out GFA Transaction where the AO is the seller of the transaction. The seller is defined as an AO that supplies the transaction volume at the source Commercial Pricing Node. = ΣTransactions [   (   RT_GFACOSeller    -   DA_GFACOSeller   )   *   ( RT_LMP_CGDP   -   RT_LMP_CGSO   )    ]

### **D.3.3 Charge Type Calculation for RT_FIN_CG**

*^RT_FIN_CG_HR <u>Hourly Real-Time FBT Congestion Hourly Amount ($); this calculation is</u> performed for AOs that have Real-Time FBTs and/or Carved-Out GFA Transactions. The result represents the AOs’ total hourly congestion charge or credit for all their Real-Time FBTs and Carved-Out GFA Transactions. The result is rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement. = RT_FIN_BUY_CG   +   RT_FIN_SELL_CG + RT_FIN_PSD_BUY_CG   + RT_FIN_PSD_SELL_CG + RT_GFACO_BUY_CG   + RT_GFACO_SELL_CG

*RT_FIN_CG

<u>Real-Time FBT Congestion Amount ($); is a daily total amount due MISO</u> from an AO from all the Real-Time FBTs and Carved-Out GFA Transactions. The formula result is displayed in dollars. = ΣH ( RT_FIN_CG_HR )

## **D.4 Real-Time Financial Schedule Loss Amount (RT_FIN_LS)**

The Real-Time FBT Loss Amount represents an AO's total Real-Time FBT loss costs and Carved-Out GFA Transaction congestion costs for an Operating Day. The RealTime FBT Loss Amount is calculated hourly for each buyer and seller and summed by AO into a daily total. This Charge Type consists of the sum of:

- FBT volume multiplied by the difference between two Commercial Pricing Nodes losses components (sink minus Delivery Point for buyers and Delivery Point minus source for sellers), plus

- The net transaction volume of Real-Time Carved-Out GFA less Day-Ahead Carved-Out GFA Transaction volume, multiplied by the difference between two Commercial Pricing Nodes losses components (sink minus Delivery Point for buyers and Delivery Point minus source for sellers)

Real-Time FBT and Carved-Out GFA Transaction can exist between any AO and most Commercial Pricing Nodes. Each transaction has the following elements defined:

- Energy source Commercial Pricing Node

- Energy sink Commercial Pricing Node

- Delivery Point

- Buying AO

- Selling AO

- Energy volume in megawatts

- Date including hours that it is applicable

For FBTs, the concept of a Delivery Point is incorporated to provide the parties to the transaction a location other than the source or sink where responsibility for congestion and losses is transferred from seller to buyer. The Delivery Point can be any Commercial Pricing Node, including either the energy source or sink Commercial Pricing Node.

- The Real-Time FBT seller is responsible for the loss charge difference between the Delivery Point and the source Commercial Pricing Node. When the Delivery Point is defined as the sink Commercial Pricing Node, the seller is responsible for the losses between the Commercial Pricing Nodes.

- The Real-Time FBT buyer is responsible for the loss charge difference between the sink and Delivery Point Commercial Pricing Node. When the Delivery Point is defined as the source Commercial Pricing Node, the buyer is responsible for the losses between the Commercial Pricing Nodes.

For Carved-Out GFA Transactions, the Delivery Point is always the source Commercial Pricing Node and as such the transaction buyer is responsible for the losses charge difference between the sink and source Commercial Pricing Nodes.

There are two types of Real-Time FBTs:

- IBS - Refers to the standard FBTs.

- PSEUDO - Refers to FBTs related to pseudo-tied Load and generation.

IBS FBTs can exist between any two AOs at any of the following Commercial Pricing Nodes types: Hubs (HUB), Interface (INT), generation (GND), Load Zone (LZN), DRR and aggregate generation (FXD).

Pseudo FBTs are unique transactions specifically used with generation and Load within MISO that is pseudo-tied to an external Balancing Authority’s Interface Commercial Pricing Node. Pseudo-tied generation and Load is not settled in MISO, but the energy volume is subject to congestion and loss charges between the sink and the source. The pseudo-tied asset is dynamically scheduled by the DART. Each hour DART integrates the asset's metered volume into hourly values and then provides the volume to Market Settlements as a pseudo FBT for settlement. Only MISO can establish and schedule pseudo FBTs.

The Real-Time FBT Loss Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

### **D.4.1 Calculation Inputs for RT_FIN_LS**

*RT_FINBuyer <u>Hourly Real-Time (non-pseudo) FBT Volume where the AO is the Transaction Buyer (MWh); the Buyer is defined as the AO that receives</u> the FBT volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value.

*RT_FINSeller

<u>Hourly Real-Time (non-pseudo) FBT Volume where the AO is the Transaction Seller (MWh); the Seller is defined as the AO that supplies</u> the FBT volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value.

*RT_FINPseudo-Buyer

<u>Hourly Real-Time (pseudo) FBT Volume where the AO is the Transaction Buyer (MWh); the Buyer is defined as the AO that receives</u> the FBT volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value.

- *RT_FINPseudo-Seller

<u>Hourly Real-Time (pseudo) FBT Volume where the AO is the Transaction Seller (MWh); the Seller is defined as the AO that supplies</u> the FBT volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value.

- *DA_GFACOBuyer

<u>Hourly Day-Ahead Carved-Out GFA Transaction Volume at the Commercial Pricing Node (MWh); a transaction related to a contract that</u> has been specifically classified as a Grandfathered Carved-Out Transaction. The buyer is defined as the AO that receives the transaction volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value. If the AO is both the buyer and seller, the FBT will be listed for each end of the transaction.

- *DA_GFACOSeller

<u>Hourly Day-Ahead Carved-Out GFA Transaction Volume at the Commercial Pricing Node (MWh); a transaction related to a contract that</u> has been specifically classified as a Grandfathered Carved-Out Transaction. The seller is defined as the AO that provides the transaction volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. If the AO is both the buyer and seller, the FBT will be listed for each end of the transaction.

*RT_GFACOBuyer <u>Hourly Real-Time Carved-Out GFA Transaction Volume at the Commercial Pricing Node (MWh); a transaction related to a contract that</u> has been specifically classified as a Grandfathered Carved-Out Transaction. Each Day-Ahead Carved-Out GFA Transaction must have a corresponding Real-Time Carved-Out GFA Transaction, but a Real-Time Carve-Out Grandfathered Transaction does not need to have a corresponding Day-Ahead Transaction. The buyer is defined as the AO that receives the transaction volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value. If the AO is both the buyer and seller, the transaction will be listed once for each end of the transaction. *RT_GFACOSeller <u>Hourly Real-Time Carved-Out GFA Transaction Volume at the Commercial Pricing Node (MWh); a transaction related to a contract that</u> has been specifically classified as a Grandfathered Carved-Out Transaction. All Day-Ahead Carve-Out GFA Transaction must have a corresponding Real-Time Carve-Out GFA Transaction, but a Real-Time Carved-Out Grandfathered Transaction does not need to have a corresponding Day-Ahead Transaction. The seller is defined as the AO that provides the transaction volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. If the AO is both the buyer and seller, the transaction will be listed once for each end of the transaction. *RT_LMP_LSDP <u>Hourly Real-Time Loss Component of LMP at Delivery Point Commercial Pricing Node ($/MWh).</u> *RT_LMP_LSSO <u>Hourly Real-Time Loss Component of LMP at Source Commercial Pricing Node ($/MWh).</u> *RT_LMP_LSSI <u>Hourly Real-Time Loss Component of LMP at Sink Commercial Pricing Node ($/MWh).</u> **D.4.2 Intermediate Calculations for RT_FIN_LS** RT_FIN_BUY_LS <u>Hourly Total Real-Time Buyer FBT Loss Charge ($); the amount is the</u> hourly total calculated loss charge for all IBS type Real-Time FBTs where the AO is the buyer of the transaction. The buyer is defined as an AO that receives the transaction volume at the sink Commercial Pricing Node. = ΣTransactions [  ( RT_FINBuyer )  *  (  RT_LMP_LSSI  -  RT_LMP_LSDP  )  ]

RT_FIN_SELL_LS <u>Hourly Total Real-Time Seller FBT Loss Charge ($); the amount is the</u> hourly total calculated loss charge for all IBS type Real-Time FBTs where the AO is the seller of the transaction. The seller is defined as an AO that supplies the transaction volume at the source Commercial Pricing Node. = ΣTransactions [   ( RT_FINSeller )  *  (  RT_LMP_LSDP  -  RT_LMP_LSSO  )   ] RT_FIN_PSD_BUY_LS <u>Hourly Total Real-Time Buyer Pseudo FBT Loss Charge ($); the amount</u> is the hourly total calculated loss charge for all pseudo type Real-Time FBTs where the AO is the buyer of the transaction. The buyer is defined as an AO that receives the transaction volume at the sink Commercial Pricing Node. = ΣTransactions [   ( RT_FINPseudo_Buyer )   *   (   RT_LMP_LSSI   - RT_LMP_LSDP   )   ] RT_FIN_PSD_SELL_LS <u>Hourly Total Real-Time Seller Pseudo FBT Loss Charge ($); the amount</u> is the hourly total calculated loss charge for all pseudo type Real-Time FBTs where the AO is the seller of the transaction. The seller is defined as an AO that supplies the transaction volume at the source Commercial Pricing Node. = ΣTransactions [   ( RT_FINPseudo_Seller )   *   (   RT_LMP_LSDP   - RT_LMP_LSSO   )    ] RT_GFACO_BUY_LS <u>Hourly Total Real-Time Buyer Carved-Out GFA Transaction Losses Charge ($); the amount is the hourly total calculated losses charge for all</u> Carved-Out GFA Transactions where the AO is the buyer of the transaction. The buyer is defined as an AO that receives the transaction volume at the sink Commercial Pricing Node. = ΣTransactions [   (   RT_GFACOBuyer    -   DA_GFACOBuyer   )   *   ( RT_LMP_LSSI   -   RT_LMP_LSDP   )   ] RT_GFACO_SELL_LS <u>Hourly Total Real-Time Seller Carved-Out GFA Transaction Losses Charge ($); the amount is the hourly total calculated losses charge for all</u> Carved-Out GFA Transactions where the AO is the seller of the transaction. The seller is defined as an AO that supplies the transaction volume at the source Commercial Pricing Node. = ΣTransactions [   (   RT_GFACOSeller    -   DA_GFACOSeller   )   *   ( RT_LMP_LSDP   -   RT_LMP_LSSO   )    ]

### **D.4.3 Charge Type Calculation for RT_FIN_LS**

*^RT_FIN_LS_HR

<u>Hourly Real-Time FBT Loss Hourly Amount ($); this calculation is</u> performed for AOs that have Real-Time FBTs and/or Carved-Out GFA Transactions. The result represents the AO's total hourly loss charge or credit for all their Real-Time FBTs and Carved-Out GFA Transactions. The result is rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

- = RT_FIN_BUY_LS  +  RT_FIN_SELL_LS  +  RT_FIN_PSD_BUY_LS  + RT_FIN_PSD_SELL_LS     +     RT_GFACO_BUY_LS   + RT_GFACO_SELL_LS

*RT_FIN_LS

<u>Real-Time FBT Loss Amount ($); is a daily total amount due MISO from</u> an AO from all the Real-Time FBTs and Carved-Out GFA Transactions. The formula result is displayed in dollars.

- = ΣH ( RT_FIN_LS_HR )

## **D.5 Real-Time Congestion Rebate on Carve-Out Grandfathered Agreements (RT_GFACO_RBT_CG)**

The Real-Time Congestion Rebate on Carved-Out GFAs Amount represents an AO's total Operating Day rebate of all congestion charges and credits paid in the Real-Time FBT Congestion Amount Charge Type to Carved-Out GFAs Transactions. The rebate amount is calculated hourly by AO for every valid Carved-Out GFA Transaction where it is buying and/or selling and then is summed to a daily total. Since the original congestion amount can be a charge or credit, likewise the rebate can be a charge or credit depending upon the Commercial Pricing Nodes that are being settled.

For additional information on Carve-Out GFAs Transactions, please refer to the Market Settlements BPM.

The Real-Time Congestion Rebate on Carved-Out GFAs Amount, including determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Real-Time statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM _._

### **D.5.1 Calculation Inputs for RT_GFACO_RBT_CG**

*DA_GFACOBuyer

<u>Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO is the buyer (MWh); a transaction related to a contract that has been</u> specifically classified as a Grandfathered Carved-Out Transaction. The buyer is defined as the AO that receives the transaction volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value.

|*DA_GFACOSeller|Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO<br>is the seller(MWh); a transaction related to a contract that has been<br>specifically classified as a Grandfathered Carved-Out Transaction. The<br>seller is defined as the AO that provides the transaction volume at the<br>source Commercial Pricing Node. The transaction volume is always<br>presented as a positive value.|
|---|---|
|*RT_GFACOBuyer|Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is<br>the buyer at the Commercial Pricing Node(MWh); a transaction related<br>to a contract that has been specifically classified as a Grandfathered<br>Carved-Out Transaction. All Day-Ahead Carved-Out GFA Transaction<br>must have a corresponding Real-Time Carved-Out GFA Transaction, but<br>a Real-Time Carved-Out Grandfathered Transaction does not need to<br>have a corresponding Day-Ahead Transaction. The buyer is defined as<br>the AO that receives the transaction volume at the sink Commercial<br>Pricing Node. The transaction volume is always presented as a positive<br>value. If the AO is both the buyer and seller, the transaction will be listed<br>once for each end of the transaction.|
|*RT_GFACOSeller|Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is<br>the seller at the Commercial Pricing Node(MWh); a transaction related<br>to a contract that has been specifically classified as a Grandfathered<br>Carved-Out Transaction. Each Day-Ahead Carve-Out GFA Transaction<br>must have a corresponding Real-Time Carved-Out GFA Transaction, but<br>a Real-Time Carved-Out Grandfathered Transaction does not need to<br>have a corresponding Day-Ahead Transaction. The seller is defined as<br>the AO that provides the transaction volume at the source Commercial<br>Pricing Node. The transaction volume is always presented as a positive<br>value. If the AO is both the buyer and seller, the transaction will be listed<br>once for each end of the transaction.|
|*RT_LMP_CGSO|Hourly Real-Time Congestion Component of the LMP at the source<br>Commercial Pricing Node ($/MWh).|
|*RT_LMP_CGSI|Hourly Real-Time Congestion Component of the LMP at the sink<br>Commercial Pricing Node ($/MWh).|
|*RT_LMP_CGDP|Hourly Real-Time Congestion Component of the LMP at the Delivery<br>Point Commercial Pricing Node($/MWh).|

### **D.5.2 Intermediate Calculations for RT_GFACO_RBT_CG**

RT_GFACO_BUY_CG

<u>Hourly Total Real-Time Carved-Out GFA Buyer Transaction Congestion Charges ($); the amount is the hourly total calculated congestion</u> charges for all Carved-Out GFA Transactions where the AO is the buyer of the transaction. The buyer is defined as an AO that receives the transaction volume at the sink Commercial Pricing Node.

= ΣTransactions [   (   RT_GFACOBuyer   -   DA_GFACOBuyer )   *   ( RT_LMP_CGSI   -   RT_LMP_CGDP   )   ]

RT_GFACO_SELL_CG

<u>Hourly Total Real-Time Carved-Out GFA Seller Transaction Congestion Charges ($); the amount is the hourly total calculated congestion</u> charges for all Carved-Out GFA Transactions where the AO is the seller of the transaction. The seller is defined as an AO that supplies the transaction volume at the source Commercial Pricing Node. = ΣTransactions [   (   RT_GFACOSeller   -   DA_GFACOSeller   )   *   ( RT_LMP_CGDP   -   RT_LMP_CGSO   )    ]

### **D.5.3 Charge Type Calculation for RT_GFACO_RBT_CG**

*^RT_GFACO_RBT_CG_HR

<u>Hourly Real-Time Congestion Rebate on Carved-Out GFA Transaction Amounts ($); this calculation is performed for Commercial Pricing Nodes</u> where the AO has Real-Time Carved-Out GFA Transactions. The result represents the AO's total hourly congestion rebate of charges and credits that were assessed in the Real-Time FBT Congestion Amount charge type related to Real-Time Carved-Out GFA Transactions. The result is rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

= (   RT_GFACO_BUY_CG   +   RT_GFACO_SELL_CG   )    *   ( -1 )

*RT_GFACO_RBT_CG

<u>Real-Time Congestion Rebate on Carved-Out GFA Transaction Amount</u> ($); a daily total amount due MISO from an AO from all rebates of congestion on Real-Time Carved-Out GFA Transactions. The formula result is displayed in dollars.

= ΣH ( RT_GFACO_RBT_CG_HR )

## **D.6 Real-Time Losses Rebate on Carved-Out Grandfathered Agreements (RT_GFACO_RBT_LS)**

The Real-Time Losses Rebate on Carved-Out GFAs Amount represents an AO's total Operating Day rebate of all loss charges and credits paid in the Real-Time FBT Loss Amount charge type related to Carve-Out GFAs Transactions. The rebate amount is calculated hourly by AO for every valid Carved-Out GFA Transaction where it is buying and/or selling and then is summed to a daily total. Since the original losses amount can be a charge or credit, likewise the rebate can be a charge or credit depending upon the Commercial Pricing Nodes that are being settled.

For additional information on Carved-Out GFA l Transactions, please refer to the Market Settlements BPM.

The Real-Time Losses Rebate on Carved-Out GFAs Amount, including determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Real-Time statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM _._

### **D.6.1 Calculation Inputs for RT_GFACO_RBT_LS**

*DA_GFACOBuyer

<u>Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO is the buyer (MWh); a transaction related to a contract that has been</u> specifically classified as a Grandfathered Carved-Out Transaction. The buyer is defined as the AO that receives the transaction volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value.

|*DA_GFACOSeller|Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO<br>is the seller(MWh); a transaction related to a contract that has been<br>specifically classified as a Grandfathered Carved-Out Transaction. The<br>seller is defined as the AO that provides the transaction volume at the<br>source Commercial Pricing Node. The transaction volume is always<br>presented as a positive value.|
|---|---|
|*RT_GFACOBuyer|Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is<br>the buyer at the Commercial Pricing Node(MWh); a transaction related<br>to a contract that has been specifically classified as a Grandfathered<br>Carved-Out Transaction. All Day-Ahead Carved-Out GFA Transaction<br>must have a corresponding Real-Time Carve-Out GFA Transaction, but<br>a Real-Time Carved-Out Grandfathered Transaction does not need to<br>have a corresponding Day-Ahead Transaction. The buyer is defined as<br>the AO that receives the transaction volume at the sink Commercial<br>Pricing Node. The transaction volume is always presented as a positive<br>value. If the AO is both the buyer and seller, the transaction will be listed<br>once for each end of the transaction.|
|*RT_GFACOSeller|Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is<br>the seller at the Commercial Pricing Node(MWh); a transaction related<br>to a contract that has been specifically classified as a Grandfathered<br>Carve-Out Transaction. All Day-Ahead Carved-Out GFA Transaction<br>must have a corresponding Real-Time Carved-Out GFA Transaction, but<br>a Real-Time Carved-Out Grandfathered Transaction does not need to<br>have a corresponding Day-Ahead Transaction. The seller is defined as<br>the AO that provides the transaction volume at the source Commercial<br>Pricing Node. The transaction volume is always presented as a positive<br>value. If the AO is both the buyer and seller, the transaction will be listed<br>once for each end of the transaction.|
|*RT_LMP_LSSO|Hourly Real-Time Loss Component of the LMP at the source<br>Commercial Pricing Node ($/MWh).|
|*RT_LMP_LSSI|Hourly Real-Time Loss Component of the LMP at the sink Commercial<br>Pricing Node ($/MWh).|
|*RT_LMP_LSDP|Hourly Real-Time Loss Component of the LMP at the Delivery Point<br>Commercial Pricing Node($/MWh).|

### **D.6.2 Intermediate Calculations for RT_GFACO_RBT_LS**

RT_GFACO_BUY_LS

<u>Hourly Total Real-Time Carved-Out GFA Buyer Transaction Losses Charges ($); the amount is the hourly total calculated Loss charges for</u> all Carved-Out GFA Transactions where the AO is the buyer of the transaction. The buyer is defined as an AO that receives the transaction volume at the sink Commercial Pricing Node.

= ΣTransactions [   (   RT_GFACOBuyer   -   DA_GFACOBuyer   )   *   ( RT_LMP_LSSI   -   RT_LMP_LSDP   )   ]

RT_GFACO_SELL_LS

<u>Hourly Total Real-Time Carved-Out GFA Seller Transaction Losses Charges ($); the amount is the hourly total calculated loss charges for all</u> Carved-Out GFA Transactions where the AO is the seller of the transaction. The seller is defined as an AO that supplies the transaction volume at the source Commercial Pricing Node.

= ΣTransactions [   (   RT_GFACOSeller   -   DA_GFACOSeller )   *   ( RT_LMP_LSDP   -   RT_LMP_LSSO   )    ]

### **D.6.3 Charge Type Calculation for RT_GFACO_RBT_LS**

- *^RT_GFACO_RBT_LS_HR

<u>Hourly Real-Time Losses Rebate on Carved-Out GFA Transaction Amounts ($); this calculation is performed for Commercial Pricing Nodes</u> where the AO has Real-Time Carved-Out GFA Transactions. The result represents the AO's total hourly losses rebate of charges and credits that were assessed in the Real-Time Asset Energy Amount and Real-Time Non-Asset Energy Amount charge type related to Real-Time Carved-Out GFA Transactions. The result is rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

= (   RT_GFACO_BUY_LS   +   RT_GFACO_SELL_LS   )   *   ( -1 )

*RT_GFACO_RBT_LS

<u>Real-Time Losses Rebate on Carved-Out GFA Transaction Amount ($);</u> is a daily total amount due MISO from an AO from all rebates of Losses on Real-Time Carved-Out GFA Transactions. The formula result is displayed in dollars.

= ΣH ( RT_GFACO_RBT_LS_HR )

## **D.7 Real-Time Market Administration Amount (RT_ADMIN)**

The Real-Time Market Administration Amount in conjunction with the Day-Ahead Market Administration Amount, collectively referred to as Schedule 17, is designed to recover the cost of operating the Day-Ahead and Real-Time Energy and Operating Reserve Markets. The Day-Ahead and Real-Time Market Administration Amounts are charged separately.

For each AO for an Operating Day, Market Settlements assesses an administration charge on the AO's participation in the Real-Time Energy and Operating Reserve Market. The AO's Real-Time Energy and Operating Reserve Market participation volume is calculated at each Commercial Pricing Node for each Hour and summed for the entire Operating Day. The resulting daily market participation volume is multiplied by the hourly Energy and Operating Reserve Markets Administration Rate. An AO's RealTime hourly participation volume at a Commercial Pricing Node is based on the total directional energy volume, into and out of the Commercial Pricing Node, by the AO.

The use of FBTs and Carved-Out GFA Transactions do not increase an AO’s administration charge at a Commercial Pricing Node provided:

- 1) The AO has net Real-Time generation and sells Real-Time FBTs and/or net Real-Time Carved-Out GFA Transactions. (Asset schedules in excess of the sold FBT and Carved-Out GFA Transaction volume increase an AO's market participation volume and are subject to Day-Ahead market administration charge).

- 2) The AO buys Real-Time FBTs and/or net Real-Time Carved-Out GFA Transactions and then consumes the electricity as Load. (The Load consumed in excess of the bought transaction volume increases an AO's market participation volume and is subject to Day-Ahead market administration charge).

- 3) The AO sells net PBTs and sells Real-Time (non-Pseudo) FBTs. (The PBTs sold in excess of the sold Real-Time FBT volume increase an AO's market participation volume and is subject to Real-Time market administration charge).

- 4) The AO buys Real-Time FBTs and then buys net PBTs. (The PBTs bought in excess of the purchased FBT volume increase an AO's market participation volume and is subject to Real-Time market administration charge).

Pseudo Real-Time FBTs are unique transactions specifically used with generation and Load within MISO that are pseudo-tied to an external Balancing Authority’s Interface Commercial Pricing Node. Pseudo-tied generation and Load energy are not settled in MISO, but the volume is subject to congestion and loss charges between the sink and the source along with administration charges. Since the energy volume at the source and sink is not settled, the buyer and seller of the pseudo Real-Time FBT cannot have corresponding PBTs or asset imbalances exempt from administration charges.  An Asset Onwer of pseudo-tied generation or Load that cleares Day Ahead virtual transactions at the same source and sink as the pseudo Real-Time FBT, will have the volume of their administrative charges reduced by the lessor of the virtual transaction volume or the pseudo Real-Time FBT volume.

Combined Cycle and Cross Compound registered generation assets consist of more than one generation assets at a single location. Although each generation asset has a separately defined Commercial Pricing Node, an aggregate Commercial Pricing Node is also created that represents all the Combined Cycle or Cross Compound generation assets. AOs can submit Generation Offers by hour at the individual Generator or at the aggregate level. For settlements, all individual Combined Cycle and Cross Compound generation asset information is summed to the aggregate node representing the entire asset. Whether an AO has submitted individual or aggregate Offers, all asset related settlements are performed at the aggregate level. The directional volume methodology related to a Combined Cycle and Cross Compound registered generation asset is performed at the aggregate Commercial Pricing Node. All generation and non-pseudo Real-Time FBT volumes at any individual generation asset are rolled up to the aggregate node. This allows individual offered and cleared Generators to supply nonpseudo Real-Time FBTs at the aggregate Commercial Pricing Node without being assessed additional administration charges.

In accordance with the Tariff, all assets meeting the administrative charge exemption are not subject to the Day-Ahead Market Administrative Amount charge type. All

transactions and schedules originating at, or terminating at, the asset Commercial Pricing Node are subject to this charge type.

Market Settlements uses the administration rate in effect at the time of the Operating Day to calculate the Market Administration Amount.

The Real-Time Market Administration Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

### **D.7.1 Calculation Inputs for RT_ADMIN**

DA_DRRII_SCHD_VOL Hourly Day-Ahead DRR II Schedule Volume (MWh); the calculated volume representing injection for a DRR II in the Day-Ahead Market. This injection volume for the DRR II is calculated as minus one times the difference between the Day-Ahead dispatch maximum and the DayAhead Schedule withdrawal bid volume for the DRR II. Please refer to the previously defined calculation definition of this component.

DA_GFACOBuyer <u>Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO is the buyer (MWh); a transaction related to a contract that has been</u> specifically classified as a Grandfathered Carved-Out Transaction. The buyer is defined as the AO that receives the transaction volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value.

DA_GFACOSeller <u>Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO is the seller (MWh); a transaction related to a contract that has been</u> specifically classified as a Grandfathered Carved-Out Transaction. The seller is defined as the AO that provides the transaction volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. DA_PHYSBuyer <u>Hourly Day-Ahead PBT Volume (MWh); at a Commercial Pricing Node</u> where the AO is the Buyer (i.e., the AO is buying energy from MISO) DA_PHYSSeller <u>Hourly Day-Ahead PBT Volume (MWh); at a Commercial Pricing Node</u> where the AO is the Seller (i.e., the AO is selling energy to MISO)

*DA_SCHD

<u>Hourly Day-Ahead Asset Energy Volume per schedule (MWh); the Day-</u> Ahead Asset Energy volume is the market cleared bid and offered generation or Load schedule by asset. A positive schedule represents a Load obligation and a negative schedule represents a supply obligation.

*DA_VSCHD <u>Hourly Day-Ahead Net Virtual Schedule Volume at a Commercial Pricing Node (MWh);</u> for an AO. The Day-Ahead Net Virtual Schedule Volume is the net Day-Ahead Energy and Operating Reserve Market cleared Bid and Offered Virtual Schedule volume by AO by Commercial Pricing Node by hour. A positive volume represents a net Load obligation and a negative volume represents a net supply obligation.

*DRR_ADJ_MTR Demand Response Resource MW Reduction Volume (MWh); These values are derived from submitted Meter Data provided by the Asset Owner of a Demand Response Resource.

*ENERGY_MKT_RATE Hourly Energy Markets Administration Rate ($/MWh)

*SCHEDULE_17_ASSET <u>Administrative Charge Daily Exemption Flag for an Asset ("Exempt" or</u> not shown); whenever an asset is exempt from the administrative Schedule 17 charges, this flag will display as an attribute of the asset on the Day-Ahead and Real-Time statements and is equal to "EXEMPT". When an asset is not exempted, this tag will not be shown and it is to be assumed that the asset is subject to Day-Ahead and Real-Time Administrative Amount charge types.

*RT_FINBuyer <u>Hourly Real-Time (non-pseudo) FBT Volume at a Commercial Pricing Node where the AO is the Transaction Buyer (MWh); the Buyer is</u> defined as the AO that receives the FBT volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value. *RT_FINSeller <u>Hourly Real-Time (non-pseudo) FBT Volume at a Commercial Pricing Node where the AO is the Transaction Seller (MWh); the Seller is</u> defined as the AO that supplies the FBT volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. *RT_FINPseudo-Buyer <u>Hourly Real-Time (pseudo) FBT Volume at a Commercial Pricing Node where the AO is the Transaction Buyer (MWh); the Buyer is defined as</u>

||the AO that receives the FBT volume at the sink Commercial Pricing<br>Node. The transaction volume is always presented as a positive value.|
|---|---|
|*RT_FINPseudo-Seller|Hourly Real-Time (pseudo) FBT Volume at a Commercial Pricing Node<br>where the AO is the Transaction Seller(MWh); the Seller is defined as<br>the AO that supplies the FBT volume at the source Commercial Pricing<br>Node. The transaction volume is always presented as a positive value.|
|*RT_GFACOBuyer|Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is<br>the buyer at the Commercial Pricing Node(MWh); a transaction related<br>to a contract that has been specifically classified as a Grandfathered<br>Carved-Out Transaction. Each Day-Ahead Carved-Out GFA Transaction<br>must have a corresponding Real-Time Carved-Out GFA Transaction, but<br>a Real-Time Carved-Out Grandfathered Transaction does not need to<br>have a corresponding Day-Ahead Transaction. The buyer is defined as<br>the AO that receives the transaction volume at the sink Commercial<br>Pricing Node. The transaction volume is always presented as a positive<br>value. If the AO is both the buyer and seller, the transaction will be listed<br>once for each end of the transaction.|
|*RT_GFACOSeller|Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is<br>the seller at the Commercial Pricing Node(MWh); a transaction related<br>to a contract that has been specifically classified as a Grandfathered<br>Carved-Out Transaction. Each Day-Ahead Carve-Out GFA Transaction<br>must have a corresponding Real-Time Carved-Out GFA Transaction, but<br>a Real-Time Carved-Out Grandfathered Transaction does not need to<br>have a corresponding Day-Ahead Transaction. The seller is defined as<br>the AO that provides the transaction volume at the source Commercial<br>Pricing Node. The transaction volume is always presented as a positive<br>value. If the AO is both the buyer and seller, the transaction will be listed<br>once for each end of the transaction.|
|*RT_PHYSBuyer|Hourly Real-Time PBT Volume(MWh); at a Commercial Pricing Node<br>where the AO is the Buyer (i.e., the AO is buying energy from MISO)|
|*RT_PHYSSeller|Hourly Real-Time PBT Volume(MWh); at a Commercial Pricing Node<br>where the AO is the Seller (i.e., the AO is selling energy to MISO)|

### **D.7.2 Intermediate Calculations for RT_ADMIN**

*RT_BLL_MTR <u>Hourly Real-Time Metered Billable Volume (MWh); please refer to the</u> previously defined calculation definition of this component. RT_DRRII_INJ_VOL <u>Hourly Real-Time DRR II Injection Volume (MWh); the energy injection</u> volume for a DRR II, calculated as minus one times the difference between the dispatch maximum and the billable meter load at the DRR II bus. = (RT_MAX_DSP - RT_BLL_MTR) * -1 RT_ASSET_IMB <u>Hourly Real-Time Asset Imbalance (MWh); the difference between an</u> asset's Real-Time volume and its Day-Ahead volume. RT_BLL_MTR -  DA_SCHD +  DRR_ADJ_MTR  + RT_DRRII_INJ_VOL - DA_DRRII_SCHD_VOL NET_RT_PHYS_BUY <u>Hourly Administration Volume resulting from PBT Buying (MWh); Real-</u> Time volume greater than Day-Ahead and Selling Real-Time volume less than Day-Ahead at a Commercial Pricing Node. = MAX {   0, [   Σ   RT_PHYSBuyer   -   Σ   DA_PHYSBuyer   ]   }   + MAX {   0 ,   [ ΣDA_PHYSSeller     -   Σ   RT_PHYSSeller    ]   } NET_RT_PHYS_SELL <u>Hourly Administration Volume resulting from PBT Selling (MWh); Real-</u> Time volume greater than Day-Ahead and Buying Real-Time volume less than Day-Ahead at a Commercial Pricing Node. = MAX {   0 ,   [   Σ   RT_PHYSSeller    -   Σ   DA_PHYSSeller    ]   }   + MAX {   0 ,   [  Σ   DA_PHYSBuyer   -  Σ   RT_PHYSBuyer   ]  } NET_RT_GFACO_BUY <u>Hourly Administration Volume resulting from Net Buying Real-Time GFA Transactions (MWh); Real-Time volume greater than Day-Ahead and</u> Selling Real-Time volume less than Day-Ahead at a Commercial Pricing Node. = MAX {   0, [   Σ   RT_GFACOBuyer)   -   Σ   DA_GFACOBuyer)   ]   }   + MAX {   0 ,   [ Σ     DA_GFACOSeller   )   -   Σ   RT_GFACOSeller )   ]   } NET_RT_GFACO_SELL <u>Hourly Administration Volume resulting from Net Selling Real-Time Carved-Out GFA Transactions (MWh); Real-Time volume greater than</u> Day-Ahead and Buying Real-Time volume less than Day-Ahead at a Commercial Pricing Node. = MAX {   0 ,   [   Σ   RT_GFACOSeller )   -   Σ   DA_GFACOSeller )   ]   }   +

MAX {   0 ,   (   Σ   DA_GFACOBuyer )   -   Σ   RT_GFACOBuyer )   ] }

RT_NET_BUY_ADMIN <u>Hourly Directional Buying Administration Volume (MWh); for an AO at a</u> Non-Interface Commercial Pricing Node; This equation represents the directional methodology for energy flowing into a non-pseudo Real-Time FBT and net Real-Time GFA Transactions at a Non-interface Commercial Pricing Node for an AO.

= IF [   SCHEDULE_17_ASSET   =   "EXEMPT"  for the AO's asset , THEN   0 , ELSE   (   MAX {   MAX (   0 ,   RT_ASSET_IMB   ) , [   Σ ( RT_FINBuyer )   +   NET_RT_GFACO_BUY  ]  }  )  ]

RT_NET_BUY_ADMIN_INT <u>Hourly Directional Buying Administration Volume for an AO at an Interface Commercial Pricing Node or EAR Commercial Pricing</u> Node(MWh); this equation represents the directional methodology for energy flowing into a non-pseudo Real-Time FBT at an Interface Commercial Pricing Node.

= MAX [   Σ ( RT_FINBuyer ) ,   NET_RT_PHYS_BUY   ]   + NET_RT_GFACO_BUY

RT_NET_SELL_ADMIN <u>Hourly Directional Selling Administration Volume (MWh); for an AO at a</u>

Non-interface Commercial Pricing Node. This equation represents the directional methodology for energy flowing from a non-pseudo Real-Time FBT and Net Real-Time GFA Transactions at a Non-Interface Commercial Pricing Node. = IF [   SCHEDULE_17_ASSET   =   "EXEMPT"  for the AO's asset , THEN   0 , ELSE   (   MAX {   ABS [   MIN (   0 ,   RT_ASSET_IMB   )   ] , [   Σ ( RT_FINSeller )   +  NET_RT_GFACO_SELL   ]   }   )   ]

RT_NET_SELL_ADMIN_INT <u>Hourly Directional Selling Administration Volume for an AO at an Interface Commercial Pricing Node (MWh); this equation represents the</u> directional methodology for energy flowing from a non-pseudo Real-Time FBT at an Interface Commercial Pricing Node.

= MAX [   Σ ( RT_FINSeller ) ,   NET_RT_PHYS_SELL   ]   + NET_RT_GFACO_SELL

RT_PSEUDO_VOL

<u>Hourly Pseudo Real-Time FBT Volume (MWh); for an AO at a</u> Commercial Pricing Node. AO’s of pseudo-tie generation and load that clear virtual schedules on the same source and sink as their pseudo RT FBT, will have their volume reduced by the lessor of the virtual schedule volume or the pseudo RT FBT volume.

= Σ MAX ( 0, RT_FINPseudo-Buyer – ABS ( DA_VSCHDSink ) )   + Σ MAX ( 0, RT_FINPseudo-Seller – ABS ( DA_VSCHDSource ) )

*RT_ADMIN_VOL

<u>Real-Time Administration Volume (MWh); for an AO at a Commercial</u> Pricing Node.

=  RT_NET_SELL_ADMIN  +  RT_NET_SELL_ADMIN _INT   + RT_NET_BUY_ADMIN   +   RT_NET_BUY_ADMIN _INT   + RT_PSEUDO_VOL

### **D.7.3 Charge Type Calculation for RT_ADMIN**

*^RT_ADMIN_HR

<u>Hourly Real-Time Market Administration Amount ($); for an AO. The</u> formula result is per Hour and is rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

= RT_ADMIN_VOL   *   ENERGY_MKT_RATE

*RT_ADMIN

<u>Real-Time Market Administration Amount (MWh); per AO. The formula</u> result is displayed in dollars. = ΣH ( RT_ADMIN_HR )

## **D.8 RT Schedule 24 Allocation Amount (RT_SCHD_24_ALC)**

MISO’s Tariff includes Schedule 24 – a cost mechanism by which LBAs recover the cost of labor and material associated with market operations.

The Real-Time Schedule 24 Allocation amount constitutes the collected monies, on the Real-Time Energy and Operating Reserve Market, used to fund Schedule 24 distributions back to the LBAs. This charge type is calculated by multiplying the RealTime Schedule 24 Administrative volume (in MWh) by the Schedule 24 Allocation Rate (in $/MWh) to obtain an hourly dollar amount. The aggregation of Day-Ahead and RealTime Schedule 24 Allocation amounts is equal to the full daily distribution of Schedule 24 funds back to the LBAs. For more information on and calculation details of the DayAhead Schedule 24 Allocation Amount Charge Type please see Section B.5 of this document.

For each AO for an Operating Day, Market Settlements assesses an administration charge on the AO's participation in the Real-Time Energy and Operating Reserve Market. The AO's Real-Time Energy and Operating Reserve Market participation volume is calculated at each Commercial Pricing Node for each hour. An AO's RealTime hourly participation volume at a Commercial Pricing Node is based on the total directional energy volume into and out of the Commercial Pricing Node. Transaction volumes associated with Carved-Out Grandfathered Agreements are excluded from this calculation. The resulting hourly market participation volume is multiplied by the hourly Schedule 24 Allocation Rate and then summed to a daily total.

In accordance with the Tariff, all assets meeting the Real-Time Market Administration Amount (Schedule 17) charge exemption are not subject to the Real-Time Schedule 24 Allocation Amount charge type. All transactions and schedules originating at, or terminating at, the exempt asset Commercial Pricing Node are not subject to this charge type.

Market Settlements uses the Schedule 24 Allocation Rate in effect for the Operating Day to calculate the Real-Time Schedule 24 Allocation Amount. The Real-Time

Schedule 24 Allocation Amount, including determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Real-Time statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM _._

### **D.8.1 Calculation Inputs for RT_SCHD_24_ALC**

* SCHD_24_ALC_RATE <u>Hourly Schedule 24 Allocation Rate ($/MWh).</u>

DA_DRRII_SCHD_VOL

Hourly Day-Ahead DRR II Schedule Volume (MWh); the calculated volume representing injection for a DRR II in the Day-Ahead Market. This injection volume for the DRR II is calculated as minus one times the difference between the Day-Ahead dispatch maximum and the DayAhead Schedule withdrawal bid volume for the DRR II. Please refer to the previously defined calculation definition of this component.

*DA_GFACOBuyer <u>Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO is the buyer and owns an Asset at the Commercial Pricing Node (MWh);</u> a transaction related to a contract that has been specifically classified as a Grandfathered Carved-Out Transaction. The buyer is defined as the AO that receives the transaction volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value. If the AO is both the buyer and seller, the FBT will be listed for each end of the transaction.

*DA_GFACOSeller <u>Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO is the seller and owns an Asset at the Commercial Pricing Node (MWh);</u> a transaction related to a contract that has been specifically classified as a Grandfathered Carved-Out Transaction. The seller is defined as the AO that provides the transaction volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. If the AO is both the buyer and seller, the FBT will be listed for each end of the transaction.

*DA_PHYSBuyer <u>Hourly Day-Ahead PBT Volume (MWh); at a Commercial Pricing Node</u> where the AO is the Buyer (i.e., the AO is buying energy from MISO)

*DA_PHYSSeller <u>Hourly Day-Ahead PBT Volume (MWh); at a Commercial Pricing Node</u> where the AO is the Seller (i.e., the AO is selling energy to MISO) *DA_SCHD <u>Hourly Day-Ahead Asset Energy Volume per schedule (MWh); the Day-</u> Ahead Asset Energy volume is the market cleared bid and offered generation or Load schedule by asset. A positive schedule represents a Load obligation and a negative schedule represents a supply obligation. *DRR_ADJ_MTR <u>Demand Response Resource MW Reduction Volume (MWh); These</u> values are derived from submitted Meter Data provided by the Asset Owner of a Demand Response Resource. *SCHEDULE_17_ASSET <u>Administrative Charge Daily Exemption Flag for an Asset ("Exempt" or</u> not shown); whenever an asset is exempt from the administrative (Schedule 17 and 24) charges, this flag will display as an attribute of the asset on the Day-Ahead and Real-Time statements and is equal to "EXEMPT". When an asset is not exempted, this tag will not be shown and it is to be assumed that the asset is subject to Day-Ahead and RealTime administrative charges. *RT_BLL_MTR <u>Hourly Real-Time Metered Billable Volume (MWh); please refer to the</u> previously defined calculation definition of this component. RT_DRRII_INJ_VOL <u>Hourly Real-Time DRR II Injection Volume (MWh); the energy injection</u> volume for a DRR II, calculated as minus one times the difference between the dispatch maximum and the billable meter load at the DRR II bus.  Please refer to the previously defined calculation definition of this component.

*RT_FINBuyer <u>Hourly Real-Time (non-pseudo) FBT Volume at a Commercial Pricing Node where the AO is the Transaction Buyer (MWh); the Buyer is</u> defined as the AO that receives the FBT volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value.

*RT_FINSeller <u>Hourly Real-Time (non-pseudo) FBT Volume at a Commercial Pricing Node where the AO is the Transaction Seller (MWh); the Seller is</u> defined as the AO that supplies the FBT volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. *RT_FINPseudo-Buyer <u>Hourly Real-Time (pseudo) FBT Volume at a Commercial Pricing Node where the AO is the Transaction Buyer (MWh); the Buyer is defined as</u> the AO that receives the FBT volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value. *RT_FINPseudo-Seller <u>Hourly Real-Time (pseudo) FBT Volume at a Commercial Pricing Node where the AO is the Transaction Seller (MWh); the Seller is defined as</u> the AO that supplies the FBT volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. *RT_GFACOBuyer <u>Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is the buyer at the Commercial Pricing Node (MWh); a transaction related</u> to a contract that has been specifically classified as a Grandfathered Carved-Out Transaction. Each Day-Ahead Carved-Out GFA Transaction must have a corresponding Real-Time Carved-Out GFA Transaction, but a Real-Time Carved-Out Grandfathered Transaction does not need to have a corresponding Day-Ahead Transaction. The buyer is defined as the AO that receives the transaction volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value. If the AO is both the buyer and seller, the transaction will be listed once for each end of the transaction. *RT_GFACOSeller <u>Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is the seller at the Commercial Pricing Node (MWh); a transaction related</u> to a contract that has been specifically classified as a Grandfathered Carved-Out Transaction. Each Day-Ahead Carve-Out GFA Transaction must have a corresponding Real-Time Carved-Out GFA Transaction, but a Real-Time Carved-Out Grandfathered Transaction does not need to have a corresponding Day-Ahead Transaction. The seller is defined as the AO that provides the transaction volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. If the AO is both the buyer and seller, the transaction will be listed once for each end of the transaction.

*RT_PHYSBuyer <u>Hourly Real-Time PBT Volume (MWh); at a Commercial Pricing Node</u> where the AO is the Buyer (i.e., the AO is buying energy from MISO)

*RT_PHYSSeller <u>Hourly Real-Time PBT Volume (MWh); at a Commercial Pricing Node</u> where the AO is the Seller (i.e., the AO is selling energy to MISO)

### **D.8.2 Intermediate Calculations for RT_SCHD_24_ALC**

RT_ASSET_IMB <u>Hourly Real-Time Asset Imbalance (MWh); the difference between an</u> asset's Real-Time volume and its Day-Ahead volume. RT_BLL_MTR -  DA_SCHD +  DRR_ADJ_MTR  + RT_DRRII_INJ_VOL - DA_DRRII_SCHD_VOL

NET_RT_PHYS_BUY

<u>Hourly Administration Volume resulting from PBT Buying (MWh); Real-</u> Time volume greater than Day-Ahead and Selling Real-Time volume less than Day-Ahead at a Commercial Pricing Node.

= MAX {   0, [   ΣRT_PHYSBuyer   -   ΣDA_PHYSBuyer   ]   }   + MAX {   0 ,   [   ΣDA_PHYSSeller     -   ΣRT_PHYSSeller    ]   }

NET_RT_PHYS_SELL <u>Hourly Administration Volume resulting from PBT Selling (MWh); Real-</u> Time volume greater than Day-Ahead and Buying Real-Time volume less than Day-Ahead at a Commercial Pricing Node.

= MAX {   0 ,   [   ΣRT_PHYSSeller    -   ΣDA_PHYSSeller    ]   }   + MAX {   0 ,   [  ΣDA_PHYSBuyer    -   ΣRT_PHYSBuyer    ]   }

NET_RT_GFACO_BUY <u>Hourly Administration Volume resulting from Net Buying Real-Time GFA Transactions (MWh); Real-Time volume greater than Day-Ahead and Selling Real-Time volume less than Day-Ahead at a Commercial Pricing Node.</u>

= MAX {   0, [   ΣRT_GFACOBuyer)   -   ΣDA_GFACOBuyer)   ]   }   + <u>MAX {   0 ,   [   ΣDA_GFACOSeller   )   -   ΣRT_GFACOSeller )   ]   }</u>

NET_RT_GFACO_SELL

<u>Hourly Administration Volume resulting from Net Selling Real-Time Carved-Out GFA Transactions (MWh); Real-Time volume greater than Day-Ahead and Buying Real-Time volume less than Day-Ahead at a Commercial Pricing Node.</u> = MAX {   0 ,   [   ΣRT_GFACOSeller )   -   ΣDA_GFACOSeller )   ]   }   + <u>MAX {   0 ,   (   ΣDA_GFACOBuyer )   -   ΣRT_GFACOBuyer )   ]   }</u>

RT_NET_BUY_S24_ADMIN <u>Hourly Schedule 24 Administration Volume for an AO at a Non-Interface</u> Commercial Pricing Node (MWh); this equation represents the volume

from buying imbalance energy or non-pseudo Real-Time FBTs at a Noninterface Commercial Pricing Node for an AO.

- = IF [   SCHEDULE_17_ASSET   =   "EXEMPT" for the AO's asset, THEN   0   ,

ELSE   ( MAX { MAX ( 0 , RT_ASSET_IMB – NET_RT_GFACO_BUY), Σ ( RT_FINBuyer )   }   )   ]

RT_NET_BUY_S24_ADMIN_INT <u>Hourly Schedule 24 Administration Volume for an AO at an Interface Commercial Pricing Node or EAR Commercial Pricing Node</u> (MWh); this equation represents the volume from buying imbalance energy or non-pseudo Real-Time FBTs at an Interface Commercial Pricing Node.

= MAX [   Σ ( RT_FINBuyer ) ,   NET_RT_PHYS_BUY   ]

RT_NET_SELL_S24_ADMIN <u>Hourly Schedule 24 Administration Volume for an AO at a Non-interface</u> Commercial Pricing Node (MWh); this equation represents the volume from selling imbalance energy or non-pseudo Real-Time FBTs at a NonInterface Commercial Pricing Node.

= IF [   SCHEDULE_17_ASSET   =   "EXEMPT" for the AO's asset, THEN   0 , ELSE   (   MAX {   ABS [   MIN (   0 ,   RT_ASSET_IMB + NET_RT_GFACO_SELL )   ] , Σ ( RT_FINSeller )   }   )   ]

RT_NET_SELL_S24_ADMIN_INT <u>Hourly Schedule 24 Administration Volume for an AO at an Interface Commercial Pricing Node (MWh); this equation represents the</u> volume from selling imbalance energy or non-pseudo Real-Time FBTs at an Interface Commercial Pricing Node.

= MAX [   Σ ( RT_FINSeller ) ,   NET_RT_PHYS_SELL   ]

RT_PSEUDO_VOL

<u>Hourly Pseudo Real-Time FBT Volume (MWh); for an AO at a</u> Commercial Pricing Node.

= Σ (RT_FINPseudo-Buyer )   +   Σ (RT_FINPseudo-Seller)

*RT_S24_ADMIN_VOL <u>Real-Time Schedule 24 Administration Volume (MWh); for an AO at a</u> Commercial Pricing Node.

=  RT_NET_SELL_S24_ADMIN  +  RT_NET_SELL_S24_ADMIN_INT +   RT_NET_BUY_S24_ADMIN   + RT_NET_BUY_S24_ADMIN_INT   +   RT_PSEUDO_VOL

### **D.8.3 Charge Type Calculation for RT_SCHD_24_ALC**

*^RT_SCHD_24_ALC_HR

<u>Hourly Real-Time Schedule 24 Allocation Amount ($); per AO. The result</u> represents the AO's hourly Real-Time Schedule 24 Allocation charge for their Real-Time Energy and Operating Reserve Market Participation and rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement. = RT_S24_ADMIN_VOL    *   SCHD_24_ALC_RATE

^*RT_SCHD_24_ALC

<u>Real-Time Schedule 24 Allocation Amount ($); per AO. The result</u> represents the AO's total Operating Day Real-Time Schedule 24 Allocation charge for their Real-Time Energy and Operating Reserve Market Participation. The formula result is displayed in dollars and is rounded to the nearest cent. = ΣH ( RT_SCHD_24_ALC_HR )

## **D.9 RT Schedule 24 Distribution Amount (RT_SCHD_24_DIST)**

The Real-Time Distribution amount is the credit to LBAs as a reimbursement for their Operational Expenses due to their functions in the Energy and Operating Reserve Market. Funding for the Schedule 24 Distribution comes from the combination of DayAhead and Real-Time Schedule 24 Allocation amounts. Sections B.5 and D.8 describe the Day-Ahead and Real-Time Schedule 24 Allocation Charge Types, respectively. Each LBA is related to an AO account to which the Schedule 24 Distribution amount is assigned as a credit.

Each LBA is assigned a portion of the total Schedule 24 Allocation for the Operating Day proportional to how its expenses compare to the total expense amount for all LBAs.

The Real-Time Schedule 24 Distribution Amount, including determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Real-Time statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM _._

### **D.9.1 Calculation for RT_SCHD_24_DIST**

*MISO_SCHED_24_DIST_MN_OP_CST

<u>MISO Total Schedule 24 Distribution Monthly Operating Cost ($);</u> represents the aggregated monthly operational cost amount reported to MISO by all LBAs. This is the target figure to collect and re-distribute to the LBAs participating in the Schedule 24 cost reimbursement program and it is displayed in the Market-Wide Determinant Section (MKT_DET_TYP) of the Real-Time Settlement Statement.

* LBA_SCHED_24_DIST_MN_OP_CST

<u>Schedule 24 Distribution Monthly Operating Cost amount for LBA ($);</u> represents the integrated monthly operational cost amount reported to MISO for each LBA. The sum of all the LBAs’ Schedule 24 Distribution Monthly Operating Costs equals MISO Total Schedule 24 Distribution Monthly Operating Cost. This is the target figure to collect and re-

distribute to each LBA participating in the Schedule 24 cost reimbursement program and it is displayed in the Market-Wide Determinant Section (MKT_DET_TYP) of the Real-Time Settlement Statement.

### **D.9.2 Intermediate Calculations for RT_SCHD_24_DIST**

RT_SCHD_24_DIST_FCT

<u>Real-Time Schedule 24 Distribution factor (factor); for an AO, represents</u> the pro rata payout of the hourly sum of the Day-Ahead and Real-Time Schedule 24 Allocations that are to be credited to the LBA represented by the AO.

=   LBA_SCHED_24_DIST_MN_OP_CST   / MISO_SCHED_24_DIST_MN_OP_CST

*MISO_RT_SCHD_24_DIST

<u>MISO Real-Time Schedule 24 Distribution Amount ($); the formula result</u> is per Hour and represents the hourly sum of the Day-Ahead and RealTime Schedule 24 Allocations (collections) based on Day-Ahead and Real-Time Energy and Operating Reserve Markets functions and the hourly total of funds available for distribution to the LBAs eligible for Schedule 24 cost recovery. A negative amount represents a credit to the LBAs.

= DA_SCHD_24_ALC_HR + RT_SCHD_24_ALC_HR

### **D.9.3 Charge Type Calculation for RT_SCHD_24_DIST**

*^RT_SCHD_24_DIST_HR

<u>Hourly Real-Time Schedule 24 Distribution Amount ($); per AO. The</u> result represents the AO's hourly Real-Time Schedule 24 Distribution credit rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement. = MISO_RT_SCHD_24_DIST   *   RT_SCHD_24_DIST_FCT

*^RT_SCHD_24_DIST

<u>Real-Time Schedule 24 Distribution Amount ($); per AO. The result</u> represents the AO's total Operating Day Real-Time Schedule 24 Distribution credit. The formula result is displayed in dollars and is rounded to the nearest cent.

= ΣH ( RT_SCHD_24_DIST_HR )

## **D.10 Real-Time Miscellaneous Amount (RT_MISC)**

The Real-Time Miscellaneous Amount charge type is a mechanism that allows MISO to issue charges and/or credits based on specific requirements to either one AO or to the entire market. MISO follows a strict internal approved procedure process prior to initiating this charge. This charge type can be used for charges or credits ordered by the IMM. This specific charge type facilitates the following charges and/or credits:

- A charge or credit applied to a single AO (referred to as Method A)

- A charge or credit applied to a single AO with the opposite charge or credit spread to all other AOs based on the Operating Day's: 1) LRS, 2) Market Ratio Share (MRS), 3) FTR Ratio Share (FRS) or 4) LBA-specific LRS (referred to as Method B).

- A charge or credit applied to all AOs based on an Operating Day's: 1) LRS, 2) MRS, 3) FRS or 4) LBA-specific LRS (referred to as Method C).

The Real-Time Energy and Operating Reserve Market Settlement Statement specifically lists each miscellaneous charge along with:

- A reference identifier

- The reason for the charge

- Whether the charge or credit is for a single AO or the entire market

- The ratio share being applied if applicable

- The amount of the charge or credit.

The following must be known in order to apply a single miscellaneous transaction:

- 1) Determine the total transaction miscellaneous charge or credit amount.

- 2) Determine whether the full amount is for a single AO (Method A or B) or is to be allocated to the entire market (Method C).

- 3) If in step 2 the full amount is for a single AO, determine whether all other AOs are responsible for paying for or collecting the amount that is given to the single AO. (Method B when all other AOs are responsible, Method A if they are not)

- 4) If either Method C was chosen in step 2 or if Method B was chosen in step 3, determine which distribution ratio share allocation method must be used (LRS, MRS, FRS or LBA-specific LRS)

LRS is equal to an AO's total hourly Load divided by the total hourly Load for all MISO. Electric Storage Resources are excluded from Load Ratio Share.

MRS is equal to an AO's total hourly Day-Ahead and Real-Time Administration Volume divided by the total hourly Day-Ahead and Real-Time Administration Volume for all MISO.

FRS is equal to an AO's total hourly FTR Profile Volume divided by the total hourly AO FTR Profile Volume for all MISO.

LBA-specific LRS is equal to an AO’s total hourly Load in the specified LBA divided by the total hourly Load for the specified LBA.

The Real-Time Miscellaneous Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

### **D.10.1 Calculation Inputs for RT_MISC**

There are no calculation inputs.

### **D.10.2 Intermediate Calculations for RT_MISC**

METHOD_A <u>The charge or credit applied to a single AO ($); this charge only applies</u> to the AO that matches the single Designated AO that is identified to receive the full charge or credit.

METHOD_B

<u>The daily charge or credit applied by AO based on LRS, MRS, FRS, or LBA-specific LRS for an Operating Day ($).</u>

METHOD_C

<u>The daily charge or credit applied by AO based on LRS, MRS, FRS, or LBA-specific LRS for an Operating Day ($).</u>

### **D.10.3 Charge Type Calculation for RT_MISC**

^*RT_MISC_RECORD

<u>Individual Real-Time Miscellaneous Transaction Record</u> ($); the charge or credit resulting from a miscellaneous transaction for an AO. The result is rounded to the nearest cent and displayed in dollars.

   - = METHOD_A  +  METHOD_B  +  METHOD_C

- *RT_MISC

<u>Daily Real-Time Miscellaneous Transaction Record</u> ($); the total charge or credit resulting from all miscellaneous transactions for an AO.

= Σ ( RT_MISC_RECORD )

## **D.11 Real-Time Net Inadvertent Distribution (RT_NI_DIST)**

Real-Time Net Inadvertent Distribution is the daily allocation to AOs of any energy dollars that result from MISO BA Net Inadvertent for an Operating Day. On an hourly basis each LBA is tasked with balancing their energy generation supply, their load and their Net Scheduled Interchange (NSI). The difference between the NSI and the NAI is Net Inadvertent. The hourly energy cost of the Net Inadvertent is calculated by averaging the LMP from all generators in the LBA times the volume of the inadvertent for that same Hour. The dollar impact for all hours in an Operating Day for all MISO LBAs is summed and is allocated to AOs based on the AO's participation in the DayAhead and Real-Time Energy Markets for the Operating Day.

The Real-Time Net Inadvertent Distribution Amount, including billing determinants, is displayed on the Real-Time Energy Market Settlement Statement.

### **D.11.1 Calculation Inputs for RT_NI_DIST**

NSI <u>Hourly Net Scheduled Interchange Volume for a LBA (MWh).</u> NAI <u>Hourly Net Actual Interchange Volume for a LBA (MWh).</u>

RT_LMP_EN

<u>Hourly Real-Time LMP ($/MWh); at a Commercial Node. The Real-Time</u> Energy Market clearing price for Energy at a given Commercial Node in the Transmission Provider Region, which is equivalent to the marginal cost of serving demand at the Commercial Node. The Real-Time Locational Margin Price includes the MCC and the MLC. These values are only provided for nodes where the AO has assets, transactions, and schedules.

### **D.11.2 Intermediate Calculations for RT_NI_DIST**

DA_ADMIN_VOL <u>Hourly Day-Ahead Market Administration Volume (MWh); for an AO.</u> Please refer to the previously defined calculation definition of this component.

*RT_ADMIN_VOL <u>Hourly Real-Time Market Administration Volume (MWh); for an AO.</u> Please refer to the previously defined calculation definition of this component.

RT_GEN_BA_LMP <u>Hourly LBA Generation Average LMP ($/MWh); the equation represents</u> the average of all generation asset Commercial Nodes in a LBA. = AVG [  IF (  Commercial Node = generation asset , RT_LMP_EN ,  0 ) ] BA_NI_VAL <u>LBA Net Inadvertent Cost ($); the calculation is performed for each LBA.</u> = (   NAI   –   NSI   )   *   RT_GEN_BA_LMP MISO_NI_HR <u>MISO Hourly Total Net Inadvertent Cost ($).</u> = ΣMISO ( BA_NI_VAL ) *MISO_NI <u>MISO Daily Total Net Inadvertent Cost ($).</u> = ΣH (MISO_NI_HR ) AO_MKT_VOL <u>Daily AO Administration Volume (MWh).</u> = ΣH ( RT_ADMIN_VOL    +   DA_ADMIN_VOL ) MISO_MKT_VOL <u>MISO Total Day-Ahead and Real-Time Administration Volume (MWh);</u> for all AOs by Operating Day. = ΣMISO ( AO_MKT_VOL )

^*NI_DIST_FCT <u>Daily Net Inadvertent Distribution Factor by AO (factor); this factor is</u> rounded to eight decimal places. = AO_MKT_VOL   /   MISO_MKT_VOL **D.11.3 Charge Type Calculation for RT_NI_DIST**

^*RT_NI_DIST

<u>Daily Real-Time Net Inadvertent Distribution Amount ($); for an AO for</u> an Operating Day. The formula result is rounded to the nearest cent and is displayed in dollars ($).

= MISO_NI   *   NI_DIST_FCT

## **D.12 Real-Time Non-Asset Energy Amount (RT_NASSET_EN)**

The Real-Time Non-Asset Energy Amount represents an AO's daily Real-Time net energy cost (or credit) related to Commercial Pricing Nodes where the AO does not own generation, Load, or DRR assets for the Operating Day. The amount is calculated hourly for each AO at each Commercial Pricing Node where the AO does not own generation or Load assets. The AO's hourly non-asset energy volume at each Commercial Pricing Node is multiplied by the LMP for the node and is summed into an Operating Day amount. In addition, energy wheeled across High-Voltage Direct-Current (HVDC) transmission facilities contributes to the AO’s energy obligation. These transactions are represented by an energy purchase at the transaction source CPNode and a sale at the transaction sink CPNode during the operating hour. The hourly nonasset energy volume is equal to:

- 1) Real-Time PBT purchases, less

- 2) Real-Time PBT sales, less

- 3) Net impact of Day-Ahead PBTs (Day-Ahead purchases less sales), plus

- 4) Real-Time (non-pseudo) FBTs sales, less

- 5) Real-Time (non-pseudo) FBTs purchases, plus

- 6) Net impact of Real-Time Carved-Out GFA Transaction sales at non-interface Commercial Pricing Nodes, minus

- 7) Net impact of Real-Time Carved-Out GFA Transaction purchases at noninterface Commercial Pricing Nodes.

PBTs can only be scheduled at Interface Commercial Pricing Nodes and represent energy being sold into or purchased out of MISO by an AO. All Day-Ahead cleared PBTs have corresponding Real-Time PBTs that participants may alter prior to the close of the Real-Time Energy and Operating Reserve Market. An AO may also choose to create new Real-Time PBTs. Both transactions, whether they are new Real-Time PBTs or Real-Time PBTs created from Day-Ahead PBTs, are settled in this charge type.

FBTs can be scheduled between any two Commercial Pricing Nodes. The MP entering the FBT determines whether the FBT is for the Day-Ahead or Real-Time Energy and Operating Reserve Market. Real-Time FBTs scheduled at Commercial Pricing Nodes

other than where the AO owns generation or Load is settled in the Real-Time Non-Asset Energy Amount charge type.

There are two types of Real-Time FBTs:

- IBS - Refers to the standard FBTs.

- PSEUDO - Refers to FBTs related to pseudo-tied Load and generation.

IBS FBTs can exist between any two AOs at any of the following Commercial Pricing Nodes types: Hubs (HUB), Interface (INT), Generation (GND), Load Zone (LZN), DRR and Aggregate Generation (FXD).

Real-Time Pseudo FBTs are unique transactions specifically used with generation and Load within MISO that is pseudo-tied to an external Balancing Authority’s Interface Commercial Pricing Node. Pseudo-tied generation and Load is not settled in MISO, but the energy volume is subject to congestion and loss charges between the sink and the source. The pseudo-tied asset is dynamically scheduled by DART. Each hour DART integrates the asset's metered volume into hourly values and then provides the volume to Market Settlements as a pseudo FBT for settlement. Only MISO can establish and schedule pseudo FBTs.

Real-Time Carved-Out Grandfathered Transactions allow a participant to deliver energy into MISO, receive energy out of MISO, or move energy within MISO. With PBTs, energy is brought into or out MISO at defined Interfaces Commercial Pricing Nodes. The energy moved in PBTs is settled at the Interface Commercial Pricing Nodes and MISO is assumed to be the counterparty to the transaction. Carved-Out Grandfathered Transactions are not PBTs because there is always a source and sink along with a buyer and seller. Characteristics of Carved-Out Grandfathered Transactions are:

- There is a specifically defined buyer and seller.

- The transaction source and sink can be any settlement Commercial Pricing Node.

- The transaction has a Delivery Point for settling congestion and losses like FBTs, but the Delivery Point is always defined as the source Commercial Pricing Node. This results in the transaction buyer being charged congestion and losses between the sink and source.

- All congestion and losses charges between the sink and source are rebated.

- When an Interface Commercial Pricing Node is defined as the sink or source, it is assumed that the transaction continues beyond that Commercial Pricing Node. For example if there is a transaction between a Generator and an Interface Commercial Pricing Node, it is assumed that the energy is received at the Generator Commercial Pricing Node, travels to the Interface Commercial Pricing Node, and then continues out of MISO. This results in the energy being settled only at the Generator.

- Transactions are scheduled through the WebTrans.

- Transactions can be entered in the Day-Ahead Market and flow through to the Real-Time Market similar to PBTs.

When an AO has a Carved-Out GFA Transaction with a sink or source defined at a Commercial Pricing Node where the AO owns the asset, the energy is settled in the Asset Energy Charge Type. When an AO has a Carved-Out GFA Transactions with a sink or source not defined at a Commercial Pricing Node where the AO owns the asset, the energy is settled in the Non-Asset Energy Charge Type.

For transactions involving energy wheeled across a High-Voltage Direct-Current (HVDC) transmission line, the Real-Time Non-Asset Energy amount is calculated in the following manner: a purchase and offsetting sale are calculated by multiplying the RealTime transaction volume, net of Day-Ahead volume by the LMP at the transaction source CPNode and by the inverse of the LMP at the transaction sink CPNode. The net amount is added to the Real-Time Non-Asset energy amount for the hour.

The Real-Time Non-Asset Energy Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

### **D.12.1 Calculations Inputs for RT_NASSET_EN**

*DA_GFACOBuyer

<u>Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO is the buyer and does not own an Asset at the Commercial Pricing Node</u> (MWh); a transaction related to a contract that has been specifically classified as a Grandfathered Carved-Out Transaction. The buyer is defined as the AO that receives the transaction volume at the sink

Commercial Pricing Node. The transaction volume is always presented as a positive value. Note these transactions will display on the settlement statement above the AO’s Assets. If the AO is both the buyer and seller, the transaction will be listed once for each end of the transaction. Transactions at Interface Commercial Pricing Nodes are not settled because they are assumed to come into MISO and continue to another Commercial Pricing Node. *DA_GFACOSeller <u>Hourly Day-Ahead Carved-Out GFA Transaction Volume where the AO is the seller and does not own an Asset at the Commercial Pricing Node</u> (MWh); a transaction related to a contract that has been specifically classified as a Grandfathered Carved-Out Transaction. The seller is defined as the AO that provides the transaction volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. Note these transactions will display on the settlement statement above the AO’s Assets. If the AO is both the buyer and seller, the transaction will be listed once for each end of the transaction. Transactions at Interface Commercial Pricing Nodes are not settled because they are assumed to come out of MISO and continue onward. *DA_PHYS_INTBuyer <u>Day-Ahead PBT Dispatch Interval Volume where the AO is the Buyer</u> (MWh); a Buyer is defined as an AO that receives energy from MISO, at a MISO defined interface Commercial Pricing Node or EAR Commercial Pricing Node, for export out of MISO. There are 288 values for a given Operating Day. *DA_PHYS_INTSeller <u>Day-Ahead PBT Dispatch Interval Volume where the AO is the Seller</u> (MWh); a Seller is defined as an AO that supplies energy to MISO, at a MISO defined Interface Commercial Pricing Node, for import into MISO. There are 288 values for a given Operating Day.

*RT_GFACOBuyer <u>Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is the buyer and does not own an Asset at the Commercial Pricing Node</u> (MWh); a transaction related to a contract that has been specifically classified as a Grandfathered Carved-Out Transaction. Each Day-Ahead Carved-Out GFA Transaction must have a corresponding Real-Time Carved-Out GFA Transaction, but a Real-Time Carved-Out Grandfathered Transaction does not need to have a corresponding DayAhead Transaction. The buyer is defined as the AO that receives the transaction volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value. Note these transactions will display on the settlement statement above the AOs Assets. If the AO is both the buyer and seller, the transaction will be listed once for each end of the transaction. Transactions at Interface Commercial Pricing Nodes are not settled because they are assumed to come into MISO and continue to another Commercial Pricing Node. *RT_GFACOSeller <u>Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is the seller and does not own an Asset at the Commercial Pricing Node</u> (MWh); a transaction related to a contract that has been specifically classified as a Grandfathered Carved-Out Transaction. Each Day-Ahead Carved-Out GFA Transaction must have a corresponding Real-Time Carved-Out GFA Transaction, but a Real-Time Carved-Out Grandfathered Transaction does not need to have a corresponding DayAhead Transaction. The seller is defined as the AO that provides the transaction volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. Note these transactions will display on the settlement statement above the AO’s Assets. If the AO is both the buyer and seller, the transaction will be listed once for each end of the transaction. Transactions at Interface Commercial Pricing Nodes are not settled because they are assumed to come out of MISO and continue onward. *RT_FINBuyer <u>Hourly Real-Time (non-pseudo) FBT Volume at a Commercial Pricing Node where the AO is the Transaction Buyer and does not own an Asset at the Commercial Pricing Node (MWh); only transactions at sink</u> Commercial Pricing Nodes where the buyer does not own an asset are settled in this charge type. The Buyer is defined as the AO that receives the FBT volume at the sink Commercial Pricing Node. The transaction volume is always presented as a positive value. Note these FBTs will display on the settlement statement above the AOs Assets. If the AO is

both the buyer and seller, the FBT will be list once for each end of the transaction. *RT_FINSeller <u>Hourly Real-Time (non-pseudo) FBT Volume at a Commercial Pricing Node where the AO is the Transaction Seller and does not own an Asset at the Commercial Pricing Node (MWh); only transactions at source</u> Commercial Pricing Nodes where the seller does not own an asset are settled in this charge type. The Seller is defined as the AO that supplies the FBT volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. Note these FBTs will display on the settlement statement above the AO’s Assets. If the AO is both the buyer and seller, the FBT will be listed once for each end of the transaction. *RT_PHYS_INTBuyer <u>Dispatch Interval (5 minute) Real-Time PBT Volume where the AO is the Buyer (MW); a Buyer is defined as an AO that receives energy from</u> MISO, at a MISO defined Interface Commercial Pricing Node or EAR Commercial Pricing Node, for export out of MISO. There are 288 Dispatch Interval values for a given Operating Day. *RT_PHYS_INTSeller <u>Dispatch Interval (5 minute) Real-Time PBT Volume where the AO is the Seller (MWh); a Seller is defined as an AO that supplies energy to MISO,</u> at a MISO defined Interface Commercial Pricing Node, for import into MISO. There are 288 Dispatch Interval values for a given Operating Day. *RT_LMP_EN <u>Hourly Real-Time LMP ($/MWh); at a Commercial Pricing Node. The</u> Real-Time Energy and Operating Reserve Market clearing price for Energy at a given Commercial Pricing Node in the Transmission Provider Region, which is equivalent to the marginal cost of serving demand at the Commercial Pricing Node. The Real-Time Locational Margin Price includes the MCC and the MLC. *RT_LMP_EN_INT <u>Dispatch Interval Real-Time LMP ($/MWh); The Dispatch Interval LMP</u> price at a MISO defined Interface Commercial Pricing Node. There are 288 Dispatch Interval values for a given Operating Day. *RT_PHYSHVDC <u>Hourly Real-Time PBT Volume where the AO is wheeling energy across a HVDC transmission line. Applicable volume corresponds to Physical</u> Bilateral transactions with Schedule Type of “HVDC”.

*DA_PHYSHVDC <u>Hourly Day-Ahead PBT Volume where the AO is wheeling energy across a HVDC transmission line. Applicable volume corresponds to Physical</u> Bilateral transactions with Schedule Type of “HVDC”. *RT_LMP_ENHVDC_SRC <u>Hourly Real-Time LMP ($/MWh); at a Commercial Pricing Node which is</u> the source of HVDC transaction. *RT_LMP_ENHVDC_SNK <u>Hourly Real-Time LMP ($/MWh); at a Commercial Pricing Node which is</u> the sink of HVDC transaction **D.12.2 Intermediate Calculations for RT_NASSET_EN** DA_PHYS_VOL_INTBuyer <u>Total Dispatch Interval Day-Ahead PBT load obligation volume for an AO</u> (MWh); at a single Interface Commercial Pricing Node or EAR Commercial Pricing Node where the AO is buying PBTs from MISO. The calculation is performed for each Dispatch Interval. = ΣTransactions ( DA_PHYS_INTBuyer ) DA_PHYS_VOL_INTSeller <u>Total Dispatch Interval Day-Ahead PBT supply obligation volume for an AO (MWh); at a single Interface Commercial Pricing Node where the AO</u> is selling PBTs to MISO. The calculation is performed for each Dispatch Interval. = ΣTransactions (   ( -1 )   *   DA_PHYS_INTSeller   ) DA_PHYS_VOL_INTNet <u>Net Total Dispatch Interval Day-Ahead PBT obligation volume for an AO (MWh); at a single Interface Commercial Pricing Node or EAR.  The</u> calculation is performed for each Dispatch Interval. = DA_PHYS_VOL_INTBuyer   +   DA_PHYS_VOL_INTSeller DA_GFACO_VOLBuyer <u>Total Hourly Day-Ahead Carved-Out GFA Transaction supply obligation volume for an AO at a single Non-Interface Commercial Pricing Node</u> (MWh); The AO is buying Day-Ahead Carved-Out GFA Transactions and as such the supply acts as an injection at the Commercial Pricing Node. = ΣTransactions (   ( -1 )   *   DA_GFACOBuyer   ) DA_GFACO_VOLSeller <u>Total Hourly Day-Ahead Carved-Out GFA Transaction load obligation volume for an AO at a single Non-Interface Commercial Pricing Node</u> (MWh); The AO is selling Day-Ahead Carved-Out GFA Transactions and as such the supply acts as a withdrawal at the Commercial Pricing Node. = ΣTransactions (DA_GFACOSeller )

DA_GFACO_VOLNet <u>Net Total Hourly Day-Ahead Carved-Out GFA Transaction obligation volume at a Non-Interface Commercial Pricing Node (MWh).</u> = DA_GFACO_VOLBuyer   +   DA_GFACO_VOLSeller RT_FIN_VOLBuyer <u>Total Hourly Real-Time (non-pseudo) FBT supply obligation volume for an AO (MWh); at a single Commercial Pricing Node that does not</u> represent Generation Resource or Load where the AO is sinking (receiving) FBTs. = ΣTransactions (   ( -1 )   *   RT_FINBuyer   ) RT_FIN_VOLSeller <u>Total Hourly Real-Time (non-pseudo) FBT load obligation volume for an AO (MWh); at a single Commercial Pricing Node that does not represent</u> generation, DRR or Load where the AO is sourcing (supplying) FBTs. = ΣTransactions ( RT_FINSeller ) RT_FIN_VOLNet <u>Net Hourly Real-Time (non-pseudo) FBT obligation volume at a Commercial Pricing Node (MWh).</u> = RT_FIN_VOLBuyer   +   RT_FIN_VOLSeller RT_PHYS_VOL_INTBuyer <u>Total Dispatch Interval Real-Time PBT Load obligation volume for an AO</u> (MW); at a single Interface Commercial Pricing Node or EAR Commercial Pricing Node where the AO is buying PBTs from MISO. The calculation is performed for each 5 minute Dispatch Interval. = ΣTransactions ( RT_PHYS_INTBuyer ) RT_PHYS_VOL_INTSeller <u>Total Dispatch Interval Real-Time PBT supply obligation volume for an AO (MWh); at a single Interface Commercial Pricing Node where the AO</u> is selling PBTs to MISO. The calculation is performed for each 5 minute Dispatch Interval. = ΣTransactions (   ( -1 )   *   RT_PHYS_INTSeller ) RT_PHYS_VOL_INTNet <u>Net Total Dispatch Interval Real-Time PBT obligation volume for an AO (MWh); at a single Interface Commercial Pricing Node or EAR. The</u> calculation is performed for each 5 minute Dispatch Interval. = RT_PHYS_VOL_INTBuyer   +   RT_PHYS_VOL_INTSeller

RT_GFACO_VOLBuyer

<u>Total Hourly Real-Time Carved-Out GFA Transaction supply obligation volume for an AO at a single Non-Interface Commercial Pricing Node</u> (MWh); the AO is buying Real-Time Carved-Out GFA Transactions and as such the supply acts as an injection at the Commercial Pricing Node. = ΣTransactions (   ( -1 )   *   RT_GFACOBuyer   )

RT_GFACO_VOLSeller

<u>Total Hourly Real-Time Carved-Out GFA Transaction load obligation volume for an AO at a single Non-Interface Commercial Pricing Node</u> (MWh); the AO is selling Real-Time Carved-Out GFA Transactions and as such the supply acts as a withdrawal at the Commercial Pricing Node. = ΣTransactions ( RT_GFACOSeller )

RT_GFACO_VOLNet <u>Net Total Hourly Real-Time Carved-Out GFA Transaction obligation volume at a Non-Interface Commercial Pricing Node (MWh).</u> = RT_GFACO_VOLBuyer   +   RT_GFACO_VOLSeller

RT_NASSET_VOL_INT <u>Real-Time Non-Asset Energy Dispatch Interval Volume (MWh); for an</u> AO at a Commercial Pricing Node. This calculation is only performed for Commercial Pricing Nodes where the AO does not own generation, Load Zone, or DRR asset. The result represents the AO's total net energy volume for a Dispatch Interval at each Commercial Pricing Node where it does not own an asset. Financial Schedules and Carved-Out GFA transactions are hourly volumes and therefore remain constant in each Dispatch Interval.

<!-- Start of picture text -->
12<br>=   [ ( RT_PHYS_VOL_INTNet i – DA_PHYS_VOL_INTNet i ) +<br>i = 1<br><!-- End of picture text -->

RT_FIN_VOLNet   + ( RT_GFACO_VOLNet    - DA_GFACO_VOLNet ) ]

### **D.12.3 Charge Type Calculation for RT_NASSET_EN**

RT_PHYS_EN_HR

<u>Hourly Real-Time Physical Energy Amount ($); for an AO. This</u> calculation is the sum of the 5 minute Dispatch Interval net volume multiplied by the associated 5 minute LMP. This calculation is only performed at Commercial Pricing Nodes where the AO does not own the asset. The result represents the AO's total hourly net physical energy activity.

<!-- Start of picture text -->
12<br>= ΣCN { (1/12) *   ( RT_NASSET_VOL-INTi * RT_LMP_EN_INTi) }<br>i = 1<br><!-- End of picture text -->

*^RT_NASSET_EN_HR

<u>Hourly Real-Time Non-Asset Energy Amount ($); for an AO. This</u> calculation is only performed at Commercial Pricing Nodes where the AO does not have one or more assets. The result represents the AO's total hourly net non-asset market energy activity other than virtual schedules. The formula result is per Hour and is rounded to the nearest cent. The

hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

   - = ΣCN  RT_PHYS_EN_HR +

   - [   (   RT_PHYSHVDC   -   DA_PHYSHVDC   )   *   RT_LMP_ENHVDC_SRC   ]   -

   - [   (   RT_PHYSHVDC   -   DA_PHYSHVDC   )   *   RT_LMP_ENHVDC_SNK   ]

- *RT_NASSET_EN

<u>Real-Time Non-Asset Energy Amount ($); for all AO related non-asset</u> Commercial Pricing Nodes. The formula result is displayed in dollars. = ΣH ( RT_NASSET_EN_HR )

## **D.13 Real-Time Revenue Neutrality Uplift Amount (RT_RNU)**

Real-Time Revenue Neutrality Uplift Amount is a charge type set up as a revenue distribution balancing mechanism for charges and credits that have no other distribution method to AOs. On an hourly basis, all charges and credits that have no other distribution method are summed, and the subsequent total charge or credit for the Hour is distributed to AOs based on their LRS.

An AO's LRS is determined by:

- Summing the volumes of the AO's assets that are consuming energy (acting as Load, except Electric Storage Resources) for an Hour plus the sum of all Real-Time PBTs volume where the AO is buying the transaction volume for export out of MISO (these are wheel out schedules from MISO and do not include wheel through schedules or EAR Export Schedules) net of CarvedOut transaction MW and absent LRS_XMPT exclusions, and

- Dividing the result by the sum of all AO assets that are consuming energy during the same Hour plus the sum of all Real-Time PBTs volume where AO's are buying the transaction volume for export out of MISO (these are wheel out schedules from MISO and do not include wheel through schedules or EAR Export Schedules) net of Carved-Out transaction MW and absent LRS_XMPT exclusions.

The following charges and/or credits are distributed through this charge type:

- Revenue Inadequacy Uplift

- JOA Uplift

- GFAOB FBT Congestion Rebate Distribution Amount Uplift

- Carved-Out GFA Congestion Rebate Distribution Amount Uplift

- Real-Time RSG MWPs Second Pass Distribution Uplift

- Real Time Contingency Reserve Deployment Failure Charge Uplift Amount

- Real Time Price Volatility Make-Whole Payment Uplift

- Demand Response Compensation Uplift

- Real-Time Total Mileage Uplift

- Day Ahead Ramp Capability Amount

- Real Time Ramp Capability Amount

▪ Short-Term Reserve Deployment Failure Charge Uplift Amount

There is a detailed explanation listed below for each charge/credit that is funded through this Charge Type.

The Real-Time Revenue Neutrality Uplift Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

### **D.13.1 Revenue Inadequacy Uplift**

Revenue Inadequacy ensures on an hourly basis that MISO is not revenue short or long for each Hour. Specifically, Revenue Inadequacy verifies that revenue related to energy and losses remain balanced. The revenue for the Day-Ahead and Real-Time Markets are calculated and tracked separately. Day-Ahead and Real-Time hourly revenue shortfalls and excesses are dispersed through this charge type.

Day-Ahead Over-Collected Losses is a dollar value calculated by the DART every Hour in the Day-Ahead Market cleared solution. Real-Time Over-Collected Losses is a dollar value calculated by the DART every 5 minutes as the Real-Time Market is cleared and is aggregated to an hourly value.

For additional information on Revenue Inadequacy, please refer to the Market Settlements BPM.

### **D.13.1.1 Calculation Inputs for the Day-Ahead Portion of MISO Revenue Inadequacy Uplift**

DA_LMP_CG <u>Hourly Day-Ahead Congestion Component of LMP ($/MWh).</u> DA_OCL <u>Hourly Day-Ahead Over-Collected Losses ($); a total MISO wide</u> calculated over-collected losses dollar value calculated in DART.

DA_VSCHD

<u>Hourly Day-Ahead Net Virtual Schedule Volume for a Commercial Pricing Node for an AO (MWh); the Day-Ahead Net Virtual Schedule</u> Volume is the net Day-Ahead Energy and Operating Reserve Market cleared Bid and Offered Virtual Schedule volume by AO by Commercial

Pricing Node by Hour. A positive volume represents a net Load obligation and a negative volume represents a net supply obligation.

### **D.13.1.2 Intermediate Calculations for the Day-Ahead Portion of MISO Revenue Inadequacy Uplift**

DA_ASSET_EN_HR

<u>Hourly Day-Ahead Asset Energy Amount ($); for an AO. This calculation</u> is only performed for Commercial Pricing Nodes where the AO has a generation, Load Zone, or DRR asset. The result represents the AO's total hourly charge or credit for all its assets and is rounded to the nearest cent. Please refer to the previously defined calculation definition of this component.

DA_ASSET_VOL

<u>Hourly Day-Ahead Asset Volume (MWh); for an AO for a Commercial</u> Pricing Node. This calculation is only performed for Commercial Pricing Nodes where the AO has a generation, Load Zone, or DRR asset. The result represents the AO's total hourly net energy volume at each of its assets. Please refer to the previously defined calculation definition of this component.

DA_FIN_LS_HR

<u>Hourly Day-Ahead FBT Loss Hourly Amount ($); this calculation is</u> performed for all AOs that have Day-Ahead FBTs and/or Carved-Out GFA Transactions. The result represents the AO's total hourly loss charge or credit for all its Day-Ahead FBTs and Carved-Out GFA Transactions. The result is rounded to the nearest cent. Please refer to the previously defined calculation definition of this component.

DA_NASSET_EN_HR

<u>Hourly Day-Ahead Non-Asset Energy Amount ($); for an AO. This</u> calculation is only performed for Commercial Pricing Nodes where the AO does not have an asset. The result represents the AO's total hourly charge or credit for all their non-asset market energy activity other than Virtual Schedules and is rounded to the nearest cent. Please refer to the previously defined calculation definition of this component.

DA_NASSET_VOL

<u>Hourly Day-Ahead Non-Asset Energy Amount (MWh); for an AO for a</u> Commercial Pricing Node. This calculation is only performed for Commercial Pricing Nodes where the AO does not have one or more assets. The result represents the AO's total hourly net non-asset market energy activity other than Virtual Schedules at each Commercial Pricing

Node. Please refer to the previously defined calculation definition of this component. DA_VIRT_EN_HR <u>Hourly Day-Ahead Virtual Energy Amount ($); for an AO. The result</u> represents the AO's total hourly charge or credit for all cleared Virtual Energy Bids and Offers for all Commercial Pricing Nodes in the DayAhead Energy and Operating Reserve Market. The formula result is per Hour and rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement. Please refer to the previously defined calculation definition of this component. MISO_DA_EC <u>Total MISO Day-Ahead Hourly Energy Charge Amount ($); Represents</u> the total MISO Energy Charge from all energy volumes for each AO at each Commercial Pricing Node multiplied by the respective Day-Ahead LMP. = ΣAO ( DA_ASSET_EN_HR )   +   ΣAO ( DA_NASSET_EN_HR )   +   ΣAO ( DA_VIRT_EN_HR ) MISO_DA_CC <u>Total MISO Day-Ahead Hourly Congestion Charge Amount ($);</u> Represents the total MISO Congestion Charge from all energy volumes for each AO at each Commercial Pricing Node multiplied by the respective congestion Day-Ahead LMP Commercial Pricing Node. = ΣMISO    [ ΣAO-CN (  DA_ASSET_VOL   *   DA_LMP_CG   )   ]   + ΣMISO   [  ΣAO-CN (   DA_NASSET_VOL   *   DA_LMP_CG   )   ]   + ΣMISO     [  ΣAO-CN (   DA_VSCHD   *   DA_LMP_CG   )   ] MISO_DA_RI <u>Total MISO Day-Ahead Revenue Inadequacy Amount ($); a positive</u> amount represents a surplus of revenue whereas a negative amount represents a shortfall. = MISO_DA_EC   +   DA_FIN_LS_HR   -   DA_OCL   -   MISO_DA_CC

### **D.13.1.3 Calculation Inputs for the Real-Time Portion of MISO Revenue Inadequacy Uplift**

DA_OCL <u>Hourly Day-Ahead Over-Collected Losses ($); a total MISO wide</u> calculated over-collected losses dollar value calculated in DART. RT_LMP_CG <u>Hourly Real-Time Congestion Component of LMP ($/MWh).</u>

|RT_LMP_CG_INT|Dispatch Interval (5 Minute) Real-Time Congestion Component of LMP<br>($/MWh).|
|---|---|
|RT_OCL|Hourly Real-Time Over-Collected Losses($); a total MISO wide<br>calculated over-collected losses dollar value calculated in DART.|
|DA_VSCHD|Hourly Day-Ahead Net Virtual Schedule Volume for a Commercial<br>Pricing Node for an AO(MWh); the Day-Ahead Net Virtual Schedule<br>Volume is the net Day-Ahead Energy and Operating Reserve Market<br>cleared Bid and Offered Virtual Schedule volume by AO by Commercial<br>Pricing Node by Hour. A positive volume represents a net Load<br>obligation and a negative volume represents a net supply obligation.|

### **D.13.1.4 Intermediate Calculations for the Real-Time Portion MISO Revenue Inadequacy Uplift**

<u>Hourly Real-Time Virtual Energy Amount ($); for an AO. The hourly total -Time Virtual Energy Amount ($); for an AO. The hourly total Time Virtual Energy Amount ($); for an AO. The hourly total ($); for an AO. The hourly total</u> due MISO from an AO for backing out all the AO's net Day-Ahead Virtual schedules. The formula result is per Hour and rounded to the nearest cent. Please refer to the previously defined calculation definition of this component.

RT_VIRT_EN_HR <u>Hourly Real-Time Virtual Energy Amount ($); for an AO. The hourly total -Time Virtual Energy Amount ($); for an AO. The hourly total Time Virtual Energy Amount ($); for an AO. The hourly total ($); for an AO. The hourly total</u> due MISO from an AO for backing out all the AO's net Day-Ahead Virtual schedules. The formula result is per Hour and rounded to the nearest cent. Please refer to the previously defined calculation definition of this component. RT_ASSET_EN_HR <u>Hourly Real-Time Asset Energy Amount ($); for an AO. This calculation</u> is only performed for Commercial Pricing Nodes where the AO has a generation, Load Zone, or DRR asset. The result represents the AO's total hourly charge or credit for all its assets. The formula result is per Hour and is rounded to the nearest cent. Please refer to the previously defined calculation definition of this component. RT_ASSET_VOL <u>Hourly Real-Time Asset Volume (MWh); for an AO. This calculation is</u> only performed for Commercial Pricing Nodes where the AO has a generation, Load Zone, or DRR asset. The result represents the AO's total hourly net Real-Time energy volume at each of their assets. Please refer to the previously defined calculation definition of this component. RT_DRR_UPL_HR <u>Hourly Demand Response Allocation Uplift Charge ($); for an Asset</u> Owner in a Reserve Zone. RT_FIN_LS_HR <u>Hourly Real-Time FBT Loss Hourly Amount ($); this calculation is</u> performed for AOs that have Real-Time FBTs and/or Carved-Out GFA

Transactions. The result represents the AO's total hourly loss charge or credit for all their Real-Time FBTs and Carved-Out GFA Transactions. The result is rounded to the nearest cent. Please refer to the previously defined calculation definition of this component. RT_NASSET_EN_HR <u>Hourly Real-Time Non-Asset Energy Amount ($); for an AO. This</u> calculation is only performed at Commercial Pricing Nodes where the AO does not have one or more assets. The result represents the AO's total hourly net non-asset market energy activity other than virtual and physical (PBT) schedules. The formula result is per Hour and is rounded to the nearest cent. Please refer to the previously defined calculation definition of this component. RT_NASSET_VOL <u>Hourly Real-Time Non-Asset Energy Amount (MWh); for an AO. This</u> calculation is only performed for Commercial Pricing Nodes where the AO does not have one or more assets. The result represents the AO's total hourly net non-asset market energy activity other than virtual and physical (PBT) Schedules at each Commercial Pricing Node. Please refer to the previously defined calculation definition of this component. RT_PHYS_EN_HR <u>Hourly Real-Time Physical Energy Amount ($); for an AO. This</u> calculation sums the 5 minute Dispatch Interval net volume (minus the DA volume for that hour) multiplied by the associated 5 minute LMP. This calculation is only performed at Commercial Pricing Nodes where the AO does not own the asset. The result represents the AO's total hourly net physical energy activity. Please refer to the previously defined calculation definition of this component. RT_PHYS_VOL_INTNet <u>Net Total Dispatch Interval Real-Time PBT obligation volume at a Commercial Pricing Node (MW). The calculation is performed for each 5</u> minute Dispatch Interval. Please refer to the previously defined calculation definition of this component. DA_PHYS_VOLNet <u>Net Total Hourly Day-Ahead PBT obligation volume at a Commercial Pricing Node (MWh). Please refer to the previously defined calculation</u> definition of this component. MISO_NI_HR <u>MISO Hourly Total Net Inadvertent Cost ($); A positive amount</u> represents the estimated cost of energy leaving MISO. A negative amount represents the estimated cost of energy entering MISO. Please refer to the previously defined calculation definition of this component.

MISO_RT_EC <u>Total MISO Real-Time Hourly Energy Charge Amount ($); Represents</u> the total MISO Energy Charge from all energy volumes for each AO at each Commercial Pricing Node multiplied by the respective Real-Time price. = ΣAO ( RT_ASSET_EN_HR ) + ΣAO ( RT_NASSET_EN_HR ) + ΣAO ( RT_VIRT_EN_HR ) + ΣAO ( RT_DRR_UPL_HR ) + ΣAO ( RT_ASM_EXE_HR ) + ΣAO ( RT_ASM_NRGA_HR ) + ΣAO ( RT_ASM_NXE_HR ) + ΣAO ( RT_FFDF_CHG_HR ) MISO_RT_CC <u>Total MISO Real-Time Hourly Congestion Charge Amount ($);</u> Represents the total MISO Congestion Charge from all energy volumes for each AO at each Commercial Pricing Node multiplied by the respective congestion Real-Time LMP Commercial Pricing Node. = ΣMISO [   ΣAO-CN ( RT_ASSET_VOL   *   RT_LMP_CG   )   ]   + ΣMISO   [       ΣAO-CN (   RT_NASSET_VOL   *   RT_LMP_CG   )   ]   + 12 ΣMISO [   ΣAO-CN   {   (1/12) *  (   (RT_PHYS_VOL_INTNETi – _i_ = 1 DA_PHYS_VOLNet) * RT_LMP_CG_INTi   )   }   ] + ΣMISO    [      ΣAO-CN (   DA_VSCHD   *   RT_LMP_CG   )   *   ( -1 )   ]  + ΣMISO [ ΣAO-CN  (Σinterval ( ( ( NXE + SCHD_OFFSET_VOL ) * RT_LMP_CG_INT ) / 12 ) * (-1) ] MISO_RT_RI <u>Total MISO Real-Time Revenue Inadequacy Amount ($); a positive</u> amount represents a surplus of revenue whereas a negative amount represents a shortfall. = MISO_RT_EC   +   RT_FIN_LS_HR   -   RT_OCL  -  DA_OCL   - MISO_RT_CC   +   MISO_NI_HR

### **D.13.1.5 Intermediate Calculations for Determining MISO Revenue Inadequacy Uplift**

MISO_RT_HR_CG <u>Total MISO Real-Time Hourly Congestion Amount ($); the amount of</u> congestion dollars available from the Real-Time Energy and Operating Reserve Market.

= ΣMISO (   RT_ASSET_VOL   *   RT_LMP_CG   )   + ΣMISO ( RT_FIN_CG_HR )   + ΣMISO (   RT_NASSET_VOL   *   RT_LMP_CG   )   + 12 ΣMISO   [   (1/12) * (   (RT_PHYS_VOL_INTNETi – DA_PHYS_VOLNet) * _i_ = 1 RT_LMP_CG_INTi   )   ] + ΣMISO [   ( -1 )   *   DA_VSCHD   *   RT_LMP_CG   ] MISO_RT_POS_CG <u>Total MISO Real-Time Hourly Positive Congestion Amount ($); the</u> amount of positive congestion dollars available for JOA offset. = MAX (   0,   MISO_RT_HR_CG   ) MISO_RT_JOA <u>Total MISO Real-Time Hourly JOA Charges ($); the total hourly net</u> dollars collected by MISO for JOA seams coordinated dispatching. In the Real-Time Market, ISOs may request that MISO redispatch generation to relieve a constrained path. Likewise MISO can request other ISOs to redispatch to relieve a constrained path. Please refer to the previously defined calculation definition of this component. MISO_RT_JOA_AR <u>Net MISO Real-Time Hourly JOA Account Receivable ($); the total</u> hourly net dollars collected by MISO for JOA seams coordinated dispatching. = MIN (   0,   MISO_RT_JOA   )   *   ( -1 ) MISO_RT_JOA_AP <u>Net MISO Real-Time Hourly JOA Account Payable ($); the total hourly</u> net dollars paid by MISO for JOA seams coordinated dispatching. = MAX (   0,   MISO_RT_JOA   ) MISO_RT_HR_CG_FOR_JOA <u>Total MISO Real-Time Hourly Congestion Fund Available to Fund RealTime JOA Account Payable ($); represents the total available dollars for</u> funding JOA shortfalls. In the event this fund is not sufficient to fully fund the Real-Time JOA Accounts Payable, any additional funds are collected through the Real-Time Revenue Neutrality Uplift Charge Type. = MISO_RT_POS_CG   +   MISO_RT_JOA_AR MISO_RT_HR_CG_FOR_FTR <u>Total MISO Real-Time Hourly Congestion Fund Available to Real-Time Congestion Funds ($); an hourly total used in determining Real-Time</u> Congestion Funds for Allocation with the Real-Time Revenue Neutrality Uplift.. = MAX [  0 ,  (  MISO_RT_HR_CG_FOR_JOA  -  MISO_RT_JOA_AP  )  ]

MISO_RT_HR_CG_FND <u>Total MISO Real-Time Hourly Congestion Fund after JOA offset ($); the</u> total funding is the sum of all excess congestion funds where funding exceeded hourly FTR revenue allocation requirement, plus any Hour that had negative congestion. = MIN (   0 ,   MISO_RT_HR_CG   -   MISO_RT_POS_CG   )   + MISO_RT_HR_CG_FOR_FTR *^MISO_LOSS_SURPLUS <u>Hourly MISO Loss Surplus Amount ($); the total hourly loss dollars</u> available for distribution. This value is rounded to the nearest cent. Please refer to the previously defined calculation definition of this component. MISO_LOSS_MLC <u>Total Hourly Asset MLC for all MISO ($); this value represents the</u> aggregated cost of losses in all of MISO. Please refer to the previously defined calculation definition of this component. MISO_LOSS_DIST_UPLIFT <u>Total MISO Hourly Loss Distribution Uplift ($); whenever the estimated</u> cost of marginal losses by the Load within a given Loss Pool does not exceed the cost of Marginal Losses of its generation and imports, no Marginal Losses Surplus are allocated to the Loss Pool. If all the Loss Pools within MISO are not allocated any Marginal Losses Surplus, then this amount must be uplifted to AOs. = IF ( MISO_LOSS_MLC = 0 , MISO_LOSS_SURPLUS, 0 ) MISO_ASM_RI_UPLIFT <u>Total MISO Ancillary Services Revenue Inadequacy Uplift ($); a positive</u> amount represents a surplus of revenue whereas a negative amount represents a shortfall.

= ΣAO ( DA_ASM_REG ) + ΣAO ( RT_ASM_REG ) + ΣAO ( DA_ASM_SPIN ) + ΣAO ( RT_ASM_SPIN ) + ΣAO ( DA_ASM_SUPP ) + ΣAO ( RT_ASM_SUPP ) + ΣAO ( DA_ASM_STR ) + ΣAO ( RT_ASM_STR ) + ΣAO ( RT_ASM_REG_DIST ) + ΣAO (RT_ASM_SPIN_DIST ) + ΣAO ( RT_ASM_SUPP_DIST ) + ΣAO ( RT_ASM_STR_DIST ) – MISO_EDEDC_REG_UPLIFT + MISO_MIL_COMP_UPL

*^RI_UPLIFT

<u>Total MISO Hourly Revenue Inadequacy Uplift ($); Represents the total</u> Day-Ahead and Real-Time Revenue Inadequacy that did not get funded from congestion that must be uplifted to AOs.

= [   (   MISO_DA_RI   +   MISO_RT_RI   +   MISO_RT_HR_CG_FND  + MISO_ASM_RI_UPLIFT   )   *   ( -1 )   ]   +   MISO_LOSS_DIST_UPLIFT

### **D.13.2 Joint Operating Agreement Uplift**

JOAs are arrangements with MISO and bordering ISOs that enable one ISO on an hourly basis to request the other to re-dispatch to relieve, or make available, additional transmission flowgate capacity for use by the requesting ISO. There are hours when it may be more economical for a bordering ISO to make additional flowgate capacity available then it is for an ISO to re-dispatch its own Resources. This capability is available in both the Day-Ahead and Real-Time Markets, but it works slightly differently between the two markets. The costs incurred to re-dispatch is paid for by the ISO that utilized the additional capacity.

For the Day-Ahead Market, either ISO can request from the other additional flowgate capacity. Both ISOs will coordinate their requests when they are solving for their DayAhead Markets. When this occurs, it is expected that the flowpath will be bound and congestion will occur across the flow path. The responding ISO will bill the requesting ISO the amount of megawatt capacity made available multiplied by the shadow price the flowgate. The shadow price of the flowgate is equal to the per megawatt cost to redispatch generation to make available the additional flowgate capacity. For MISO, any funds received for Day-Ahead Market coordination will be added to the Day-Ahead Congestion Fund and any funds paid will reduce the Day-Ahead Congestion Fund. If during an Hour there are not sufficient funds in the Day-Ahead Congestion Fund to pay for requested additional flowgate capacity, the additional funds are collected as an uplift in this charge type. For specific information on the impact of Day-Ahead JOA charges and credits to the Day-Ahead Congestion Fund, please refer to the FTR Hourly Allocation Amount Charge Type.

For the Real-Time Market, only the monitoring flowgate ISO can request additional flowgate capacity. The JOA defines for each flowgate who is designated as the monitoring ISO. When a monitoring ISO requests additional capacity, the responding ISO bills the requesting ISO the capacity made available multiplied by the shadow price

of the flowgate. If a responding ISO has its flowgate capacity less than its designated limit and the requesting ISO is also less than their designated limit, then the responding ISO pays the requesting ISO the capacity difference between the requestor's limit and the requestor's actual flowgate volume multiplied by the requesting ISO's shadow price. For MISO, any funds received for Real-Time coordination will be added to the RealTime Congestion Fund and any funds paid will reduce the Real-Time Congestion Fund. If during an Hour there are not sufficient funds in the Real-Time Congestion Fund to pay for requested additional flowgate capacity, the additional funds are collected as uplift in this charge type.

### **D.13.2.1**

MISO_DA_SP

### **Calculation Inputs for the Day-Ahead Portion of MISO JOA Uplift**

<u>Hourly MISO Day-Ahead Shadow Price for a single Flowgate ($/MWh);</u> the Day-Ahead Energy Market clearing price for a Flowgate is equivalent to the cost of congestion across the defined flowgate per MWh. There are many flowgates between MISO and Counter Party ISOs. Each Flowgate will have a unique Shadow Price per Hour.

CP_DA_SP

<u>Hourly Counter Party ISO Day-Ahead Shadow Price for a single Flowgate ($/MWh); the Day-Ahead Energy and Operating Reserve</u> Market clearing price for a Flowgate is equivalent to the cost of congestion across the defined flowgate per MWh. There are many flowgates between MISO and Counter Party ISOs. Each Flowgate will have a unique Shadow Price per Hour.

DA_MW_RESPONSE

<u>Hourly MWh Adjustment to a Day-Ahead MISO Firm Flow Entitlement (FFE) Flowgate (MWh); a positive value indicates that MISO requested</u> additional FFEs and a negative value indicates that the Counter Party ISO requested additional FFEs. A party can only request additional FFE, they cannot request a reduction in FFE.

### **D.13.2.2 Intermediate Calculations for Determining Day-Ahead Portion of MISO JOA Uplift**

IF

The “IF” logical statement is a conditional test and returns one value if a condition you specify evaluates to TRUE and another value if it evaluates to FALSE. { An example of the IF ( logical_test, THEN value_if_true, ELSE value_if_false) }

DA_JOA_FG

<u>Single Hour Day-Ahead Flowgate Charge or Credit for MISO ($); the</u> charge or credit resulting from a Day-Ahead JOA coordination event. A positive value indicates a charge to MISO; a negative value represents a credit to MISO. The shadow price of the party that is reducing their FFE is always used to determine the cost of the response. = IF (   DA_MW_RESPONSE   <   0 ,   THEN  MISO_DA_SP ,  ELSE CP_DA_SP   )   *   DA_MW_RESPONSE

MISO_DA_JOA

<u>Hourly MISO Day-Ahead JOA ($); the total MISO Day-Ahead cost for all</u> JOA flowgates for a single Hour. A positive amount represents a net payable for MISO while a negative value represents a net receivable for MISO. = ΣJOA-FG DA_JOA_FG

### **D.13.2.3 Calculation Inputs for the Real-Time Portion of MISO JOA Uplift**

MISO_RT_SP

<u>Hourly MISO Real-Time Shadow Price for a single Flowgate ($/MWh);</u> the Real-Time Energy and Operating Reserve Market clearing price for a Flowgate is equivalent to the cost of congestion across the defined flowgate per MWh. There are many flowgates between MISO and Counter Party ISOs. Each Flowgate will have a unique Shadow Price per Hour.

CP_RT_SP

<u>Hourly Counter Party ISO Real-Time Shadow Price for a single Flowgate</u> ($/MWh); the Real-Time Energy and Operating Reserve Market clearing price for a Flowgate is equivalent to the cost of congestion across the defined flowgate per MWh. There are many flowgates between MISO and Counter Party ISOs. Each Flowgate will have a unique Shadow Price per Hour.

DA_MW_RESPONSE

<u>Hourly MWh Adjustment to a Day-Ahead MISO FFE Flowgate (MWh); a</u> positive value indicates that MISO requested additional FFEs and a negative value indicates that the Counter Party ISO requested additional FFEs. Please refer to the previously defined calculation definition of this component.

MISO_RT_MF

<u>Hourly MISO Real-Time Energy and Operating Reserve Market Flow for a Flowgate (MWh); this value is the actual megawatt flow that occurred</u> across the flowgate for an Hour.

CP_RT_MF <u>Hourly Counter Party ISO Real-Time Energy and Operating Reserve Market Flow for a Flowgate (MWh); this value is the actual megawatt</u> flow that occurred across the flowgate for an Hour. CP_FFE <u>ISO Counter Party FFE for a Flowgate (MWh); the allowable flowgate</u> capacity for the ISO.

MISO_FFE <u>MISO FFE for a Flowgate (MWH); the allowable flowgate capacity for</u> MISO.

RTO_MON

<u>Real-Time Flowgate Monitoring ISO ("MISO" or "PJM"); every flowgate</u> has a designated ISO as the monitoring party. This value designates the monitoring ISO.

### **D.13.2.4 Intermediate Calculations for Determining Real-Time Portion of MISO JOA Uplift**

MISO_RT_JOA <u>Hourly MISO Real-Time JOA ($); the total MISO Real-Time cost for all</u> JOA flowgates for a single Hour. A positive amount represents a net payable for MISO while a negative value represents a net receivable for MISO.

= ΣJOA-FG (

if(MON_RTO = “MISO”,

Then if ( 0 > (CP_FFE + DA_MW_RESPONSE) > CP_RT_MF ,

Then if (CP_RT_MF > (CP_FFE + DA_MW_RESPONSE), Then if ((CP_FFE + DA_MW_RESPONSE) < 0 < CP_RT_MF, Then if ((CP_FFE + DA_MW_RESPONSE) < CP_RT_MF < 0, Then if ( (CP_FFE + DA_MW_RESPONSE) < 0 = CP_RT_MF, Then if ( 0 < CP_RT_MF < (CP_FFE + DA_MW_RESPONSE), Then if ( CP_RT_MF < 0 < (CP_FFE + DA_MW_RESPONSE), Then (((CP_FFE + DA_MW_RESPONSE) – CP_RT_MF) * CP_SP), Else (((CP_FFE + DA_MW_RESPONSE) – CP_RT_MF) * CP_SP), End if ), Else ( 0 ), End if ), Else ( 0 ), End if ), Else (CP_RT_MF * MISO_SP), End if ), Else ((CP_RT_MF – (CP_FFE + DA_MW_RESPONSE)) * MISO_SP), End if ),

Else (((CP_FFE + DA_MW_RESPONSE) – CP_RT_MF) * CP_SP), End if ),

= if ( MON_RTO <> “MISO”, Then if ( 0 > (MISO_FFE + DA_MW_RESPONSE) > MISO_RT_MF, Then if (MISO_RT_MF > (MISO_FFE + DA_MW_RESPONSE), Then if ((MISO_FFE + DA_MW_RESPONSE) < 0 < MISO_RT_MF, Then if ((MISO_FFE + DA_MW_RESPONSE) < MISO_RT_MF < 0, Then if ( (MISO_FFE + DA_MW_RESPONSE) < 0 = MISO_RT_MF, Then if ( 0 < MISO_RT_MF < (MISO_FFE + DA_MW_RESPONSE), Then if ( MISO_RT_MF < 0 < (MISO_FFE + DA_MW_RESPONSE), Then (((MISO_FFE + DA_MW_RESPONSE) – MISO_RT_MF) * MISO_SP), Else (((MISO_FFE + DA_MW_RESPONSE) – MISO_RT_MF) * MISO_SP), End if ), Else ( 0 ), End if ), Else ( 0 ), End if ), Else (MISO_RT_MF * CP_SP), End if ), Else ((MISO_RT_MF – (MISO_FFE + DA_MW_RESPONSE)) * CP_SP), End if ), Else (((MISO_FFE + DA_MW_RESPONSE) – MISO_RT_MF) * MISO_SP), End if ),

)

MISO_RT_JOA_AP <u>Hourly MISO Real-Time JOA Accounts Payable ($); the total MISO</u> accounts payable for all JOA flowgates for a single Hour. = IF (   MISO_RT_JOA    >   0 ,   THEN   MISO_RT_JOA ,   ELSE   0   )

MISO_RT_JOA_AR

<u>Hourly MISO Real-Time JOA Accounts Receivable ($); the total MISO</u> accounts receivable for all JOA flowgates for a single Hour. = IF {   MISO_RT_JOA    <   0 ,   THEN   [   MISO_RT_JOA   *   ( -1 )   ] , ELSE   0   }

### **D.13.2.5 Intermediate Calculations for Determining MISO JOA Uplift**

MISO_DA_HR_CG_FOR_JOA <u>Total MISO Day-Ahead Hourly Congestion Fund Available to Fund DayAhead JOA Account Payable ($); represents the total available dollars</u> for funding JOA shortfalls. In the event this fund is not sufficient to fully

ADM-01

fund the Day-Ahead JOA Accounts Payable, any additional funds are collected through the Day-Ahead Revenue Neutrality Uplift Charge Type. Please refer to the previously defined calculation definition of this component.

MISO_DA_JOA_UPLIFT <u>Total MISO Day-Ahead Hourly JOA Uplift ($); Represents the amount of</u> JOA accounts payable that did not get funded from the Day-Ahead Congestion Fund that must be uplifted to AOs. = MAX [   0 ,    (   MISO_DA_JOA_AP   - MISO_DA_HR_CG_FOR_JOA   )   ] MISO_RT_HR_CG_FOR_JOA <u>Total MISO Real-Time Hourly Congestion Fund Available to Fund RealTime JOA Account Payable ($); represents the total available dollars for</u> funding JOA shortfalls. In the event this fund is not sufficient to fully fund the Real-Time JOA Accounts Payable, any additional funds are collected through the Real-Time Revenue Neutrality Uplift Charge Type. Please refer to the previously defined calculation definition of this component. MISO_RT_JOA_UPLIFT <u>Total MISO Real-Time Hourly JOA Uplift ($); Represents the amount of</u> JOA Accounts Payable that did not get funded from the Real-Time Congestion Fund that must be uplifted to AOs. = MAX [  0 ,  (  MISO_RT_JOA_AP  -  MISO_RT_HR_CG_FOR_JOA  )  ] *^JOA_MISO_UPLIFT <u>Total MISO Hourly Revenue JOA Uplift ($); Represents the total Day-</u> Ahead and Real-Time JOA that did not get funded from congestion that must be uplifted to AOs. = MISO_DA_JOA_UPLIFT   +   MISO_RT_JOA_UPLIFT

### **D.13.3 Option B Grandfathered Agreement Financial Schedule Congestion Rebate Distribution Amount Uplift**

The Real Time GFAOB Congestion Rebate Distribution Amount represents the congestion rebates that were not funded from MISO held Option B FTRs.

GFAOB Transactions are charged the Marginal Cost of Congestion of the LMP per the Day-Ahead FBT Congestion Amount (DA_FIN_CG) charge type. The charges are rebated to the AO per the Day-Ahead Congestion Rebate on GFAOBs Amount (DA_GFAOB_RBT_CG) charge type. The congestion charge rebate is primarily funded through MISO held FTRs revenues representing the Option B (GFA or ECCH) transaction volume. Any funding shortfall is collected from AOs in this uplift.

For additional information on GFAOBs Congestion Rebates, please refer to the Market Settlements BPM _._

### **D.13.3.1 Calculation Inputs for MISO_RT_GFAOB_DIST**

There are no calculation inputs.

### **D.13.3.2 Intermediate Calculations for MISO_RT_GFAOB_DIST**

MISO_OB_FTR_TARG_CR

<u>Total Hourly Option B FTR Target Credit Allocation Amount for MISO Held Option B FTRs ($); this value represents the total target hourly FTR</u> credits for MISO held Option B FTRs provided there are sufficient congestion dollars available. Please refer to the previously defined calculation definition of this component.

FTR_HR_ALC_FCT

<u>Hourly MISO FTR Allocation Factor (factor); this factor determines on an</u> hourly basis the pro rata payout of collected congestion dollars divided by the total target FTR credits for the same hour. A factor of one indicates that there was sufficient congestion to fully fund all FTRs for the hour. Please refer to the previously defined calculation definition of this component.

DA_GFAOB_RBT_CG_HR <u>Hourly Day-Ahead Congestion Rebate on GFAOB Transaction Amount</u> ($); The result represents the AO's total hourly rebate of charges and credits per Commercial Pricing Node that were assessed in the DayAhead FBT Congestion Amount on Option B Transactions. Please refer to the previously defined calculation definition of this component.

MISO_GFAOB_RBT_CG <u>Hourly MISO GFAOB Congestion Rebates ($); the total of all congestion</u> dollars rebated on Option B Grandfathered Day-Ahead Transactions per Hour. = ΣMISO ( DA_GFAOB_RBT_CG_HR )

*^MISO_RT_GFAOB_DIST <u>Hourly Real Time GFAOB Congestion Rebate Distribution Amount ($);</u> the total amount needed to fund the Day-Ahead GFAOB Transaction congestion rebates that did not get funded from MISO held FTRs. This amount is limited so that excess congestion is not distributed through this charge type. = MAX {   0 ,   [   ( -1 )   *   MISO_GFAOB_RBT_CG   ]   - [   ( -1 )   *   FTR_HR_ALC_FCT   *   MISO_OB_FTR_TARG_CR ]   }

### **D.13.4 Carved-Out Grandfathered Agreement Congestion Rebate Distribution Amount Uplift**

The Real Time Carved-Out GFA Congestion Rebate Distribution Amount (MISO_RT_GFACO_DIST) represents the congestion rebates that were not funded from MISO held Carved-Out FTRs.

Day-Ahead Carved-Out GFA Transactions are charged the Marginal Cost of Congestion of the LMP per the Day-Ahead FBT Congestion Amount (DA_FIN_CG) charge type. The charges are rebated to the AO per the Day-Ahead Congestion Rebate on CarvedOut GFAs Amount (DA_GFACO_RBT_CG) charge type. The congestion charge rebate is primarily funded through MISO held FTRs revenues representing the Carved-Out GFA volume. Any funding shortfall is collected from AOs in this uplift.

Real-Time Carved-Out GFA Transactions are charged the Marginal Cost of Congestion of the LMP per the Real-Time FBT Congestion Amount (RT_FIN_CG) charge type. The charges are rebated to the AO per the Real-Time Congestion Rebate on Carved-Out GFAs Amount (DA_GFACO_RBT_CG) charge type. The congestion charge rebate is primarily funded through MISO held FTRs revenues representing the Carved-Out GFA volume. Any funding shortfall is collected from AOs in this uplift.

For additional information on Carved-Out GFAs Transactions, please refer to the Market Settlements BPM _._

### **D.13.4.1 Calculation Inputs for MISO_RT_GFACO_DIST**

There are no calculation inputs.

### **D.13.4.2 Intermediate Calculations for MISO_RT_GFACO_DIST**

MISO_CO_FTR_TARG_CR

<u>Total Hourly Carved-Out FTR Target Credit Revenue Allocation Amount for MISO Held Carved-Out FTRs ($); this value represents the total</u> target hourly FTR credits for MISO held Carved-Out FTRs provided there are sufficient congestion dollars available. Please refer to the previously defined calculation definition of this component.

FTR_HR_ALC_FCT <u>Hourly MISO FTR Allocation Factor (factor); this factor determines on an</u> hourly basis the pro rata payout of collected congestion dollars divided by the total target FTR credits for the same Hour. A factor of one indicates that there was sufficient congestion to fully fund all FTRs for the Hour. Please refer to the previously defined calculation definition of this component. DA_GFACO_RBT_CG_HR <u>Hourly Day-Ahead Congestion Rebate on Carved-Out GFA Transaction Amount ($); the result represents the AO's total hourly rebate of charges</u> and credits per Commercial Pricing Node that were assessed in the DayAhead FBT Congestion Amount on Carved-Out GFA Transactions. Please refer to the previously defined calculation definition of this component. MISO_DA_GFACO_RBT_CG <u>Hourly MISO Day-Ahead Carved-Out GFA Congestion Rebates ($); the</u> Day-Ahead total of all congestion dollars rebated on Carved-Out Grandfathered Day-Ahead Transactions per Hour. = ΣMISO ( DA_GFACO_RBT_CG_HR ) RT_GFACO_RBT_CG_HR <u>Hourly Real-Time Congestion Rebate on Carved-Out GFA Transaction Amounts ($); this calculation is performed for Commercial Pricing Nodes</u> where the AO has Real-Time Carved-Out GFA Transactions. The result represents the AO's total hourly congestion rebate of charges and credits that were assessed in the Real-Time FBT Congestion Amount charge type related to Real-Time Carved-Out GFA Transactions. Please refer to the previously defined calculation definition of this component.

MISO_RT_GFACO_RBT_CG <u>Hourly MISO Real-Time Carved-Out GFA Congestion Rebates ($); the</u> Real-Time total of all congestion dollars rebated on Carved-Out Grandfathered Real-Time Transactions per Hour.

= ΣMISO ( RT_GFACO_RBT_CG_HR )

^*MISO_RT_GFACO_DIST <u>Hourly Total Carved-Out GFA Congestion Rebate Distribution Amount</u> ($); the total amount needed to fund the Day-Ahead and Real-Time Carved-Out GFA Transaction congestion rebates that did not get funded from MISO held Carved-Out FTRs. This amount is limited so that excess congestion is not distributed through this charge type.

- = MAX {   0 ,   [   ( -1 )   *   (   MISO_DA_GFACO_RBT_CG   + MISO_RT_GFACO_RBT_CG   )   ]   -

[   ( -1 )   *   FTR_HR_ALC_FCT   *   MISO_CO_FTR_TARG_CR ]   }

### **D.13.5 Real-Time Revenue Sufficiency Guarantee Make Whole Payments Second Pass Distribution Uplift**

The Real-Time (RT) Revenue Sufficiency Guarantee (RSG) Make Whole Payment (MWP) Second Pass Distribution Uplift is the secondary funding mechanism for the RT RSG MWP Amount credited to AOs.

RT RSG Second Pass distribution is used to fund RT RSG MWPs attributable to Transmission De-rates and Topology Adjustments, Intra-Hour Demand Changes, and any residual amount not otherwise attributable to the two aforementioned reasons or collected via RT RSG MWP First Pass distribution. The total Real-Time RSG Second Pass Distribution Amount Uplift is collected from AOs based on their Real-Time LRS in this charge type.

### **D.13.5.1 Calculation Inputs for MISO_RT_RSG_DIST2**

CANCEL_FL <u>Hourly Real-Time Unit Commitment Cancellation Flag (flag); represents if</u> a given RAC commitment has been cancelled by MISO. ‘Y’ means yes and ‘N’ means no.

RT_RSG_ASSET_CR_HR <u>Hourly Real-Time RSG Credit Amount for a Generation Resource asset</u> ($); this is the hourly credit amount that a Generation Resource receives for the Real-Time Energy and Operating Reserve Market.

*RT_RSG_DIST1_HR <u>Hourly Real-Time RSG First Pass Distribution Amount ($); for an AO.</u> Please refer to the description of RT_RSG_DIST1 in this document for more details about this determinant.

### **D.13.5.2 Intermediate Calculations for MISO_RT_RSG_DIST2**

*MISO_RT_RSG_DIST1 <u>Hourly MISO Real-Time RSG First Pass Distribution Amount ($);</u>

represents the sum of all RSG First Pass Distribution Amounts charged to all AOs.

- = ∑MISO ( RT_RSG_DIST1_HR )

*MISO_RT_RSG_MWP <u>Hourly MISO Real-Time RSG MWPs Total Amount ($); represents the</u> sum of all Real-Time RSG Make-Whole Payments, excluding commitment cancellations. =∑ MISO (  IF CANCEL_FL = ‘Y’ THEN 0,  ELSE RT_RSG_ASSET_CR_HR   )

*MISO_RT_RSG_MWP_CNCL <u>Hourly Real-Time RSG MWP Amount ($); for an AO. The result is</u> rounded to the nearest cent. This amount represents the total amount for the Operating Hour paid to units whose commitments were subsequently cancelled. = ∑MISO ( IF CANCEL_FL = ‘Y’ THEN RT_RSG_ASSET_CR_HR , ELSE 0  ) *^MISO_RT_RSG_DIST2 <u>Hourly MISO Real-Time RSG Second Pass Distribution Uplift Amount</u> ($); the hourly amount is only calculated when total Make Whole Payments exceed the amount which can be distributed via the first pass charge type (RT_RSG_DIST1).

- =  [ MISO_RT_RSG_MWP *  ( -1 ) ]  -  MISO_RT_RSG_DIST1   + [ MISO_RT_RSG_MWP_CNCL *  ( -1 ) ]

### **D.13.6 Real Time Contingency Reserve Deployment Failure Charge Uplift Amount**

The Real-Time Contingency Deployment Failure Charge Uplift Amount represents the offsetting credits to the Revenue Neutrality Uplift Charge Type funded by the charges incurred by Resources that fail to deploy Contingency Reserves at or above the Contingency Reserve Deployment Instruction. The mentioned charge to generation consists in the Real-Time Contingency Deployment Failure Charge Amount (RT_ASM_CRDFC).

### **D.13.6.1 Calculation Inputs for MISO_CRDFC_UPLIFT**

*MISO_CRDFC_UPLIFT <u>Hourly Real-Time Contingency Response Deployment Failure Uplift Amount ($); this represents the total funds collected through the</u> RT_ASM_CRDFC Charge Type from all AOs.

### **D.13.6.2 Intermediate Calculations for MISO_CRDFC_UPLIFT**

There are no intermediate calculations.

### **D.13.7 Price Volatility Make-Whole Payment Uplift**

The Real-Time Price Volatility Make-Whole Payment Uplift Amount represents the charges to the Revenue Neutrality Uplift Charge Type used to fund the credits received

by Resources through the Real Time Price Volatility Make-Whole Payment Amount Charge Type (RT_PV_MWP).

### **D.13.7.1 Calculation Inputs for MISO_PV_MWP_UPLIFT**

*MISO_PV_MWP_UPLIFT <u>Hourly Real-Time Price Volatility Make-Whole Payment Uplift Amount</u> ($); this represents the total funds collected through the RT_PV_MWP Charge Type from all AOs.

### **D.13.7.2 Intermediate Calculations for MISO_PV_MWP_UPLIFT**

There are no intermediate calculations.

### **D.13.8 Demand Response Compensation Uplift**

The Real-Time Demand Response Compensation Uplift is the secondary funding mechanism for the Demand Response Allocation Uplift Amount credited to AOs.

Demand Response Compensation Uplift represents the compensation amount not recovered from the Demand Response Allocation Uplift (RT_DRR_UPL). The total Demand Response Compensation Uplift is collected from AOs based on their RealTime LRS in this charge type (MISO_DRR_COMP_UPL).

**D.13.8.1 Calculation Inputs for MISO_DRR_COMP_UPL**

DRR_COMP_ZN <u>Demand Response Resource Compensation by Reserve Zone: For each</u> Reserve Zone, the Hourly Demand Response Resource Compensation.

DRR_INJ_ZN

<u>Demand Response Reserve Zone Actual Injection Volume (MWh); for a</u> Reserve Zone with Demand Response Resource. The result represents the Actual Energy Injection Volume for all DRRs in a Reserve Zone

ZN_RT_EN_PUR_VOLZN <u>Hourly Real-Time Energy Purchases Volume for a Reserve Zone (MWh);</u>

### **D.13.8.2 Intermediate Calculations for MISO_DRR_COMP_UPL**

*MISO_DRR_COMP_UPL

<u>Hourly MISO Real-Time Demand Response Compensation Uplift ($); the</u> hourly amount is only calculated when total Demand Response compensation amount exceeds the amount which can be distributed via the first pass charge type (RT_DRR_UPL).

= ∑ DRR_COMP_ZN * { 1 - MIN [ ABS( ZN_RT_EN_PUR_VOLZN

##### / DRR_INJ_ZN) , 1 ] }

### **D.13.9 Real-Time Total Mileage Uplift**

The Real-Time Total Mileage Uplift is the funding mechanism for the Additional Regulation Mileage Uplift Amount credited to AOs though Real Time Regulation Amount (RT_ASM_REG) and the amount charged to AOs through RT_ASM_EXE_DFE_DEP for Failure Mileage Performance Test.

### **D.13.9.1 Calculation Inputs for MISO_TOT_MIL_UPL**

*ADD_REG_MIL_VOL

<u>Additional Regulation Mileage Volume (MWh); at a Commercial Pricing</u> Node. The amount of Target Regulation Mileage above the Hourly RealTime Cleared Regulating Reserve.

*MISO_EDEDC_FMPT_UPL <u>Hourly Real-Time Excessive/Deficient Energy Deployment Charge Uplift Amount for Failure Regulating Mileage Performance Test ($); The total</u> amount collected through the RT_ASM_EXE_DFE_DEP Charge Type from all AOs for Failure Mileage Performance Test (RT_ASM_EXE_DFE_DEP_MIL_HR).

*RT_REG_MIL_MCP

<u>Real-Time Regulation Mileage Market Clearing Price ($/MW); at a</u> Commercial Pricing Node.

**D.13.9.2 Intermediate Calculations for MISO_TOT_MIL_UPL**

*MISO_FMPT_UPL <u>Hourly MISO Real-Time Failure Mileage Performance Test Uplift ($). The</u> amount collected through the Failure Mileage Performance Test (RT_ASM_EXE_DFE_DEP_MIL_HR) in RT_ASM_EXE_DFE_DEP. = (-1) * MISO_EDEDC_FMPT_UPL

*MISO_MIL_COMP_UPL <u>Hourly MISO Real-Time Mileage Compensation Uplift ($). This is the</u> compensation to Resources that provide frequency regulation service based on MISO Instructions.

- = ∑ MISO (ADD_REG_MIL_VOLCN * RT_REG_MIL_MCPCN)

*MISO_TOT_MIL_UPL <u>Hourly MISO Real-Time Mileage Uplift ($). The sum of MISO Real-Time</u> Failure Mileage Performance Test Uplift and MISO Real-Time Mileage Compensation Uplift.

= MISO_FMPT_UPL + MISO_MIL_COMP_UPL

### **D.13.10 Ramp Capability Distribution Uplift**

The Ramp Capability Distribution Uplift is the funding mechanism for the Day-Ahead Ramp Capability Amount and Real-Time Ramp Capability Amount credited to AOs.

The total Ramp Capability Distribution Uplift is collected from AOs based on their RealTime LRS in this charge type.

### **D.13.10.1 Calculation Inputs for MISO_RC_DIST**

DA_RC_AMT_HR

<u>Hourly Day-Ahead Ramp Capability Amount ($); Please refer to the</u> description of DA_RC_AMT in this document for more details about this determinant.

RT_RC_AMT_HR

<u>Hourly Real-Time Ramp Capability Amount ($); Please refer to the</u> description of RT_RC_AMT in this document for more details about this determinant.

### **D.13.10.2 Intermediate Calculations for MISO_RC_DIST**

*^MISO_RC_DIST

<u>Hourly MISO Ramp Capability Distribution Uplift ($); the hourly amount is</u> the sum of the Hourly Day-Ahead Ramp Capability Amounts and Hourly Real-Time Ramp Capability Amount.

= ∑Hour (DA_RC_AMT_HR, RT_RC_AMT_HR)

### **D.13.11 Real Time Short-Term Reserve Deployment Failure Charge Uplift Amount**

The Real-Time Short-Term Reserve Deployment Failure Charge Uplift Amount represents the offsetting credits to the Revenue Neutrality Uplift Charge Type funded by the charges incurred by Resources that fail to deploy Short-Term Reserves at or above the Economic Minimum Dispatch within the Short-Term Reserve Depeployment Period. The mentioned charge to generation consists in the Real-Time Short-Term Reserve Deployment Failure Charge Amount (RT_ASM_STRDFC).

### **D.13.11.1 Calculation Inputs for MISO_STRDFC_UPLIFT**

*MISO_STRDFC_UPLIFT <u>Hourly Real-Time Short-Term Reserve Deployment Failure Uplift Amount</u> ($); this represents the total funds collected through the RT_ASM_STRDFC Charge Type from all AOs.

### **D.13.11.2 Intermediate Calculations for MISO_STRDFC_UPLIFT**

There are no intermediate calculations.

### **D.13.12 Calculation Inputs for RT_RNU**

*RT_PHYSBuyer

<u>Hourly Real-Time PBT Volume where the AO is the Buyer (MWh); a</u> Buyer is defined as an AO that receives energy from MISO, at a MISO defined Interface Commercial Pricing, for export out of MISO.

- *RT_PHYSSeller

**D.13.12.1**

*^RI_UPLIFT

<u>Hourly Real-Time PBT Volume where the AO is the Seller (MWh); a</u> Seller is defined as an AO that supplies energy to MISO, at a MISO defined Interface Commercial Pricing Node, for import into MISO.

### **Intermediate Calculations for RT_RNU**

<u>Total MISO Hourly Revenue Inadequacy Uplift ($); Represents the total</u> Day-Ahead and Real-Time Revenue Inadequacy that did not get funded from congestion that must be uplifted to AOs. Please refer to the previously defined calculation definition of this component.

*^JOA_MISO_UPLIFT

<u>Total MISO Hourly Revenue JOA Uplift ($); Represents the total Day-</u> Ahead and Real-Time JOA that did not get funded from congestion that must be uplifted to AOs. Please refer to the previously defined calculation definition of this component.

*^MISO_RT_GFAOB_DIST

<u>Hourly Real Time GFAOB Congestion Rebate Distribution Amount ($);</u> the total amount needed to fund the Day-Ahead GFAOB Transaction congestion rebates that did not get funded from MISO held FTRs. Please refer to the previously defined calculation definition of this component.

^MISO_RT_GFACO_DIST

<u>Hourly Total Carved-Out GFA Congestion Rebate Distribution Amount</u> ($); the total amount needed to fund the Day-Ahead and Real-Time Carved-Out GFA Transaction congestion rebates that did not get funded from MISO held Carved-Out FTRs. Please refer to the previously defined calculation definition of this component.

*^MISO_RT_RSG_DIST2

<u>Hourly MISO Real-Time RSG Second Pass Distribution Uplift Amount</u> ($); the hourly amount is only calculated when MISO Real-Time committed volume exceeds the total MISO Real-Time RSG Distribution Volume. Please refer to the previously defined calculation definition of this component.

*^MISO_RC_DIST <u>Hourly MISO Ramp Capability Distribution Uplift ($); the hourly amount is</u> the sum of the Hourly Day-Ahead Ramp Capability Amounts and Hourly Real-Time Ramp Capability Amount. MISO_RT_RNU <u>MISO Hourly Revenue Neutrality Adjustment Credit or Charge Amount</u> ($); the total hourly Revenue Neutrality Amount to be dispersed to AOs. =   RI_UPLIFT   +   JOA_MISO_UPLIFT   +   MISO_RT_RSG_DIST2   + MISO_RT_GFAOB_DIST   +   MISO_RT_GFACO_DIST   + MISO_CRDFC_UPLIFT   +   MISO_PV_MWP_UPLIFT   + MISO_DRR_COMP_UPL + MISO_TOT_MIL_UPL + MISO_RC_DIST + MISO_STRDFC_UPLIFT N_GFA_ARC <u>Hourly Real-Time Billable Schedule less Grandfathered Agreement Transaction Volume and Real-Time ARC Adjustment (MWh); please</u> refer to the previously defined calculation definition of this component. RT_PHYS_EXP <u>Hourly Total Real-Time Physical Export Volume for an AO (MWh); the</u> daily sum of PBT export volumes originating inside of MISO, excluding EAR Export Schedules and CTS transactions. Each transaction is evaluated on its own and then summed per AO. Note that the following equation nets out physical schedule imports and wheel through transactions. This total results in the exclusion of wheel through transactions and imports. = ΣAO -  Transactions (   MAX {   [IF RT_PHYS_TYPE = ‘CTS’ THEN 0 ELSE RT_PHYSBuyer]   +   [   RT_PHYSSeller   *   ( -1 )   ] ,   0   }   ) AO_LRS_VOL <u>Hourly AO Total LRS Volume (MWh); represents the total load volume</u> including physical exports (Wheel-Out transactions) out of MISO for an AO. Physical exports do not include pseudo tie schedules or Carved-Out Grandfather Agreement Transactions. = ΣAO [   IF (   N_GFA_ARC   >   0 ,   THEN   N_GFA_ARC ,   ELSE   0   ) ]   +   RT_PHYS_EXP *^MISO_LRS_FCTAO <u>AO to MISO LRS Factor (factor); the ratio of an AO’s total positive meter</u> volumes (Load) divided by MISO total. The result is an hourly factor per AO that is rounded to eight decimal places. = AO_LRS_VOL   /   MISO ( AO_LRS_VOL )

### **D.13.12.2 Charge Type Calculation for RT_RNU**

- *^RT_RNU _HR

<u>Hourly Real-Time Revenue Neutrality Uplift Amount for an AO ($); the</u> result is rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement. = MISO_LRS_FCTAO   *   MISO_RT_RNU

- *RT_RNU

<u>Daily Real-Time Revenue Uplift Amount for an AO ($); the formula result</u> is displayed in dollars.

- = ΣH ( RT_RNU_HR )

## **D.14 Real-Time Revenue Sufficiency Guarantee First Pass Distribution Amount (RT_RSG_DIST1)**

The Real-Time Revenue Sufficiency Guarantee Make Whole Payment Amount (RT_RSG_MWP) is funded hourly by MISO primarily using the Real-Time RSG First Pass Distribution Amount (RT_RSG_DIST1) charge type.

The RT_RSG_MWP credits are the direct result of having insufficient Resources cleared in the Day-Ahead Energy and Operating Reserve Market to meet the requirements of the Real-Time Energy and Operating Reserve Market. The Day-Ahead process clears generation to meet the Load requirements bid into the Day-Ahead Energy and Operating Reserve Market. The RAC process commits additional Resources to meet Load and system conditions in the Real-Time Energy and Operating Reserve Market.

Deviation volume calculations are only performed for non-dispatchable units in bill determinants that contain the term “NDSP”. EAR Export Schedules are excluded from the deviation calculations for Physical Export Imbalance Volume. Coordinated Transaction Schedules (CTS) are excluded from the deviation calculations for Physical Import Imbalance Volumes and Physical Export Imbalance Volumes.

RT_RSG_DIST1 is comprised of three major bill determinant components:

- CMC_DIST – Constraint Management Charge Distribution Amount

- VLR_DIST – Voltage and Local Reliability Charge Distribution Amount

- DDC_DIST – Day-Ahead Deviation and Headroom Charge Distribution Amount

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the _Market Settlements BPM._

### **D.14.1 Calculation Inputs for RT_RSG_DIST1**

Intermediate Calculations used as inputs to other Intermediate Calculations are defined in the Intermediate Calculation sections of this Charge Type.

|*AC_ECON_MAX|Committed Economic Maximum Volume(MWh); represents the<br>economic maximum limit for a resource at the time of commitment.|
|---|---|
|*AC_ECON_MIN|Committed Economic Minimum Volume(MWh); represents the economic<br>minimum limit for a resource at the time of commitment.|
|ATC_CMC_TA_TDR_VOL|Hourly Active Transmission Constraint Management Charge Topology<br>Adjustment / Transmission De-rate Volume(MWh); represents the total<br>Megawatt volume of Topology Adjustments or Transmission De-rates for<br>a given Active Transmission Constraint.|
|CANCEL_FL|Hourly Real-Time Unit Commitment Cancellation Flag(flag); represents if<br>a given RAC commitment has been cancelled by MISO. ‘Y’ means yes<br>and ‘N’ means no.|
|*CCF|Constraint Contribution Factor(FCT); represents the impact that an<br>incremental increase or decrease in flow of one MW has on a given<br>Active Transmission Constraint. This factor is determined through an<br>analysis of relevant contingencies.|
|*CMC_ALC_FCT|Constraint Management Factor(FCT): represents the percentage that a<br>given MWP is attributable to a commitment made to manage an Active<br>Transmission Constraint.|
|DA_CMT_ST|Hourly Day-Ahead Commitment Status:for an Electric Storage<br>Resource. The commitment status as offered by the ESR in the Day-<br>Ahead Energy and Operating Reserve Market.|
|*DA_REG_VOL|Hourly Day-Ahead Cleared Regulation Volume(MWh);the amount of<br>Regulating Reserve cleared in the Day-Ahead Energy and Operating<br>Reserve Market by a qualified Resource.|
|*DA_PHYS|Hourly Day-Ahead Physical Schedule Volume (MWh); represents the<br>Import, Export, or Wheel Through volume for a Day-Ahead Physical<br>Schedule.|
|*DA_SCHD|Hourly Day-Ahead Asset Injection or Withdrawal Schedule Volume|
||(MWh); this hourly volume is the market cleared load bid or supply offer|

||volume by asset. Load bid volumes are represented as positive values;<br>supply offer volumes are represented as negative values.|
|---|---|
|*DA_SPIN_VOL|Hourly Day-Ahead Cleared Spinning Reserve Volume(MWh); the<br>amount of Spinning Reserve cleared in the Day-Ahead Energy and<br>Operating Reserve Market by a qualified Resource.|
|*DA_SUPP_VOL|Hourly Day-Ahead Cleared Supplemental Reserve Volume(MWh); the<br>amount of Supplemental Reserve cleared in the Day-Ahead Energy and<br>Operating Reserve Market by a qualified Resource.|
|*DA_STR_VOL|Hourly Day-Ahead Short-Term Reserve Volume(MWh); the amount of<br>Short-TermReserve cleared in the Day-Ahead Energy and Operating<br>Reserve Market for a qualified Resource.|
|*DA_VSCHD|Hourly Day-Ahead Net Virtual Schedule Volume(MWh); the Day-Ahead<br>Net Virtual Schedule Volume is the net market cleared Bid and Offered<br>Virtual Schedules by AO by Commercial Pricing Node. A positive volume<br>represents a net Load obligation and a negative volume represents a net<br>supply obligation.|
|*DEV_EXEMPT|Hourly RSG Distribution Liability Exemption Flag(flag); at a Commercial<br>Pricing Node. This binary nature (value of “Y” or “N”) data point results in<br>the elimination of RSG Distribution megawatt volume for this asset in<br>hours where DEV_EXEMPT = “Y.|
|*DEV_EXEMPT_PHYS|Hourly RSG Distribution Liability Exemption Flag(flag); for an AO, for a<br>specific Physical Schedule. This binary nature (value of “Y” or “N”) data<br>point results in the elimination of RSG Distribution megawatt volume for<br>this Physical Schedule in hours where DEV_EXEMPT_PHYS = “Y”.|
|*DFE|Hourly Deficient Resource Energy Volume(MWh); for an AO at a<br>Commercial Pricing Node. This value represents the energy output of a<br>Resource below the Deficient Energy threshold. The DFE volume is<br>always presented as a positive value.|
|*DEW|<br>Hourly Deficient Resource Energy Withdrawal Volume(MWh); for an AO<br>at a Commercial Pricing Node. This value represents the energy<br>withdrawal of a Electric Storage Resource beyond the Excessive Energy<br>Threshold of the Resource as calculated by MISO.|

|*DRR_ADJ_MTR|Demand Response Resource MW Reduction Volume(MWh); These<br>values are derived from submitted Meter Data provided by the Asset<br>Owner of a Demand Response Resource.|
|---|---|
|*EEEF|Hourly Excessive Energy Exemption Flag(flag); at a Commercial Pricing<br>Node. This binary nature (value of “Y” or “N”) data point results in the<br>Excessive Energy Volume to be settled at LMP rather than the Excessive<br>Energy Price when the exemption is issued (EEEF=”Y”).|
|*EXE|Hourly Excessive Resource Energy Volume(MWh); for an AO at a<br>Commercial Pricing Node. This value represents the energy output of a<br>Resource beyond the Excessive Energy threshold. The EXE volume is<br>always presented as a positive value.|
|*EEW|Hourly Excessive Resource Energy Withdrawal Volume(MWh); for an<br>AO at a Commercial Pricing Node. This value represents the energy<br>withdrawal of an Electric Storage Resource beyond the Deficient Energy<br>Threshold of the Resource as calculated by MISO.|
|ICPSL_FCT|Daily Internally Commercially Pseudo-tied Load Factor (FCT); The Daily<br>Load Weighing Factor for an EP Node internally commercially pseudo<br>tied to a CP Node. This factor is calculated in DART.|
|*LRS_XMPT|Nodal Exemption of Withdrawal from Load Ratio Share (Flag);a “Y”<br>value indicates that withdrawal at the Commercial Pricing Node is not<br>included in an AO’s Load Ratio Share for the Operating Day.|
|NDL _CMT_ST|Hourly Notification Deadline Commitment Status:for an Electric Storage<br>Resource. The commitment status as offered by the ESR in the Real-<br>Time Energy and Operating Reserve Market at the Notification Deadline<br>for a given hour.|
|*NAI|Hourly Net Actual Interchange (NAI) Volume(MWh); the summed,<br>measured unilateral interchange of an LBA. These values are provided<br>by the LBA Operator to MISO. NAI for an LBA will display on the Real-<br>Time Market Settlement statement for the AO that is the Residual Load<br>Holder.|
|*NDL_DMD_FCST|Hourly Notification Deadline Demand Forecast(MWh): for an AO at a<br>Commercial Pricing Node. If the Notification Deadline Demand Forecast<br>is not available, the Notification Deadline Demand Forecast will equal the|

||Day-Ahead Schedule. The NDL_DMD_FCST volume is always<br>presented as a positive value.|
|---|---|
|*NDL_ECON_MAX|Hourly Notification Deadline Economic Maximum Volume(MWh);<br>represents the economic maximum limit for a generation asset at the<br>Notification Deadline.|
|*NDL_ECON_MIN|Hourly Notification Deadline Economic Minimum Volume(MWh);<br>represents the economic minimum limit for a generation asset at the<br>Notification Deadline.|
|*NDL_FIN|Hourly Notification Deadline Financial Schedule Volume(MWh);<br>represents Buyer or Seller side Financial Schedule Volume.|
|*NDL_NDSP_FCST|Hourly Notification Deadline Non-dispatchable Resource Forecast<br>(MWh); represents the projected Real-Time injection volume of a Non-<br>dispatchable (Intermittent) Resource in effect at the Notification<br>Deadline. If the Notification Deadline Non-dispatchable Resource<br>Forecast is not available, the Notification Deadline Non-dispatchable<br>ResourceForecast will equal the Day-Ahead Schedule.|
|*NDL_PHYS|Hourly Notification Deadline Physical Schedule Volume(MWh);<br>represents the Import, Export, or Wheel Through volume for a Physical<br>Schedule at the Notification Deadline.|
|*NDL_SS_VOL|Hourly Notification Deadline Self-Schedule Volume(MWh): represents<br>the Self-Schedule volume for a generation asset at the Notification<br>Deadline.|
|RT_CMT_ST|Dispatch Interval Real-Time Commitment Status:for an Electric Storage<br>Resource. The commitment status as offered by the ESR in the Real-<br>Time Energy and Operating Reserve Market for each dispatch interval.|
|*RSG_XMPT|Hourly RSG Distribution Liability Exemption Flag(flag); at a Commercial<br>Pricing Node. This binary nature (value of “Y” or “N”) data point results in<br>the elimination of RSG Distribution megawatt volume for this asset in<br>hours where RSG_XMPT = “Y”.|
|RTN_REG_VOL|Real Time Net Regulation Volume(MWh); at a Commercial Pricing<br>Node. The amount of Regulating Reserve in the Real-Time Energy and|

Operating Reserve Market for a qualified Resource net of Regulating Reserve amounts in the Day-Ahead Energy and Operating Reserve. = ∑ interval  ( ( RT_SET_REG_MW – DA_SET_REG_VOL ) * 1/12 ) RTN_SPIN_VOL <u>Real Time Net Spinning Reserve Dispatch Volume (MWh); at a</u> Commercial Pricing Node. The amount of Spinning Reserve and Regulating Reserve substituted for Spinning Reserve in the Real-Time Energy and Operating Reserve Market net of the Spinning Reserve and Regulating Reserve substituted for Spinning Reserve in the Day-Ahead Energy and Operating Reserve Market. = ∑ interval  ( ( RT_SET_SPIN_MW – DA_SET_SPIN_VOL ) * 1/12 ) RTN_SUPP_VOL <u>Real Time Net Cleared Supplemental Reserve Dispatch Volume (MWh);</u> at a Commercial Pricing Node. The amount of Supplemental Reserve cleared in the Real-Time Energy and Operating Reserve Market net of amounts cleared in the Day-Ahead Energy and Operating Reserve Market. = ∑ interval  ( ( RT_SET_SUPP_MW – DA_SET_SUPP_VOL ) * 1/12 ) RTN_STR_VOL <u>Real Time Net Short-Term Reserve Volume (MWh); at a Commercial</u> Pricing Node. The amount of Short-Term Reserve cleared in the RealTime Energy and Operating Reserve Market net of amounts cleared in the Day-Ahead Energy and Operating Reserve Market. = ∑interval  ( ( RT_STR_MW – DA_STR_VOL ) * 1/12 ) *RT_ADJ_MTR <u>Hourly Real-Time Residual Load Volume (MWh); Residual Load due to</u> unaccounted for energy in a LBA. Please refer to the description and calculation definition of this component located elsewhere in this document. *RT_ICPSL_ACT_MTR <u>Hourly Real-Time Internally Commercially Pseudo-tied Load Metered Actual Volume</u> (MWh); Hourly meter volume for an EP Node which is internally commercially pseudo tied into an internal LBA different than the associated CP Node's internal LBA. Metered volume may be actual or estimated provided by the MDMA. RT_RSG_ASSET_CR_HR <u>Hourly Real-Time RSG Credit Amount for a Generation Resource asset</u> ($); this is the hourly credit amount that a Generation Resource receives for the Real-Time Energy and Operating Reserve Market.

|*RT_BLL_MTR|Hourly Real-Time Metered Billable Volume(MWh); billable asset volume.<br>Please refer to the description and calculation definition of this<br>component located elsewhere in this document.|
|---|---|
|*RT_BLL_MTRGEN|Hourly Real-Time Metered Billable Volume for Generation(MWh);<br>billable asset volume for Generation Resources, excluding DRR II<br>Resources. Please refer to the previously defined calculation definition of<br>this component.|
|RT_DRRII_INJ_VOL|Hourly Real-Time DRR II Injection Volume(MWh); Energy injection<br>volume for a DRR II, calculated as minus one times the difference<br>between the dispatch maximum and the billable meter load at the DRR II<br>bus. Please refer to the previously defined calculation definition of this<br>component.|
|*RT_DSP_TARG_EN|Hourly Real-Time Dispatch Target for Energy(MWh); represents the<br>hourly time-weighted integration of the Dispatch Interval, Dispatch<br>Targets for Energy.|
|*RT_GFACO|Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is<br>the Buyer or Seller at a Commercial Pricing Node(MWh); a transaction<br>related to a contract that has been specifically classified as a<br>Grandfathered Carved-Out Transaction. All Day-Ahead Carved-Out GFA<br>Transaction must have a corresponding Real-Time Carved-Out GFA<br>Transaction, but a Real-Timed Carve-Out Grandfathered Transaction<br>does not need to have a corresponding Day-Ahead Transaction. The<br>buyer is defined as the AO that receives the transaction volume at the<br>sink Commercial Pricing Node. The transaction volume is always<br>presented as a positive value. If the AO is both the buyer and seller, the<br>transaction will be listed once for each end of the transaction.|
|*RT_MAX_DSP|Hourly Real-Time Maximum Dispatchable Volume(MWh); the maximum<br>dispatchable offer volume for a generation asset. This value is provided<br>as a positive value.|
|**RT_MAX_DSP|Dispatch Interval Real-Time Maximum Dispatchable Volume(MWh); the<br>maximum dispatchable offer volume for a generation asset. This value is<br>provided as a positive value.|
|*RT_MIN_DSP|Hourly Real-Time Minimum Dispatchable Volume(MWh); the minimum<br>dispatchable offer volume for a generation asset. This value is provided<br>as a positive value.|

|**RT_MIN_DSP|Dispatch Interval Real-Time Minimum Dispatchable Volume(MWh); the<br>minimum dispatchable offer volume for a generation asset. This value is<br>provided as a positive value.|
|---|---|
|* RT_PHYS|Hourly a Real-Time Physical Schedule Volume(MWh); represents the<br>Import, Export, or Wheel Through volume for a Real-Time Physical<br>Schedule.|
|* RT_PHYS_TYPE|Real-Time Physical Schedule Type(value); the type code on a Real-<br>Time Physical Schedule.|
|*RT_RSG_ELIGIBILITY|Real-Time RSG Eligibility(flag); an hourly flag that indicates whether an<br>asset is eligible to receive their submitted production Offer for the Hour.<br>A "Y" indicates the asset is eligible for the Hour and an "N" indicates the<br>asset is not eligible for the Hour. Real-Time RSG eligibility status only<br>displays on statements when production Offer values have been<br>submitted and the generation facility has been selected to run as part of<br>the RAC process. In the absence of any displayed values, the participant<br>assumes the unit eligibility is “N”. The RT_RSG_ELIGIBILITY is set to “Y”<br>whenever the asset has been guaranteed to receive their Production<br>Costs.|
|* VLR_ALC_FCT|Voltage and Local Reliability Allocation Factor;represents the<br>percentage that a given MWP is attributable to a Voltage and Local<br>Reliability Commitment and that will be allocated to Voltage and Local<br>Reliability.|
|VLR_LBA_DIST_FCT|Voltage and Local Reliability Local Balancing Authority Distribtuion<br>Factor; represents for a given, studied Voltage and Local Reliability<br>Issue, the percentage that a given MWP is attributable to a Voltage and<br>Local Reliability Commitment, adjusted for the VLR_ALC_FCT, and that<br>will be allcoated to a given Local Banalcing Authority.|
|VLR_FL|Hourly Day-Ahead Voltage and Local Reliability Flag(flag): A value of ”1”<br>indicates an hourly MWP amount which is the result of a Resource called<br>on for a Voltage and Local Reliability Commitment. A value of ”0”<br>indicates the hourly MWP amount is not the result of a Voltage and Local<br>Reliability Commitment.|

UNL_CAP_REQ

<u>Unloaded Capacity Requirement (MWH); The amount of online, available</u> generation Capacity above the generation Capacity needed to meet instantaneous total Load obligations that must be maintained to ensure online Resources are able to meet ramping requirements of all products cleared in the markets. This value is determined by MISO Operations personnel.

### **D.14.2 Constraint Management Charge Distribution (CMC_DIST) Calculation**

The CMC_DIST amount funds Real-Time RSG MWP Amount credits paid to units committed in the RAC to manage Active Transmission Constraints (ATCs). AO’s assets and schedules with an adverse impact on a constraint are charged based on the amount of deviation and the Constraint Contribution Factor for the ATC.

### **D.14.2.1 Intermediate Calculations for CMC_DIST**

|AEI|Hourly Real-Time Actual Energy Injection Volume for RAC resources<br>called on for constraint management purposes (MWh); represents the<br>Real-Time Billable Meter injection volume for resources (other than DRR<br>II Resources), plus the calculated injection volume for DRR IIs, both<br>types committed by the Transmission Provider in the RAC processes.<br>= MIN ( RT_BLL_MTRGEN+ RT_DRRII_INJ_VOL, 0 )|
|---|---|
|AEW|Hourly Actual Energy Withdrawal(MWh); this value represents the<br>billable meter volume for load assets and DRR IIs, which is actual meter<br>volume, or, if unavailable, Metered Alternate Volume, less LBA residual<br>load volume (RT_ADJ_MTR). Please refer to the previously defined<br>calculation definition of this component.|
|GEN_PERF|Hourly Generation Performance Volume(MWh); for a single Generation<br>Resource. A positive value represents the actual performance of a<br>Generation Resource. The Hourly Real-Time Billable Volume is used<br>less any Residual Load volume when the Generation Resource is acting<br>as the assigned Residual Load asset.<br>= MIN ( RT_BLL_MTRGEN+ RT_DRRII_INJ_VOL - RT_ADJ_MTR, 0 ) * -<br>1|
|RT_CO_GEN_PCT|Hourly Real-Time Generation Carved-Out Grandfathered Agreement<br>Transaction Ratio(%); The ratio of tagged Carved-Out transaction MW<br>sourcing at the asset to the Maximum of the Day-Ahead Cleared<br>Injection MW or the Real-Time Generation Performance.|

= IF ( MAX ( -1 * ( DA_SCHDGEN + DA_DRRII_SCHD_VOL), GEN_PERF ) )= 0 , THEN 0, ELSE MIN { [ΣTransactions ( RT_GFACOSeller ) / MAX ( -1 * ( DA_SCHDGEN + DA_DRRII_SCHD_VOL ), GEN_PERF) ] , 1 } )

RT_CO_LOAD_PCT

<u>Hourly Real-Time Load Carved-Out Grandfathered Agreement Transaction Ratio (%); The ratio of tagged Carved-Out transaction MW</u> sinking at the asset to the Real-Time Withdrawal MW. = IF ( RT_BLL_MTR <= 0 , THEN 0, ELSE MIN { [ΣTransactions ( RT_GFACOBuyer ) / RT_BLL_MTR ] , 1 } )

#### **The intermediate calculations in the following sections are performed for each Active Transmission Constraint for each Asset Owner.**

MR_ADJ_DA_SCHD <u>Hourly Must Run Adjusted Day-Ahead Schedule (MWh); represents the</u> Day-Ahead Schedule less Day-Ahead Regulation volume, upwardly adjusted to the Notification Deadline Economic Minimum volume value if below it.

= MIN { MAX [ MAX( NDL_ECON_MIN, NDL_SS_VOL) , ( -1 * ( DA_SCHDGEN + DA_DRRII_SCHD_VOL ) ) – DA_REG_VOL ] , NDL_ECON_MAX }

DR_ADJ_DA_SCHD <u>Hourly De-Rate Adjusted Day-Ahead Schedule (MWh); represents the</u> Day-Ahead Schedule plus all Day-Ahead Regulation and Reserve volumes, upwardly adjusted to the Real-Time Economic Minimum in effect at the Notification Deadline.

= MIN { MAX [ MAX(NDL_ECON_MIN, NDL_SS_VOL) ,  ( -1 * ( DA_SCHDGEN + DA_DRRII_SCHD_VOL ) +  DA_REG_VOL + DA_SPIN_VOL + ( IF ( -1 * DA_SCHD ) > 0 THEN DA_SUPP_VOL ELSE 0 ) ] ,  NDL_ECON_MAX }

#### **The following calculations are for deviations from Day-Ahead to the Notification Deadline:**

CMC_NDL_MR_VOL <u>Hourly Constraint Management Charge Notification Deadline Must Run Volume (MWh); represents increased resource capacity between the</u> day-ahead clearing and notification deadline. = IF RT_RSG_ELIGIBILITY = ‘Y’ OR RSG_XMPT  = ‘Y’ THEN 0 ELSE

MAX { MAX(NDL_ECON_MIN, NDL_SS_VOL) -  [  (-1 * (DA_SCHDGEN + DA_DRRII_SCHD_VOL) ) -  DA_REG_VOL ]  , 0 } * ( 1  - RT_CO_GEN_PCT ) * CCF

CMC_NDL_DR_VOL <u>Hourly Constraint Management Charge Notification Deadline De-Rate Volume (MWh); represents decreased resource capacity between the</u> day-ahead clearing and the notification deadline. = IF RT_RSG_ELIGIBILITY = ‘Y’ OR RSG_XMPT = ’Y’ THEN 0 ELSE MIN { NDL_ECON_MAX – [ ( -1 * (DA_SCHDGEN + DA_DRRII_SCHD_VOL) ) + DA_REG_VOL + DA_SPIN_VOL + ( IF (-1 * DA_SCHD) > 0 THEN DA_SUPP_VOL ELSE 0) ] , 0 } * ( 1 - RT_CO_GEN_PCT )  *  CCF

CMC_NDL_LOAD_VOL <u>Hourly Constraint Management Charge Notification Deadline Load Imbalance Volume (MWh); represents load imbalance between the day-</u> ahead clearing and the notification deadline . If the Real-Time Demand Forecast is not available, the Real-Time Demand Forecast will equal to the Day-Ahead Schedule.

=  IF DEV_EXEMPT = ’Y’ THEN 0 ELSE ( DA_SCHD – NDL_DMD_FCST ) * ( 1 - RT_CO_LOAD_PCT )   * CCF

CMC_NDL_VIRT_VOL <u>Hourly Constraint Management Charge Notification Deadline Virtual Transaction Imbalance Volume (MWh); represents the sum of the</u> cleared Virtual Supply Offer and the cleared Virtual Bid Offer volumes for an hour. Virtual Transactions are net by AO by Commercial Pricing Node.

- = (  DA_VSCHDSeller  +    DA_VSCHDBuyer  ) * CCF

CMC_NDL_PHYS_IMP_VOL <u>Hourly Constraint Management Charge Notification Deadline Physical Import Imbalance Volume (MWh); represents any deviation between the</u> Real-Time Import schedule at the Notification Deadline and the Day-

Ahead import schedule.  CTS transactions are excluded from this calculation. = IF DEV_EXEMPT_PHYS = ’Y’ THEN 0 ELSEIF RT_PHYS_TYPE = ’CTS’ THEN 0 ELSE ( NDL_PHYSSeller - DA_PHYSSeller ) * CCF CMC_NDL_PHYS_EXP_VOL <u>Hourly Constraint Management Charge Notification Deadline Physical Export Imbalance Volume (MWh); represents any deviation between the</u> Day-Ahead Export schedule and the Real-Time export schedule at the Notification Deadline. CTS transactions are excluded from this calculation. = IF DEV_EXEMPT_PHYS = ‘Y’ THEN 0 ELSEIF RT_PHYS_ TYPE = ‘CTS’ THEN 0 ELSE ( DA_PHYSBuyer – NDL_PHYSBuyer ) * CCF CMC_NDL_FIN_VOL <u>Hourly Constraint Management Charge Notification Deadline Financial Schedule Volume (MWh); represents the negative of the Financial</u> Schedule volume if the AO is the Seller at the Source or the Financial Schedule volume if the AO is the Buyer at the Sink. The Constraint Contribution Factor is determined at the Delivery Point. Any Real-Time Financial Schedule for Deviations must be confirmed before the Notification Deadline. =  [ ( -1  * NDL_FINSeller  ) +  NDL_FINBuyer  ] * CCFDP CMC_NDL_DRR1_VOL <u>Hourly Constraint Management Charge Notification Deadline DRR I Volume (MWh); represents any deviation between the Real-Time</u> targeted demand reduction amount at the Notification Deadline and the Day-Ahead schedule. = IF RSG_XMPT = ‘Y’ THEN 0 ELSE [ NDL_ECON_MIN - ( -1 * DA_SCHD ) ] * ( 1 - RT_CO_GEN_PCT )  * CCF CMC_NDL_NDSP_VOL <u>Hourly Constraint Management Charge Notification Deadline NonDispatchable Volume (MWh): represents any deviations between the</u> Non-Dispatchable Forecast at the Notification Deadline and the DayAhead Schedule. = IF RSG_XMPT = ‘Y’ THEN 0 ELSE [ NDL_NDSP_FCST – ( -1 * DA_SCHD ) ]  * ( 1 - RT_CO_GEN_PCT ) * CCF

CMC_NDL_MR_ESR_VOL <u>Hourly Constraint Management Charge Notification Deadline Must Run ESR Volume (MWh): represents increased ESR capacity between the day-ahead clearing and notification deadline based on the commitment status of the ESR.</u> = IF RT_RSG_ELIGIBILITY = ‘Y’ OR RSG_XMPT  = ‘Y’ THEN 0 ELSE IF DA_CMT_ST =  (Discharge OR Available) THEN MAX [ IF NDL_CMT_ST = (Discharge OR Available) THEN NDL_ECON_MIN ELSE 0 – ((-1* DA_SCHD) – DA_REG_VOL), 0] * CCF ELSE IF DA_CMT_ST = Continuous THEN MAX [ IF NDL_CMT_ST = Continuous THEN NDL_ECON_MAX ELSE 0 – (-1 * DA_SCHD + DA_REG_VOL), 0] * CCF ELSE IF DA_CMT_ST = Charge THEN MIN [(-1 * DA_SCHD + DA_REG_VOL ) – (IF NDL_CMT_ST = Charge THEN NDL_ECON_MAX ELSE 0), 0] * CCF CMC_NDL_DR_ESR_VOL <u>Hourly Constraint Management Charge Notification Deadline De-rate ESR Volume (MWh): represents decreased ESR capacity between the</u> day-ahead clearing and notification deadline based on the commitment status of the ESR.

= IF RT_RSG_ELIGIBILITY = ‘Y’ OR RSG_XMPT  = ‘Y’ THEN 0 ELSE IF DA_CMT_ST =  (Discharge OR Continuous OR Available) THEN MIN [ ( IF NDL_CMT_ST= (Discharge OR Continuous OR Available) THEN NDL_ECON_MAX ELSE 0) – ( ( -1 * DA_SCHD) + DA_REG_VOL + DA_SPIN_VOL + DA_SUPP_VOL), 0] * CCF ELSE IF DA_CMT_ST =  Charge THEN MAX [ (-1 * DA_SCHD + DA_REG_VOL) – ( IF NDL_CMT_ST = Charge THEN NDL_ECON_MIN ELSE 0), 0] * CCF

**The following calculations are for deviations from the Notification Deadline to Real-Time:** CMC_RT_MR_VOL <u>Hourly Constraint Management Charge Real-Time Must Run Volume</u> (MWh); represents increased resource capacity between the Notification Deadline and Real-Time.

= IF RT_RSG_ELIGIBILITY = ‘Y’ OR RSG_XMPT = ‘Y’ THEN 0 ELSE

MAX ( MAX ( RT_MIN_DSP – MR_ADJ_DA_SCHD , 0 ) * ( 1 - RT_CO_GEN_PCT ) * CCF , 0 ) CMC_RT_DR_VOL <u>Hourly Constraint Management Charge Real-Time De-Rate Volume</u> (MWh); represents decreased resource capacity between the Notification Deadline and Real-Time. = IF RT_RSG_ELIGIBILITY = ‘Y’ OR RSG_XMPT = ’Y’ THEN 0 ELSE MAX { MIN [ RT_MAX_DSP – DR_ADJ_DA_SCHD , 0 ] * ( 1 - RT_CO_GEN_PCT ) * CCF , 0 } CMC_RT_EXE_DFE_VOL <u>Hourly Constraint Management Charge Real-Time Excessive or Deficient Energy Volume (MWh); represents the amount of Excessive</u> Energy,  Deficient Energy, Excessive Withdrawal or Deficient Withdrawal. = IF EEEF = ‘Y’ OR RSG_XMPT = ‘Y’ THEN 0 ELSE MAX { [ EXE + ( -1 * DFE ) + EEW + (-1 * DEW)  ] * ( 1 - RT_CO_GEN_PCT ) * CCF , 0 } CMC_RT_LOAD_VOL <u>Hourly Constraint Management Charge Real-Time Load Imbalance Volume (MWh); represents load imbalance between the Notification</u> Deadline and Real-Time. If the Real-Time Demand Forecast is not available, the Real-Time Demand Forecast will equal the Day-Ahead Schedule. = IF DEV_EXEMPT = ’Y’ THEN 0 ELSE MAX { ( [ NDL_DMD_FCST – (IF AEW > 0 THEN AEW ELSE AEI) ] + DRR_ADJ_MTR ) * ( 1 - RT_CO_LOAD_PCT )   * CCF, 0 } CMC_RT_PHYS_IMP_VOL <u>Hourly Constraint Management Charge Real-Time Physical Import Imbalance Volume (MWh); represents any deviation between the Real-</u> Time Import Schedule and the Real-Time Import Schedule at the Notification Deadline. CTS transactions are excluded from this calculation. = IF DEV_EXEMPT_PHYS = ‘Y’ THEN 0 ELSEIF RT_PHYS_TYPE = ’CTS’ THEN 0 ELSE MAX ( [ RT_PHYSSeller  - NDL_PHYSSeller  ] * CCF , 0 )

CMC_RT_PHYS_EXP_VOL <u>Hourly Constraint Management Charge Real-Time Physical Export Imbalance Volume (MWh); represents any deviation between the Real-</u> Time Physical Export at Notification Deadline and the Real-Time Physical Export. CTS transactions are excluded from this calculation. = IF DEV_EXEMPT_PHYS = ‘Y’ THEN 0 ELSEIF RT_PHYS_TYPE = ’CTS’ THEN 0 ELSE MAX ( [ NDL_PHYSBuyer  -  RT_PHYSBuyer ] * CCF , 0 ) CMC_RT_DRR1_VOL <u>Hourly Constraint Management Charge Real-Time DRR I Volume</u> (MWh); represents any deviation between the Real-Time Dispatch Target for Energy and the Economic Minimum at the Notification Deadline. = IF RSG_XMPT = ’Y’ THEN 0 ELSE MAX ([ RT_DSP_TARG_EN – NDL_ECON_MIN ] * ( 1 - RT_CO_GEN_PCT ) * CCF , 0 ) CMC_RT_NDSP_VOL <u>Hourly Constraint Management Charge Real-Time Non-Dispatchable Volume (MWh): represents any deviation between the Actual Energy</u> Injection and the Non-Dispatchable Forecast at the Notification Deadline. = IF RSG_XMPT = ‘Y’  THEN 0 ELSE MAX { ( [ -1 * AEI ] – NDL_NDSP_FCST ) * ( 1 - RT_CO_GEN_PCT ) * CCF, 0 } CMC_RT_MR_ESR_VOL <u>Hourly Constraint Management Charge Real-Time Must Run ESR Volume (MWh): represents increased ESR capacity between the</u> Notification Deadline and Real-Time based on the commitment status of the ESR. = IF RT_RSG_ELIGIBILITY = ‘Y’ OR RSG_XMPT  = ‘Y’ THEN 0 ELSE IF RT_CMT_STi = ( Discharge OR Available ) THEN MAX( ∑Interval { [ MAX ( RT_MIN_DSPi – NDL_ECON_MIN, 0 ) ] / 12 } * CCF, 0) ELSE IF RT_CMT_STi = Continuous THEN MAX( ∑Interval { [ MAX ( RT_MIN_DSPi – MAX(NDL_ECON_MAX, 0) , 0 ) ] / 12 } * CCF, 0) ELSE IF RT_CMT_STi = Charge THEN MAX( ∑Interval { [ MIN ( NDL_ECON_MAX – RT_MAX_DSPi, 0 ) ] / 12 } * CCF, 0)

CMC_RT_DR_ESR_VOL <u>Hourly Constraint Management Charge Real-Time De-Rate ESR Volume</u> (MWh): represents decreased ESR capacity between the Notification Deadline and Real-Time based on the commitment status of the ESR. = IF RT_RSG_ELIGIBILITY = ‘Y’ OR RSG_XMPT  = ‘Y’ THEN 0 ELSE IF RT_CMT_STi = ( Discharge OR Continuous OR Available ) THEN MAX( ∑Interval { [ MAX ( NDL_ECON_MAX – RT_MAX_DSPi, 0 ) ] / 12 } * CCF, 0) = IF RT_CMT_STi = Charge THEN MAX( ∑Interval { [ MAX ( NDL_ECON_MIN – RT_MIN_DSPi, 0 ) ] / 12 } * CCF, 0)

#### **The following calculations are the final intermediate calculations for an Active Transmission Constraint:**

*ATC_CMC_RATE <u>Hourly Active Transmission Constraint Management Charge Rate</u> ($/MWh); represents the credit paid to RAC committed units to manage the Active Transmission Constraint divided by the summed volumes deemed to have contributed to those units being called on. = ATC_CMC_MWP   /   MAX   (  ATC_CMC_DEV_VOL + ATC_CMC_TA_TDR_VOL,  ATC_CMC_MAX_DSP_VOL   )

ATC_CMC_MWP <u>Hourly Active Transmission Constraint Management Charge MWP ($);</u> represents the total credit to AO’s for units called on by RAC to manage a given ATC. =  ∑ATC ( IF CANCEL_FL = ‘Y’ THEN 0 ELSE ( RT_RSG_ASSET_CR_HR   *   ( -1 )  * CMC_ALC_FCT)

ATC_CMC_DEV_VOL <u>Hourly Active Transmission Constraint Management Charge Deviation Volume (MWh); represents the sum of all AOs’ deviation volumes for the</u> given constraint. = ∑ ATC ( CMC_DEV_VOL )

*CMC_DEV_VOL <u>Hourly Active Transmission Constraint Management Charge Deviation Volume (MWh); represents the net positive sum of all Notification</u> Deadline deviations plus the sum of all Real-Time deviations. = MAX ( CMC_NDL_MR_VOL + CMC_NDL_DR_VOL + CMC_NDL_LOAD_VOL + CMC_NDL_VIRT_VOL + CMC_NDL_PHYS_IMP_VOL + CMC_NDL_PHYS_EXP_VOL + CMC_NDL_FIN_VOL + CMC_NDL_DRR1_VOL + CMC_NDL_NDSP_VOL+ CMC_NDL_MR_ESR_VOL +

CMC_NDL_DR_ESR_VOL, 0 ) + CMC_RT_MR_VOL + CMC_RT_DR_VOL + CMC_RT_EXE_DFE_VOL + CMC_RT_LOAD_VOL + CMC_RT_PHYS_IMP_VOL + CMC_RT_PHYS_EXP_VOL + CMC_RT_DRR1_VOL + CMC_RT_NDSP_VOL + CMC_RT_MR_ESR_VOL + CMC_RT_DR_ESR_VOL ATC_CMC_MAX_DSP_VOL <u>Hourly Active Transmission Constraint Management Charge Maximum Dispatch Volume (MWh); represents the sum of the RT_MAX_DSP of all</u> units committed in the RAC process to manage the Active Transmission Constraint. = ∑ RAC_ATC ( RT_MAX_DSP * ( MIN ( CCF, 0 ) * -1 ) * CMC_ALC_FCT ) ATC_CMC_DIST_HR <u>Hourly Constraint Management Charge Distribution ($); represents the</u> hourly amount charged to the AO for their asset and / or schedule deviation volumes, for each Active Transmission Constraint. = (CMC_DEV_VOL * ATC_CMC_RATE)

### **D.14.2.2 Calculation for CMC_DIST Component of the RT_RSG_DIST1 Charge**

### **Type**

*CMC_DIST <u>Constraint Management Charge Distribution ($); represents the hourly</u> sum of the AO’s ATC_CMC_DIST_HR charges for all Active Transmission Constraints for the Operating Day. = ∑ ATC ( ATC_CMC_DIST_HR )

### **D.14.3 Intermediate Calculation for Real-Time Revenue Sufficiency Guarantee Distribution for Voltage and Local Reliability (VLR DIST) Bill Determinant Component of RT_RSG_DIST1**

The VLR_DIST amount funds Real-Time RSG MWP Amount credits paid to Resources called on for Voltage and Local Reliability Issues.

### **D.14.4 Intermediate Calculations for VLR_DIST**

AEW <u>Hourly Actual Energy Withdrawal (MWh); this value represents the</u> billable meter volume, which is actual meter volume, or, if unavailable, Metered Alternate Volume, less LBA residual load volume (RT_ADJ_MTR). Please refer to the previously defined calculation definition of this component.

*RT_ ICPSL_BLL_MTR <u>Hourly Real-Time Internally Commercially Pseudo-tied Load Billable Metered Volume (MWh); Hourly billable meter volume for an EP Node</u> which is internally commercially pseudo tied into an internal LBA different than the associated CP Node's internal LBA. Actual meter data will be used if available; otherwise an alternate meter volume will be calculated using the ICPSL_FCT and the associated CP Node(s) RT_BLL_MTR data. = IF (RT_ICPSL_ACT_MTR is Null, THEN RT_BLL_MTR * ICPSL_FCT, ELSE RT_ICPSL_ACT_MTR) * AO_LBA_AEW <u>Hourly Total Asset Owner Real-Time Actual Energy Withdrawal Volume for an LBA (MW): for a given AO in a given LBA. For an EP Node which</u> is internally commercially pseudo tied into an internal LBA different than the associated CP Node's internal LBA, the RT_ICPSL_BLL_MTR will be subtracted from the CP Node's AO_LBA_AEW and added to the EP Node's AO_LBA_AEW. =  ∑ AO LBA  [IF LRS_XMPT = “Y”, THEN 0, ELSE MAX(AEW – RT_GFACOBuyer + (IF EP Node LBA = AO LBA, THEN RT_ICPSL_BLL_MTR, ELSE – RT_ICPSL_BLL_MTR), 0)] * LBA_AEW <u>Hourly Total Real-Time Actual Energy Withdrawal Volume for an LBA (MW): for a given LBA.</u> =  ∑ LBA (AO_LBA_AEW) RT_VLR_ASSET_CR <u>Hourly Real-Time RSG Credit Amount for a Generation Resource committed for Voltage and Local Reliability ($); for a given Resource and</u> Voltage and Local Reliability Issue, the portion of the RSG MWP which must be paid for by the benefiting LBA load. = IF VLR_FL <> 0 THEN RT_RSG_ASSET_CR_HR * VLR_ALC_FCT * ( -1 ) ELSE 0 *RT_VLR_LBA_ASSET_CR <u>Hourly Real-Time MWP Asset Credit for VLR Payable by a given LBA</u> ($/MWh); the LBA Credit attributable to VLR for which a given LBA’s load is liable. = _∑ LBA_ ( VLR_LBA_DIST_FCT * RT_VLR_ASSET_CR )

### **D.14.5 Calculation for Real-Time Revenue Sufficiency Guarantee Distribution for Voltage and Local Reliability (VLR_DIST) Bill Determinant Component of RT_RSG_DIST1**

*AO_LBA_AEW_FCT

<u>Hourly Asset Owner Portion of Total LBA AEW (factor); for a given AO</u> and a given LBA. Total Actual Energy Withdrawal volume for one Asset Owner in an LBA divided by the Total Actual Energy Withdrawal volume for the LBA.

= AO_LBA_AEW / LBA_AEW

RT_VLR_AO_DIST

<u>Hourly Real-Time RSG Distribution Amount for Voltage and Local Reliability ($); that portion of an LBA’s credit for a Voltage and Local Reliability Commitment, for which a given AO in one LBA is liable.</u> = RT_VLR_LBA_ASSET_CR * AO_LBA_AEW_FCT

- *VLR_DIST

<u>Hourly Real-Time RSG Distribution Amount for Voltage and Local Reliability ($): for an AO. Total Amount for all VLR commitment Asset</u> Credits payable by a given Asset Owner.

= ∑ AO (RT_VLR_AO_DIST)

### **D.14.6 Day-Ahead Deviation and Headroom Charge Distribution (DDC_DIST) Calculation**

The Day-Ahead Deviation and Headroom Charge Distribution (DDC_DIST) charges Asset Owner’s for asset-related deviations and demand changes for RAC-Committed resources.

### **D.14.6.1 Intermediate Calculations for DDC_DIST**

AEW <u>Hourly Actual Energy Withdrawal (MWh); this value represents the</u> billable meter volume, which is actual meter volume, or, if unavailable, Metered Alternate Volume, less LBA residual load volume

(RT_ADJ_MTR). Please refer to the previously defined calculation definition of this component

GEN_PERF

<u>Hourly Generation Performance Volume (MWh); for a single Generation</u> Resource. A positive value represents the actual performance of a Generation Resource. The Hourly Real-Time Billable Volume is used less any Residual Load volume when the Generation Resource is acting as the assigned Residual Load asset.

= MIN ( RT_BLL_MTRGEN + RT_DRRII_INJ_VOL - RT_ADJ_MTR, 0 ) * - 1

*HEADROOM <u>Hourly Headroom Volume (MWh); represents the difference between the</u> Real-Time Maximum Dispatch volume and the Actual Energy Injection for all RAC committed resources. = ∑RAC  MAX( RT_MAX_DSP – [ RT_DSP_TARG_EN + (RTN_REG_VOL + DA_REG_VOL) + (RTN_SUPP_VOL + DA_SUPP_VOL) + (RTN_SPIN_VOL + DA_SPIN_VOL) + (RTN_STR_VOL + DA_STR_VOL)  ] ,0 ) RT_CO_GEN_PCT <u>Hourly Real-Time Generation Carved-Out Grandfathered Agreement Transaction Ratio (%); The ratio of tagged Carved-Out transaction MW</u> sourcing at the asset to the Maximum of the Day-Ahead Cleared Injection MW or the Real-Time Generation Performance. = IF (MAX ( -1 * ( DA_SCHDGEN + DA_DRRII_SCHD_VOL ), GEN_PERF)= 0 , THEN 0, ELSE MIN { [ΣTransactions ( RT_GFACOSeller ) / MAX ( -1 * ( DA_SCHDGen + DA_DRRII_SCHD_VOL), GEN_PERF) ] , 1 } ) RT_CO_LOAD_PCT <u>Hourly Real-Time Load Carved-Out Grandfathered Agreement Transaction Ratio (%); The ratio of tagged Carved-Out transaction MW</u> sinking at the asset to the Real-Time Withdrawal MW. = IF (RT_BLL_MTR <= 0 , THEN 0,  ELSE MIN { [ΣTransactions ( RT_GFACOBuyer ) / RT_BLL_MTR ] , 1 } )

HEADROOM_NEED <u>Headroom Need (MWh): represents the maximum of Unloaded Capacity</u> Requirement and sixty percent of hourly Load change. = MAX {UNL_CAP_REQ, 60% * MAX[Next_Hour MAX(-RT_BLL_MTRGEN + RT_DRRII_INJ_VOL - NAI, 0) - Current_Hour MAX(-RT_BLL_MTRGEN + RT_DRRII_INJ_VOL - NAI, 0), 0 ] }

#### **The following calculations are for deviations occurring from Day-Ahead to the Notification Deadline:**

DDC_NDL_CAP_VOL <u>Hourly Day-Ahead Deviation and Headroom Charge Notification Deadline Capacity Volume (MWh); represents the change in resource</u> capacity between the Day-Ahead clearing and the Notification Deadline. = IF RT_RSG_ELIGIBILITY = ‘Y’ OR RSG_XMPT = ‘Y’ THEN 0 ELSE ( MAX [ { -1 * ( DA_SCHDGEN + DA_DRRII_SCHD_VOL ) } + DA_REG_VOL + DA_SPIN_VOL + ( IF { -1 * ( DA_SCHDGEN + DA_DRRII_SCHD_VOL ) } > 0 THEN DA_SUPP_VOL ELSE 0 ), ( -1 * (

DA_SCHDGEN + DA_DRRII_SCHD_VOL ) + ( IF { -1 * ( DA_SCHDGEN + DA_DRRII_SCHD_VOL ) } > 0 THEN DA_STR_VOL ELSE 0 )  ] - NDL_ECON_MAX  ) * (  1 - RT_CO_GEN_PCT  ) DDC_NDL_LOAD_VOL <u>Hourly Day-Ahead Deviation and Headroom Charge Notification Deadline Load Imbalance Volume (MWh); represents load imbalance</u> between the Day-Ahead clearing and the notification deadline. If the Real-Time Demand Forecast is not available, the Real-Time Demand Forecast will equal the Day-Ahead Schedule. = IF DEV_EXEMPT = ’Y’ THEN 0 ELSE ( NDL_DMD_FCST –  DA_SCHD  ) * (  1 - RT_CO_LOAD_PCT  ) DDC_NDL_PHYS_IMP_VOL <u>Hourly Day-Ahead Deviation and Headroom Charge Notification Deadline Physical Import Imbalance Volume (MWh); represents any</u> deviations between the Day-Ahead Import schedule and the Real-Time Import schedule at the Notification Deadline. CTS transactions are excluded from this calculation. = IF DEV_EXEMPT_PHYS = ’Y’ THEN 0 ELSEIF RT_PHYS_TYPE = ’CTS’ THEN 0 ELSE ( DA_PHYSSeller – NDL_PHYSSeller ) DDC_NDL_PHYS_EXP_VOL <u>Hourly Day-Ahead Deviation and Headroom Charge Notification Deadline Physical Export Imbalance Volume (MWh); represents any</u> deviations between the Real-Time Export schedule at the Notification Deadline and the Day-Ahead Export schedule. CTS transactions are excluded from this calculation. = IF DEV_EXEMPT_PHYS = ‘Y’ THEN 0 ELSEIF RT_PHYS_TYPE = ’CTS’ THEN 0 ELSE (  NDL_PHYSBuyer  - DA_PHYSBuyer  ) DDC_NDL_VIRT_VOL <u>Hourly Day-Ahead Deviation and Headroom Charge Notification Deadline Virtual Volume (MWh); represents the negative of the sum of</u> cleared Day-Ahead Virtual Supply Offer volume and the cleared DayAhead Virtual Bid volume. =  ( DA_VSCHDSeller  +  DA_VSCHDBuyer ) * -1 DDC_NDL_FIN_VOL <u>Hourly Day-Ahead Deviation and Headroom Charge Notification Deadline Financial Schedule Volume (MWh); represents the negative of</u> the total volume of FBT schedules for Deviation for the Buyer at the Sink plus the total volume of FBT schedules for Deviation for Sellers at the source.

= ( {-1} * NDL_FINBuyer  ) +  NDL_FINSeller

DDC_NDL_DRR1_VOL <u>Hourly Day-Ahead Deviation and Headroom Charge Notification Deadline DRR I Volume (MWh); represents any deviation between the Day-Ahead Schedule</u> and Targeted Demand Reduction Level in effect at the Notification Deadline. = IF RT_RSG_ELIGIBILITY = ’Y’ OR RSG_XMPT = ’Y’ THEN 0 ELSE ( {-1 * DA_SCHD} – NDL_ECON_MIN) * ( 1 - RT_CO_GEN_PCT )

DDC_NDL_NDSP_VOL <u>Hourly Day-Ahead Deviation and Headroom Charge Notification Deadline Non-Dispatchable Volume (MWh): represents any deviation</u> between the Day-Ahead Schedule and the Non-Dispatchable Forecast in effect at the Notification Deadline. = IF RSG_XMPT = ‘Y’ THEN 0 ELSE ( { -1 * DA_SCHD  }  – NDL_NDSP_FCST ) * (  1 - RT_CO_GEN_PCT  )

DDC_NDL_CAP_ESR_VOL <u>Hourly Day-Ahead Deviation and Headroom Charge Notification Deadline ESR Capacity Volume (MWh): represents the change in an</u> ESR capacity between the Day-Ahead clearing and the Notification Deadline. = IF RT_RSG_ELIGIBILITY = ‘Y’ OR RSG_XMPT  = ‘Y’ THEN 0 ELSE IF ( DA_CMT_ST = (Discharge OR Available OR Continuous) AND (DA_SCHD < 0), THEN MAX ( (DA_SCHD * -1) + DA_REG_VOL + DA_SPIN_VOL + DA_SUPP_VOL, (DA_SCHD * -1) + DA_STR_VOL ) – ( IF NDL_CMT_ST = (Discharge OR Available OR Continuous) THEN NDL_ECON_MAX ELSE 0) ELSE 0

**The following calculations are for deviations from the Notification Deadline to Real-Time:** DDC_RAC_DR_VOL <u>Hourly Day-Ahead Deviation and Headroom Charge RAC De-Rate Volume (MWh); represents the total by Asset Owner of any positive</u> difference between the Economic Maximum as submitted by the Transmission Provider and the Economic Maximum Dispatch for RACcommitted resources. = IF RT_RSG_ELIGIBILITY = ‘N’ OR RSG_XMPT = ‘Y’ THEN 0 ELSE MAX ( AC_ECON_MAX – RT_MAX_DSP, 0 )  * ( 1 - RT_CO_GEN_PCT )

DDC_RAC_MR_VOL <u>Hourly Day-Ahead Deviation and Headroom Charge RAC Must Run Volume (MWh); for Generation Resources, Demand Response</u> Resources – Type II, and External Asynchronous Resources for units committed by any RAC process conducted for the Operating Day. This volume represents the total by Asset Owner of any positive difference between the Economic Minimum Dispatch and the Economic Minimum as committed by the Transmission Provider = IF RT_RSG_ELIGIBILITY = ‘N’ OR RSG_XMPT =  ‘Y’ THEN 0 ELSE MAX (RT_MIN_DSP -  AC_ECON_MIN , 0 )  * ( 1 - RT_CO_GEN_PCT ) DDC_RT_DR_VOL <u>Hourly Day-Ahead Deviation and Headroom Charge Real-Time De-Rate Volume (MWh); represents the total by Asset Owner of any positive</u> difference between the Economic Maximum at the Notification Deadline and the Economic Maximum. = IF RT_RSG_ELIGIBILITY = ‘Y’ OR RSG_XMPT = ‘Y’ THEN 0 ELSE MAX ( NDL_ECON_MAX – RT_MAX_DSP , 0 )  * ( 1 - RT_CO_GEN_PCT ) DDC_RT_MR_VOL <u>Hourly Day-Ahead Deviation and Headroom Charge Real-Time Must Run Volume (MWh); or Generation Resources, Demand Response</u> Resources – Type II, and External Asynchronous Resources for units not committed by any RAC process conducted for the Operating Day. This volume represents the total by Asset Owner of any positive difference between the Economic Minimum Dispatch and the Economic Minimum Limit at the Notification Deadline. = IF RT_RSG_ELIGIBILITY = ‘Y’ OR RSG_XMPT = ‘Y’  THEN 0 ELSE MAX (  RT_MIN_DSP -  NDL_ECON_MIN , 0 )  * ( 1 - RT_CO_GEN_PCT ) DDC_RT_EXE_DFE_VOL <u>Hourly Day-Ahead Deviation and Headroom Charge Real-Time Excessive or Deficient Energy Volume (MWh); represents the total by</u> Asset Owner of the sum of all Excessive and Deficient Resource Energy volume and Excessive and Deficient Withdrawal. = IF EEEF = ‘Y’ OR RSG_XMPT = ‘Y’ THEN 0 ELSE (  EXE + DFE + EEW + DEW ) * ( 1 - RT_CO_GEN_PCT  )

DDC_RT_LOAD_VOL <u>Hourly Day-Ahead Deviation and Headroom Charge Real-Time Load Imbalance Volume (MWh); represents the positive value of any</u> difference between Real-Time Actual Energy Withdrawal volume and Notification Deadline Load Zone Demand Forecast volume. = IF DEV_EXEMPT = ‘Y’ THEN 0 ELSE MAX [ ( [ (IF AEW > 0 THEN AEW ELSE AEI) + DRR_ADJ_MTR ] – NDL_DMD_FCST ) * ( 1 - RT_CO_LOAD_PCT ), 0] DDC_RT_PHYS_IMP_VOL <u>Hourly Day-Ahead Deviation and Headroom Charge Real-Time Physical Import Imbalance Volume (MWh); represents the total volume differences</u> between all Real-Time Import schedules at the Notification Deadline and the Real-Time Import schedules. CTS transactions are excluded from this calculation. = IF DEV_EXEMPT_PHYS = ‘Y’ THEN 0 ELSEIF RT_PHYS_TYPE = ’CTS’ THEN 0 ELSE MAX [ ( NDL_PHYSSeller   -  RT_PHYSSeller ),0] DDC_RT_PHYS_EXP_VOL <u>Hourly Day-Ahead Deviation and Headroom Charge Real-Time Physical Export Imbalance Volume (MWh); represents the total of volume differences</u> between Real-Time Export schedules and the Real-Time Export schedules at the Notification Deadline. CTS transactions are excluded from this calculation. = IF DEV_EXEMPT_PHYS = ‘Y’ THEN 0 ELSEIF RT_PHYS_TYPE = ’CTS’ THEN 0 ELSE MAX [ ( RT_PHYSBuyer   -  NDL_PHYSBuyer ), 0] DDC_RT_DRR1_VOL <u>Hourly Day-Ahead Deviation and Headroom Charge Real-Time DRR I Imbalance Volume (MWh); represents any deviation between the Targeted</u> Demand Reduction Level in effect at the Notification Deadline and the Dispatch Target for Energy. = IF RSG_XMPT = ’Y’ THEN 0 ELSE MAX [ (  NDL_ECON_MIN – RT_DSP_TARG_EN ) * ( 1 - RT_CO_GEN_PCT ), 0] DDC_RT_NDSP_VOL <u>Hourly Day-Ahead Deviation and Headroom Charge Real-Time NonDispatchable Volume (MWh): represents the positive of any difference</u> between the Non-Dispatchable Forecast in effect at the Notification Deadline and the Actual Energy Injection. = IF RSG_XMPT = ‘Y’ THEN 0 ELSE MAX [ ( NDL_NDSP_FCST – [ -1 * AEI ] ) * ( 1 - RT_CO_GEN_PCT ), 0]

DDC_RT_MR_ESR_VOL <u>Hourly Day-Ahead Deviation and Headroom Charge Real-Time Must Run ESR Volume (MWh): represents the total by Asset Owner of any</u> positive difference between the dispatch volume and the Economic Limit at the Notification Deadline based on the Commitment Status of the ESR. = IF RT_RSG_ELIGIBILITY = ‘Y’ OR RSG_XMPT  = ‘Y’ THEN 0 ELSE IF RT_CMT_STi = (Discharge OR Available) THEN ∑Interval [ MAX (RT_MIN_DSP _i_ – NDL_ECON_MIN, 0) / 12 ] ELSE IF RT_CMT_STi = Continuous THEN ∑Interval [ MAX (RT_MIN_DSP _i_ – MAX ( NDL_ECON_MAX, 0 ), 0) / 12 ] ELSE IF RT_CMT_STi = Charge THEN ∑Interval [ MIN (NDL_ECON_MAX – RT_MAX_DSPi, 0) / 12 ] DDC_RT_DR_ESR_VOL <u>Hourly Day-Ahead Deviation and Headroom Charge Real-Time De-Rate ESR Volume (MWh): represents the total by Asset Owner of any positive</u> difference between the Economic Limit at the Notification Deadline and the dispatch volume based on the Commitment Status of the ESR. = IF RT_RSG_ELIGIBILITY = ‘Y’ OR RSG_XMPT  = ‘Y’ THEN 0 ELSE IF RT_CMT_STi = (Discharge OR Continuous OR Available) THEN ∑Interval [ MAX (NDL_ECON_MAX – RT_MAX_DSPi, 0) / 12 ] ELSE IF RT_CMT_STi = Charge THEN ∑Interval [ MAX (NDL_ECON_MIN – RT_MIN_DSPi, 0) / 12 ]

### **D.14.6.2 Calculation for the DDC_DIST Component of the RT_RSG_DIST1 Charge Type**

*MISO_DDC_RATE <u>Hourly MISO Day-Ahead Deviation and Headroom Charge Rate ($/MWh); represents the Market-wide rate for Day-Ahead Deviations and</u> Headroom. =DDC_CREDIT / MAX(MISO_DDC_DEV_VOL + HEADROOM, ECON_COM_CAP_VOL)

DDC_CREDIT <u>Hourly MISO Day-Ahead Deviation and Headroom Credit ($): represents</u> the amount of Real-Time RSG Make-Whole Payments to be distributed via the Day-Ahead Deviations and Headroom Charge Rate. = IF

DDC_MWND + HEADROOM_NEED > = ECON_COM_CAP_VOL

THEN DDC_MWP ELSE IF DDC_MWND + HEADROOM_NEED  > 0 AND DDC_MWND + HEADROOM_NEED < ECON_COM_CAP_VOL THEN (DDC_MWND + HEADROOM_NEED) * (DDC_MWP / ECON_COM_CAP_VOL) ELSE IF DDC_MWND + HEADROOM_NEED < = 0 THEN 0 DDC_MWND <u>Hourly MISO Day-Ahead Deviation and Headroom Net Deviations</u> (MWh): represents the sum of all Notification Deadline deviations plus the sum of all RAC and Real-Time deviations. = DDC_NDL_CAP_VOL + DDC_NDL_LOAD_VOL + DDC_NDL_PHYS_IMP_VOL + DDC_NDL_PHYS_EXP_VOL + DDC_NDL_VIRT_VOL + DDC_NDL_FIN_VOL + DDC_NDL_DRR1_VOL + DDC_NDL_NDSP_VOL + DDC_NDL_CAP_ESR_VOL +DDC_RAC_DR_VOL + DDC_RAC_MR_VOL + DDC_RT_DR_VOL + DDC_RT_MR_VOL + DDC_RT_EXE_DFE_VOL + DDC_RT_LOAD_VOL + DDC_RT_PHYS_IMP_VOL + DDC_RT_PHYS_EXP_VOL + DDC_RT_DRR1_VOL + DDC_RT_NDSP_VOL + DDC_RT_DR_ESR_VOL + DDC_RT_MR_ESR_VOL ECON_COM_CAP_VOL <u>Hourly MISO Economically Committed Capacity Volume (MWh):</u> represents the sum of RT_MAX_DSP for all economically committed Resources. = MISO_RAC_MAX_DSP_VOL - MISO_CMC_MAX_DSP_VOL – MISO_VLR_MAX_DSP_VOL DDC_MWP <u>Hourly MISO Day-Ahead Deviation and Headroom Charge MWP ($):</u> represents the Real-Time RSG Make-Whole Payments attributable to Day-Ahead Deviations and Headroom Charges = ( MISO_RT_RSG_MWP * ( -1 ) )   – MISO_CMC_DIST – MISO_CMC_RES_ DIST - MISO_VLR_DIST – MISO_CMC_TA_TDR_DIST *MISO_RT_RSG_MWP <u>Hourly MISO Real-Time RSG MWPs Total Amount ($); represents the</u> sum of all Real-Time RSG Make-Whole Payments, excluding commitment cancellations.

=∑ MISO RAC (  IF CANCEL_FL = ‘Y’ THEN 0,  ELSE RT_RSG_ASSET_CR_HR   ) *MISO_CMC_DIST <u>Hourly MISO Constraint Management Charge Distribution Amount ($);</u> represents the hourly sum of RSG charges for the management of all Active Transmission Constraints for the Hour. = ∑ MISO ATC ( CMC_DIST ) *MISO_CMC_RES_DIST <u>Hourly MISO Constraint Management Charge Residual Distribution ($):</u> represents the amount of Hourly Active Transmission Constraint Management Charge MWP not collected via the Hourly MISO Constraint Management Charge Distribution Amount or the Hourly MISO Constraint Management Charge Topology Adjustment / Transmission De-rate Charge Distribution Amount. = (∑ MISO ATC_CMC_MWP) – MISO_CMC_DIST – MISO_CMC_TA_TDR_DIST *MISO_CMC_TA_TDR_DIST <u>Hourly MISO Constraint Managment Charge Topology Adjustment / Transmission De-rate Charge Distribution Amount ($); represents the</u> market-wide total of charges for Topology Adjustments and / or Transmission De-rates for all Active Transmission Constraints in the Hour. = ∑MISO ( ATC_CMC_TA_TDR_DIST ) ATC_CMC_TA_TDR_DIST <u>Hourly Constraint Management Charge Topology Adjustment / Transmission De-rate Distribution Amount ($); represents the total</u> charge for unit commitment by RAC to manage Topology Adjustments and Transmission De-rates for this Active Transmission Constraint. = ∑ ATC  ( ATC_CMC_TA_TDR_VOL * ATC_CMC_RATE ) *MISO_DDC_DEV_VOL <u>Hourly MISO Day-Ahead Deviation and Headroom Charge Deviation Volume (MWh); represents the sum of all AO’s deviations volumes for</u> the Hour. = ∑AO ( DDC_DEV_VOL ) *DDC_DEV_VOL <u>Hourly Day-Ahead Deviation and Headroom Charge Deviation Volume</u> (MWh); represents the net positive sum of all Notification Deadline deviations plus the sum of all RAC and Real-Time deviations. =   MAX ( DDC_NDL_CAP_VOL + DDC_NDL_LOAD_VOL + DDC_NDL_PHYS_IMP_VOL + DDC_NDL_PHYS_EXP_VOL +

DDC_NDL_VIRT_VOL + DDC_NDL_FIN_VOL + DDC_NDL_DRR1_VOL + DDC_NDL_NDSP_VOL+ DDC_NDL_CAP_ESR_VOL , 0 ) + DDC_RAC_DR_VOL + DDC_RAC_MR_VOL + DDC_RT_DR_VOL + DDC_RT_MR_VOL + DDC_RT_EXE_DFE_VOL + DDC_RT_LOAD_VOL + DDC_RT_PHYS_IMP_VOL + DDC_RT_PHYS_EXP_VOL + DDC_RT_DRR1_VOL + DDC_RT_NDSP_VOL + DDC_RT_DR_ESR_VOL + DDC_RT_MR_ESR_VOL

*MISO_RAC_MAX_DSP_VOL <u>Hourly MISO RAC Maximum Dispatch Volume (MWh); represents the</u> sum of RT_MAX_DSP for all RAC-Committed Resources. = ∑ MISO RAC (  RT_MAX_DSP )

- *MISO_CMC_MAX_DSP_VOL <u>Hourly MISO Constraint Management Charge Maximum Dispatch Volume (MWh); represents the sum of the RT_MAX_DSP of all units</u> committed in the RAC process to manage Active Transmission Constraints.

   - = ∑ MISO RAC_ATC ( RT_MAX_DSP * ( MIN ( CCF, 0 ) * -1 ) * CMC_ALC_FCT)

*MISO_VLR_MAX_DSP_VOL <u>Hourly MISO Voltage and Local Reliability Charge Maximum Dispatch Volume (MWh); represents the sum of the RT_MAX_DSP of all</u> Resources committed to manage Voltage and Local Reliability Issues. =∑ VLR IF VLR_FL = 1 THEN ( RT_MAX_DSP * VLR_ALC_FCT ) ELSE 0

*DDC_DIST <u>Hourly Day-Ahead Deviation and Headroom Charge Distribution Amount</u> ($); represents the total amount charged to the Asset Owner for their Day-Ahead Deviation and Headroom Charge Volume multiplied by the Day-Ahead Deviation and Headroom Charge Rate for the Operating Date. =  DDC_DEV_VOL * MISO_DDC_RATE *MISO_VLR_DIST <u>Hourly MISO Voltage and Local Reliability Charge Distribution Amount</u> ($); represents the market-wide hourly sum of RSG charges for all <u>Voltage and Local Reliability Commitments for the Hour.</u> = ∑ MISO ( VLR_DIST)

### **D.14.7 Charge Type Calculation for RT_RSG_DIST1**

- *^RT_RSG_DIST1_HR

<u>Hourly Real-Time RSG Distribution Amount ($); for an AO. This is the</u> hourly sum of the Constraint Management and Day Ahead Deviation / Headroom components of Real Time RSG Distribution. The result is rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

=  CMC_DIST +  DDC_DIST + VLR_DIST

- *RT_RSG_DIST1

<u>Daily Real-Time RSG Distribution Amount ($); for an AO.</u>

=ΣH ( RT_RSG_DIST1_HR )

## **D.15 Real-Time Revenue Sufficiency Guarantee Make Whole Payment Amount (RT_RSG_MWP)**

Resources that meet eligibility requirements that are economically committed by MISO , or Electric Storage Resources with a Commitment Status of Emergency, in the LAC or RAC process for the Real-Time Energy and Operating Reserve Market are guaranteed recovery of their Start-Up, No-Load, Energy (or Shut-Down, Hourly Curtailment and Energy Offer for Demand Response Resource-Type I), Additional Regulation Mileage, and Operating Reserve availability costs in this charge type. Start-Up, No-Load, and Energy Costs (or Shut-Down, Hourly Curtailment and Energy Costs) are collectively referred to as Total Production Costs.

MISO performs the RAC process to ensure that sufficient Resources are available and on-line to meet Load Forecast and Operating Reserve requirements projected for each hour of the Operating Day. After the Day-Ahead Energy and Operating Reserve Market is cleared, MISO performs the Real-Time related RAC process and may commit additional Resources beyond those cleared in the Day-Ahead Energy and Operating Reserve Market to meet the forecasted needs within MISO. The RAC process employs a Security Constrained Unit Commitment algorithm and is performed as necessary prior to, and throughout, the Operating Day.

On an hourly basis, the Post Operating Processor determines whether a Resource that was committed during the Real-Time related LAC or RAC process has met the eligibility requirements to ensure that Production Costs are guaranteed. The Real-Time settlement compares whether the asset's energy and Operating Reserve value for a committed period exceeds the guaranteed Production Costs for those hours. The asset's combined energy, Regulating Reserve, Spinning Reserve, Supplemental Reserve, Ramp Capability, and Short-Term Reserve market value is calculated without regard to FBTs. If the total value is less than the guaranteed Production Cost amount, the difference is credited to the AO as a Real-Time RSG MWP Amount.

The Real-Time related LAC or RAC process may commit a Resource multiple times in a single Operating Day. The contiguous hours that a Resource is committed by the LAC or RAC process are referred to as the commitment period. Each commitment period

must be separated by at least one hour where the asset was ineligible to receive a Revenue Sufficiency MWP. Production Costs are guaranteed by commitment period.

Real-Time RSG MWP Amounts will be adjusted in the event a Resource fails the RealTime RSG Full Payment Criteria. An adjusted Real-Time RSG MWP Amount will account for any additional energy margin for the Resource’s Non-Excessive Energy output above the Eligible Megawatt Hour value. For additional information regarding the RT RSG Full Payment Criteria, please refer to the Post Operating Processor Calculation Guide.

Real-Time RSG MWP Amounts associated with Generation Resources economically committed for purposes other than Voltage and Local Reliability (VLR) may be mitigated by asset by day when Production Costs for the Operating Day exceed the IMM's predetermined reference tolerances. There is no mitigation applied to Demand Response Resources-Type I or Demand Response Resources-Type II. The IMM mitigating actions are designed to prevent AOs from exercising undue influence when their Generation Resources are known to be in demand for reliability in a local area. The settlement statement displays an "IMM RSG MITIGATION" flag indicating when a particular generation asset Real-Time RSG MWP Amount has been mitigated.

Real-Time RSG MWP Amounts may also be mitigated for Generation Resources by asset by day for Voltage and Local Reliability Commitment (VLRC) requirements. Mitigation may be warranted when any of the following values exceed the Independent Market Monitor’s (IMM’s) pre-determined reference tolerances:

- Generation Offers

- Economic Minimum

- Minimum Run Time

An IMM RSG MITIGATION value of "N" indicates no mitigation had been performed; a value of "Y" indicates that the Real-Time RSG MWP was mitigated for the Operating Day.

When no mitigation had been performed the IMM values are not displayed on the Settlement Statement

The Real-Time RSG MWP Amount, including determinants, is displayed on the RealTime Energy and Operating Reserve Market Settlement Statement.

### **D.15.1 Calculation Inputs for RT_RSG_MWP**

*RT_RSG_ELIG_MWH <u>Real-Time RSG Eligible MWH (MWh); this value represents the eligible</u> energy output of a Resource during the Real-Time commitment period.

*RT_IMM_RSG_MWH Hourly Real-Time Mitigated RSG MWH (MWh); this value represents the mitigated eligible energy output of a Resource during the Real-Time commitment period.

*RT_RSG_PC

<u>Real-Time RSG Production Cost (Offer) Amount ($); hourly production</u> Offer calculated by DART that includes Start-Up (Shut-Down), No-Load (Hourly Curtailment), Energy Offer, Regulation Mileage Offer, and any applicable Operational Reserve availability cost. DART averages awarded production Offers across the entire hourly commitment period. Commitment periods spanning midnight averages all Start-Up (ShutDown) cost across the start of the commitment period in the prior Operating Day. DART determines each Resource’s eligibility for full or partial Start-Up (Shut-Down) reimbursement based upon any previous status including whether it is a hot, intermediate or cold start condition. The total hourly eligible production Offer value is calculated by DART for each Generator and provided to Market Settlements. Production Offers are shown as positive values. The Real-Time production Offers only display on statements when values have been provided by the DART. In the absence of any displayed values, the participant assumes they are zero for every hour.

*RT_RSG_MIT_PC <u>Real-Time Mitigated RSG Production Cost Amount ($); hourly mitigated</u> Start-Up, No-Load, Energy Offer, Regulation Mileage Offer, and any applicable Operational Reserve availability cost amounts for a Generation Resource, provided by the IMM. Mitigated production Offers are shown as positive values. Real-Time IMM production Offers only display on statements when values have been provided by the DART or

||the IMM System. In the absence of any displayed values, the participant<br>assumes they are zero for every hour.|
|---|---|
|*RT_REG_AC|Real-Time Regulating Reserve Availability Cost($); hourly cost to<br>provide the Regulating Reserve service and Regulation Mileage. This<br>amount is based on the Regulation Availability Offer and the Regulating<br>Mileage Offer for the eligible Resource.|
|*RT_SPIN_AC|Real-Time Spinning Reserve Availability Cost($); hourly cost to provide<br>the Spinning Reserve service. This amount is based on the Spinning<br>Availability Offer for the eligible Resource.|
|*RT_SUPP_AC|Real-Time Supplemental Reserve Availability Cost($); hourly cost to<br>provide the Supplemental Reserve service. This amount is based on the<br>Supplemental Availability Offer for the eligible Resource.|
|*RT_REG_MIT_AC|Real-Time Regulation Reserve Mitigated Availability Cost($); hourly cost<br>to provide the Regulating Reserve service for a Generation Resource.<br>This amount is provided by the Independent Market Monitor.|
|*RT_SPIN_MIT_AC|Real-Time Spinning Reserve Mitigated Availability Cost($); hourly cost<br>to provide the Spinning Reserve service for a Generation Resource. This<br>amount is provided by the Independent Market Monitor.|
|*RT_SUPP_MIT_AC|Real-Time Supplemental Reserve Mitigated Availability Cost($); hourly<br>cost to provide the Supplemental Reserve service for a Generation<br>Resource. This amount is provided by the Independent Market Monitor.|
|*RT_RSG_ELIGIBILITY|Real-Time RSG Eligibility(flag); an hourly flag that indicates whether an<br>asset is eligible to receive their Production Costs for the Hour. The<br>eligibility is determined by DART as the Real-Time Energy and Operating<br>Reserve Market is cleared. A "Y" indicates the asset is eligible for the<br>Hour and a "N" indicates the asset is not eligible for the Hour. Real-Time<br>RSG eligibility status only displays on statements when production Offer<br>values have been provided by the DART or the IMM System. In the<br>absence of any displayed values, the participant assumes the unit<br>eligibility is “N”.|
|* IMM(RT)_RSG_MITIGATION|Daily Real-Time IMM RSG Mitigation flag (Y or N); a daily flag indicating<br>whether a Generation Resource asset's Real-Time revenue sufficiency|

||MWP had been mitigated by the IMM. An IMM RSG MITIGATION value<br>of "N" indicates no mitigation had been performed; a value of "Y"<br>indicates that the Real-Time RSG MWP was mitigated for the Operating<br>Day for the generation asset.|
|---|---|
|*RT_RSG_ENER_REV|Hourly Real-Time Non-Excessive Energy Amount($); the hourly amount<br>of Non-Excessive Energy revenue in the Real-Time Energy and<br>Operating Reserve Market by a qualified Resource during the Real-Time<br>commitment.|
|*RT_RSG_ENER_MIT_REV|Hourly Real-Time Mitigated Energy Amount($); the hourly amount of<br>Mitigated Energy revenue in the Real-Time Energy and Operating<br>Reserve Market by a qualified Resource during the Real-Time<br>commitment.|
|*RT_RSG_REG_REV|Hourly Real-Time Regulation Amount($); the hourly amount of<br>Regulating Reserve and Additional Regulation Mileage revenue in the<br>Real-Time Energy and Operating Reserve Market by a qualified<br>Resource during the Real-Time commitment.|
|*RT_RSG_SPIN_REV|Hourly Real-Time Spinning Reserve Amount($); the hourly amount of<br>Spinning Reserve revenue in the Real-Time Energy and Operating<br>Reserve Market by a qualified Resource during the Real-Time<br>commitment.|
|*RT_RSG_SUPP_REV|Hourly Real-Time Supplemental Reserve Amount($); the hourly amount<br>of Supplemental Reserve revenue in the Real-Time Energy and<br>Operating Reserve Market by a qualified Resource during the Real-Time<br>commitment.|
|*RT_RSG_RC_REV|Hourly Real-Time Ramp Capability Amount($); the hourly amount of Up<br>Ramp Capability and Down Ramp Capability revenue in the Real-Time<br>Energy and Operating Reserve Market during the Real-Time<br>commitment.|
|*RT_RSG_STR_REV|Hourly Real-Time Short-Term Reserve Amount($); the hourly amount of<br>Short-Term Reserve revenue in the Real-Time Energy and Operating<br>Reserve Market by a qualified Resource during the Real-Time<br>commitment.|

|*RT_RSG_CRADJ_REV|Real-Time Contingency Reserve Adjustment Amount($); the Day-Ahead<br>Contingency Reserve margin lost on a qualified Resource during the<br>hours a Resource is committed in the Real-Time Market, plus any<br>additional required Minimum Down Time. This amount takes into<br>consideration the volume of Contingency Reserves cleared in the Day-<br>Ahead Market but not cleared the Real-Time Market as a result of being<br>committed by MISO to provide Energy in the Real-Time Market.  This<br>adjustment amount will be accounted for in the first hour of the eligible<br>commitment period.|
|---|---|
|*RT_RSG_STRADJ_REV|Real-Time Short-Term Reserve Adjustment Amount($); the Day-Ahead<br>Short-Term Reserve margin lost on a qualified Resource during the<br>hours a Resource is committed in the Real-Time Market, plus any<br>additional required Minimum Down Time. This amount takes into<br>consideration the volume of Short-Term Reserves cleared in the Day-<br>Ahead Market but not cleared the Real-Time Market as a result of being<br>committed by MISO to provide Energy in the Real-Time Market.  This<br>adjustment amount will be accounted for in the first hour of the eligible<br>commitment period.|
|* NRGA|Net Regulation Generation Adjustment($) for a Resource; Please refer<br>to the previously defined calculation definition of this component.|
|*RT_RSG_ADD_EN_MARGIN|Hourly Real-Time RSG Additional Energy Margin Amount ($);the hourly<br>additional energy margin to be incorporated into the Hourly<br>RT_MKT_EN_VAL Amount for Resources that fail the RT RSG MWP<br>Full Payment Criteria.|
|*RT_DB_ELMP_MWP|Hourly Real-Time Make-Whole Payment Amount($): for EAR Wheel-Out<br>Schedule.|

### **D.15.2 Real-Time Intermediate Calculations for RT_RSG_MWP**

RT_MKT_EN_VAL <u>Hourly Real-Time Market Energy Amount ($); this amount represents the</u> hourly Real-Time value when it is committed by MISO. The calculation is performed for every Hour where the DART has determined the asset has met the eligibility requirement for the Hour. The value is calculated by adding up Energy revenue, NRGA revenue, Operating Reserve revenue, Ramp Capability revenue, Contingency Reserve Adjustment revenue, Short-Term Reserve Revenue, and Short-Term Reserve Adjustment Revenues. This amount accounts for any additional energy margin on

the Non-Excessive Energy output above the Eligible Megawatt Hour value for use in the Revenue portion of the Real-Time RSG MWP calculation.

= IF RT_RSG_ELIGIBILITY   =   "Y" , THEN   [   RT_RSG_ENER_REV   + (   NRGACN   *   -1   )  +  RT_RSG_REG_REV  + RT_RSG_SPIN_REV + RT_RSG_SUPP_REV + RT_RSG_ADD_EN_MARGIN + RT_RSG_RC_REV + RT_RSG_CRADJ_REV + RT_RSG_STR_REV + RT_RSG_STRADJ_REV ],

ELSE   0   }

RT_IMM_MKT_EN_VAL

<u>Hourly Real-Time Market Energy Amount ($); this amount represents the</u> hourly IMM Mitigated Real-Time value when it is committed by MISO. The calculation is performed for every Hour where the DART has determined the asset has met the eligibility requirement for the Hour, and the resource has been mitigated by IMM. The value is calculated by adding up adding up Mitigated Energy revenue, Operating Reserve revenue, Ramp Capability revenue, Contingency Reserve Adjustment revenue, Short-Term Reserve Revenue, and Short-Term Reserve Adjustment Revenues. This amount accounts for any additional energy margin on the Non-Excessive Energy output above the Eligible Megawatt Hour value for use in the Revenue portion of the Real-Time RSG MWP calculation.

= IF RT_RSG_ELIGIBILITY   =   "Y"  AND IMM(RT) _RSG_MITIGATION =   "Y" ,

THEN   [   RT_RSG_ENER_MIT_REV   +

(   NRGACN   *   -1   )  +  RT_RSG_REG_REV  + RT_RSG_SPIN_REV + RT_RSG_SUPP_REV + RT_RSG_ADD_EN_MARGIN + RT_RSG_RC_REV + RT_RSG_CRADJ_REV + RT_RSG_STR_REV + RT_RSG_STRADJ_REV ], ELSE   0   }

RT_PC_AMT

<u>Hourly Real-Time RSG Production Cost Amount for an eligible Resource asset ($); The RSG Production Cost credit amount.</u> = IF {   [   RT_RSG_ELIGIBILITY   =   "Y"   ]   , THEN   RT_RSG_PC   ,   ELSE   0   )

|RT_PC_AMT_MIT|Hourly Real-Time Mitigated RSG Production Cost Amount for a<br>Generation Resource asset($);<br>= IF {   IMM(RT)_RSG_MITIGATION   =   "Y"<br>THEN  RT_RSG_MIT_PC ,<br>ELSE   0   }|
|---|---|
|RT_RSG_EN_VAL_CP|Commitment Period Real-Time Market Energy Amount($); this amount<br>represents the total commitment period Real-Time value. A commitment<br>period is defined as the contiguous hours where the asset has been<br>determined by the DART to be eligible for Real-Time RSGs.<br>Commitment periods are limited to the Operating Day. This equation is<br>performed for each commitment period for an asset for an Operating<br>Day.<br>= ΣH( RT_MKT_EN_VAL )|
|RT_RSG_EN_VAL_MIT_CP|Commitment Period Real-Time Market Mitigated Energy Amount($); this<br>amount represents the total commitment period Real-Time value. A<br>commitment period is defined as the contiguous hours where the asset<br>has been determined by the DART to be eligible for Real-Time RSGs.<br>Commitment periods are limited to the Operating Day. This equation is<br>performed for each commitment period for an asset for an Operating<br>Day.<br>= ΣH( RT_IMM_MKT_EN_VAL )|
|RT_PC_AMT_CP|Commitment Period Real-Time RSG Production Cost Amount($); this<br>amount represents the total commitment period Real-Time production<br>Offer. A commitment period is defined as the contiguous hours where the<br>asset has been determined by the DART to be eligible for Real-Time<br>RSGs. Commitment periods are limited to the Operating Day. This<br>equation is performed for each commitment period for an asset for an<br>Operating Day.<br>= ΣH( RT_PC_AMT )|
|RT_PC_AMT_MIT_CP|Commitment Period Real-Time Mitigated RSG Production Cost Amount<br>($); this amount represents the total commitment period Real-Time<br>mitigated production Offer for a Generation Resource. A commitment<br>period is defined as the contiguous hours where the asset has been<br>determined by the DART to be eligible for Real-Time RSGs.<br>Commitment periods are limited to the Operating Day. This equation is|

performed for each commitment period for an asset for an Operating Day. = ΣH ( RT_PC_AMT_MIT )

RT_RSG_CP_HR <u>Commitment Period Real-Time RSG Credit Hour Count (Integer); the</u> number of hours in a commitment period. A commitment period is defined as the contiguous hours where the asset has been determined by the DART to be eligible for Real-Time RSGs. Commitment periods are limited to the Operating Day. = ΣH  [ IF ( RT_RSG_ELIGIBILITY  =   "Y" ) , THEN   1 , ELSE   0   ]

RT_MWP_AMT_CP <u>Commitment Period Real-Time RSG MWP Amount ($); represents for a</u> commitment period, the total amount of production costs not covered by the asset's energy value. This equation is performed for all commitment periods for an asset for an Operating Day.

= MAX [  0 ,   (   RT_PC_AMT_CP   -   RT_RSG_EN_VAL_CP   )   ]

*^RT_ASOF_MWP <u>Hourly Real-Time As Offered MWP for a Resource asset ($); the total</u> calculated MWP by Hour for a Resource asset based on the participant’s offered data. Each Hour is rounded to the nearest cent with any rounding error being carried forward to the next commitment period in the Operating Day. Rounding error does not carry from one Operating Day to another. This equation is performed for each commitment period Hour of an Operating Day with each commitment period using its own corresponding MWP divided by the number of eligible hours of the commitment period.

= IF [   RT_RSG_ELIGIBILITY   =   "Y" , THEN   (   RT_MWP_AMT_CP   /   RT_RSG_CP_HR   )   , ELSE   0   ]

RT_MWP_MIT_AMT_CP <u>Commitment Period Real-Time Mitigated RSG MWP Amount ($);</u> represents for a commitment period, the total amount of production Offers not covered by the Generation Resource asset's energy value. This equation is performed for all commitment periods for an asset for an Operating Day. = MAX   [  0 ,  (  RT_PC_AMT_MIT_CP -   RT_RSG_EN_VAL_MIT_CP ) ]

*^RT_IMM_MWP

<u>Hourly Real-Time IMM MWP for a generation asset ($); the total</u> calculated MWP by Hour for a Generation Resource asset if the asset is mitigated by the IMM. Each Hour is rounded to the nearest cent with any rounding error being carried forward to the next commitment period in the Operating Day. Rounding error does not carry from one Operating Day to another. This equation is performed for each commitment period Hour of an Operating Day with each commitment period using its own corresponding MWP divided by the number of eligible hours of the commitment period.

= IF [   RT_RSG_ELIGIBILITY   =   "Y" AND IMM(RT)_RSG_MITIGATION   =   "Y",

THEN   (   RT_MWP_MIT_AMT_CP   /   RT_RSG_CP_HR   )   , ELSE   0   ]

RT_RSG_ASSET_CR_HR <u>Hourly Real-Time RSG Credit Amount for a Generation Resource asset</u> ($); this is the hourly credit amount that a Generation Resource receives for the Real-Time Energy and Operating Reserve Market. When the daily total credit amount exceeds the IMM's predetermined thresholds, then the hourly credit is reduced to the hourly IMM calculated credit amount. = IF IMM(RT)__RSG_MITIGATION =  “N” ,

THEN RT_ASOF_MWP * -1 + RT_DB_ELMP_MWP * -1, ELSE RT_IMM_MWP * -1 + RT_DB_ELMP_MWP * -1

### **D.15.3 Charge Type Calculation for RT_RSG_MWP**

*^RT_RSG_MWP_HR

<u>Hourly Real-Time RSG MWP Amount ($); this is the hourly AO total</u> credit amount for all their assets. The formula result is per hour. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

= ΣAssets ( RT_RSG_ASSET_CR_HR ) for Generation Resources + ΣAssets [ ( RT_ASOF_MWP ) *(-1) ] for Demand Response Resources-Type I and Type II

*RT_RSG_MWP

<u>Daily Real-Time RSG MWP Amount ($); this is the hourly asset credit</u> amount summed for all hours of the day for an AO. = ΣH ( RT_RSG_MWP_HR )

## **D.16 Real Time Price Volatility Make-Whole Payment Amount (RT_PV_MWP)**

The Real-Time Price Volatility Make-Whole Payment Charge Type is comprised of the Day-Ahead Margin Assurance Payment (DAMAP) amount and the Real-Time Offer Revenue Sufficiency Guarantee Payment amount (RT_ORSGP). The Day-Ahead Margin Assurance Payment amount is intended to compensate an eligible Resource for market conditions that would erode the margin earned in the Day-Ahead such as RT dispatch less than their DA schedule and/or adverse energy or Operating Reserves pricing. Resources that are committed in the Day-Ahead or Real-Time Energy and Operating Reserve Markets and are not otherwise eligible for the RT RSG Make-Whole Payment can be eligible for the Real-Time Offer Revenue Sufficiency Guarantee Payment under certain circumstances. Additional information about DA_MAP and RT_ORSGP can be found in the Post Operating Processor Calculation Guide.

### **D.16.1 Calculation Inputs for RT_PV_MWP**

*DA_MAP_FL <u>Day-Ahead Margin Assurance Payment Flag (unity); for a Resource.</u> This billing determinant indicates whether the Resource is eligible for Day Ahead Margin Assurance Preservation Payment. “Y” indicates the Resource is eligible for payment and “N” indicates the Resource is not eligible. *DAMAP_EN_CON <u>Day-Ahead Margin Assurance Payment Energy Contribution ($); for a</u> Resource. Represents the portion of the DAMAP as a result of energy dispatch from MISO. Please refer to the Post Operating Processor Calculation Guide for the calculation definition of this component.

- *DAMAP_ELIG_RMVL_FL <u>DAMAP Eligibility Removal Flag; for a Resource. Represents whether</u> the Resource received the DAMAP credit. “Y” indicates the Resource is ineligible for payment and “N” indicates the Resource is eligible.

- *DAMAP_REG_CON <u>Day-Ahead Margin Assurance Payment Regulating Reserve Contribution</u> ($); for a Resource represents the portion of the DAMAP as a result of Regulating Reserve clearing by MISO and any amount of Additional Regulation Mileage. Please refer to the Post Operating Processor Calculation Guide for the calculation definition of this component.

|*DAMAP_SPIN_CON|Day-Ahead Margin Assurance Payment Spinning Reserve Contribution<br>($); for a Resource. Represents the portion of the DAMAP as a result of<br>Spinning Reserve clearing by MISO. Please refer to the Post Operating<br>Processor Calculation Guide for the calculation definition of this<br>component.|
|---|---|
|*DAMAP_SUPP_CON|Day-Ahead Margin Assurance Payment Supplemental Reserve<br>Contribution($); for a Resource; Represents the portion of the DAMAP<br>as a result of Supplemental Reserve clearing by MISO. Please refer to<br>the Post Operating Processor Calculation Guide for the calculation<br>definition of this component.|
|*DAMAP_DRC_CON|Day-Ahead Margin Assurance Payment Down Ramp Capability<br>Contribution($); for a Resource; Represents the portion of the DAMAP<br>as a result of Down Ramp Capability clearing by MISO. Please refer to<br>the Post Operating Processor Calculation Guide for the calculation<br>definition of this component.|
|*DAMAP_URC_CON|Day-Ahead Margin Assurance Payment Up Ramp Capability<br>Contribution($); for a Resource; Represents the portion of the DAMAP<br>as a result of Up Ramp Capability clearing by MISO. Please refer to the<br>Post Operating Processor Calculation Guide for the calculation definition<br>of this component.|
|*DAMAP_STR_CON|Day-Ahead Margin Assurance Payment Short-Term Reserve<br>Contribution($); for a Resource. Represents the portion of the DAMAP<br>as a result of Short-Term Reserve clearing by MISO. Please refer to the<br>Post Operating Processor Calculation Guide for the calculation definition<br>of this component.|
|*PERF_FCT|Performance Factor(factor); for a Resource; Represents the hourly<br>eligible percentage of make whole payment as a result of how closely a<br>Resource follows Dispatch instructions.  Please refer to the Post<br>Operating Processor Calculation Guide for the calculation definition of<br>this component.|
|*RR_FCT|Ramp Rate Factor(factor); for a Resource; Represents the hourly<br>eligible percentage of make whole payment as a result of the ratio that<br>the time-weighted Real-Time Ramp Rate deviates from the Day-Ahead|

||Ramp Rate.  Please refer to the Post Operating Processor Calculation<br>Guide for the calculation definition of this component.|
|---|---|
|*RT_ORSGP_FL|Real-Time Offer Revenue Sufficiency Guarantee Flag(Unity); for a<br>Resource; Represents whether the Resource received the RTORSGP<br>credit. “Y” indicates the Resource is eligible for payment and “N”<br>indicates the Resource is not eligible.|
|*RT_ORSGP_IE|Real-Time ORSGP Incremental Energy Cost($); for a Resource. This<br>amount represents the Incremental Energy cost for an eligible Resource.<br>Please refer to the Post Operating Processor Calculation Guide for the<br>calculation definition of this component.|
|*RTORSGP_REG_AC|Real-Time Additional Regulation Reserve Cost($); for a Resource.<br>Hourly cost to provide the Regulating Reserve service and Additional<br>Regulation Mileage. This amount is based on the Regulation Reserve<br>Availability Offer for the eligible Resource and the Real-Time Regulation<br>Mileage Offer. Please refer to the Post Operating Processor Calculation<br>Guide for the calculation definition of this component for an eligible<br>Resource.|
|*RTORSGP_SPIN_AC|Real-Time Additional Spinning Reserve Cost($); for a Resource. Hourly<br>cost to provide the Spinning Reserve service. This amount is based on<br>the Spinning Reserve Availability Offer for the eligible Resource. Please<br>refer to the Post Operating Processor Calculation Guide for the<br>calculation definition of this component for an eligible Resource.|
|*RTORSGP_SUPP_AC|Real-Time Additional Supplemental Reserve Cost($); for a Resource.<br>Hourly cost to provide the Supplemental Reserve service. This amount is<br>based on the Supplemental Reserve Availability Offer for the eligible<br>Resource. Please refer to the Post Operating Processor Calculation<br>Guide for the calculation definition of this component for an eligible<br>Resource.|
|*RTORSGP_ELIG_RMVL_FL|RTORSGP Eligibility Removal Flag;for a Resource. Represents whether<br>the Resource received the RTORSGP credit. “Y” indicates the Resource<br>is ineligible for payment and “N” indicates the Resource is eligible.|
|RTORSGP_EN_REV|Real-Time Hourly Energy Revenue($); for a Resource. Please refer to<br>the Post Operating Processor Calculation Guide for the calculation<br>definition of this component for an eligible Resource.|

|RTORSGP_AS_REV|Real-Time Hourly Ancillary Service Revenue($); for a Resource. Please<br>refer to the Post Operating Processor Calculation Guide for the<br>calculation definition of this component for an eligible Resource.|
|---|---|
|RTORSGP_RC_REV|Real-Time Hourly Ramp Capability Revenue($); for a Resource. Please<br>refer to the Post Operating Processor Calculation Guide for the<br>calculation definition of this component for an eligible Resource.|
|RTORSGP_STR_REV|Real-Time Hourly Short-Term Reserve Revenue ($); for a Resource.<br>Please refer to the Post Operating Processor Calculation Guide for the<br>calculation definition of this component for an eligible Resource.|
|*NRGA|Net Regulation Generation Adjustment($); for a Resource. Please refer<br>to the previously defined calculation definition of this component.|

### **D.16.2 Intermediate Calculations for RT_PV_MWP**

No Intermediate Calculations

### **D.16.3 Charge Type Calculation for RT_PV_MWP**

*DA_MAP <u>Hourly Day-Ahead Margin Assurance Payment ($); for a Resource; this</u> represents the total DAMAP amount in an hour.

= [   {   MIN   (   DAMAP_EN_CON   +   DAMAP_REG_CON   + DAMAP_SPIN_CON   + DAMAP_SUPP_CON + DAMAP_DRC_CON + DAMAP_URC_CON + DAMAP_STR_CON )   ,   0   }   *   {   IF   ( DA_MAP_FL =”Y”,   THEN 1,   ELSE   0   )   }   ]

*RTORSGP <u>Real-Time Hourly Offer Revenue Sufficiency Guarantee Payment ($); for</u> a Resource.

= [   {   MIN   (   (   RTORSGP_EN_REV   +   RTORSGP_AS_REV + RTORSGP_RC_REV  + RTORSGP_STR_REV  )   - (   RTORSGP_IE   + RTORSGP_REG_AC   +   RTORSGP_SPIN_AC   + RTORSGP_SUPP_AC +   NRGA   )   ),   0   }   *   {   IF   ( RT_ORSGP_FL   =   ”Y”,   THEN 1,   ELSE   0   )   }   ]

*^RT_PV_MWP_HR <u>Hourly Real-Time Price-Volatility Make Whole Payment Amount ($); for</u> an Asset Owner. This represents the hourly PV_MWP amount for an AO. The formula result is rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

= = [   {  IF DAMAP_ELIG_RMVL_FL = ”N”, THEN    ΣAsset ( DA_MAP )   * (   PERF_FCT   )   *   (   RR_FCT   ), ELSE 0   }   +   {   IF RTORSGP_ELIG_RMVL_FL = ”N”, THEN       ΣAsset ( RTORSGP )   *   ( PERF_FCT   )   *   (   RR_FCT   ) , ELSE 0      }   ]

*RT_PV_MWP <u>Daily Real-Time Price-Volatility Make Whole Payment Amount ($); for an</u> Asset Owner. This represents the daily PV_MWP total amount for an AO in an Operating Day.

= ΣH (   RT_PV_MWP_HR   )

## **D.17 Real-Time Virtual Energy Amount (RT_VIRT_EN)**

The Real-Time Virtual Energy Amount represents an AO's total Real-Time net cost (or credit) associated with the AO's Day-Ahead net virtual schedules being backed out, or unwound, in the Real-Time Energy and Operating Reserve Market. The Real-Time virtual schedule volume is equal to the Day-Ahead volume multiplied by minus one. The Real-Time Virtual Energy Amount is calculated hourly for all schedules and summed into a daily total per AO.  Virtual Transactions on Commercial Pricing Nodes identified as a Forced-Off Asset will be adjusted by the product of the transaction volume and the difference between Real-Time Ex-Post LMP and Day-Ahead Ex-Post LMP. This adjustment is added to the Real-Time Virtual Energy Amount.

For each AO, the Settlement Statement shows the total net cleared bid and offered volume by Commercial Pricing Node by hour.

The Real-Time Virtual Energy Amount, including determinants, is displayed on the RealTime Energy and Operating Reserve Market Settlement Statement.

### **D.17.1 Calculation Inputs for RT_VIRT_EN**

*DA_LMP_EN <u>Hourly Day-Ahead LMP ($/MWh); at a Commercial Pricing Node. The</u> Day-Ahead Energy and Operating Reserve Market clearing price for Energy at a given Commercial Pricing Node in the Transmission Provider Region, which is equivalent to the marginal cost of serving demand at the Commercial Pricing Node. The Day-Ahead LMP includes the Marginal Congestion Component (MCC) and the Marginal Losses Component (MLC).

*FOA_FL Hourly Forced-Off Asset Flag (flag); for a Commercial Pricing Node.  The flag is set to ‘Y’ when an FOA Event is declared and the resource is located in the FOA Event area and is eligible per Schedule 54. *RT_LMP_EN <u>Hourly Real-Time LMP ($/MWh); at a Commercial Pricing Node. The</u> Real-Time Energy and Operating Reserve Market clearing price for Energy at a given Commercial Pricing Node in the Transmission Provider Region, which is equivalent to the marginal cost of serving demand at the Commercial Pricing Node. The Real-Time Locational Margin Price includes the MCC and the MLC.

*DA_VSCHD

<u>Hourly Day-Ahead Net Virtual Schedule Volume at a Commercial Pricing Node (MWh); for an AO. The Day-Ahead Net Virtual Schedule Volume is</u> the net Day-Ahead Energy and Operating Reserve Market cleared Bid and Offered Virtual Schedule volume by AO by Commercial Pricing Node by hour. A positive volume represents a net Load obligation and a negative volume represents a net supply obligation.

### **D.17.2 Intermediate Calculations for RT_VIRT_EN**

*FOA_VIRT_VOL

<u>Hourly Forced-Off Asset Virtual Transaction Volume at a Commercial</u> Pricing Node (MWh); for an AO. =  IF FOA_FL = Y THEN DA_VSCHD ELSE 0

*FOA_VIRT_ADJ <u>Hourly Forced-Off Asset Virtual Adjustment Amount ($); for an AO</u> = ΣTransactions ( FOA_VIRT_VOL * (RT_LMP_EN – DA_LMP_EN ))

RT_VIRT_EN_AMT

<u>Hourly Real-Time Virtual Energy Amount ($); for a CPNode. The hourly</u> total due MISO from an AO for backing out all the AO's net Day-Ahead Virtual schedules.

= ΣTransactions (   DA_VSCHD   *   RT_LMP_EN *   ( -1 ))

### **D.17.3 Charge Type Calculation for RT_VIRT_EN**

*^RT_VIRT_EN_HR

<u>Hourly Real-Time Virtual Energy Amount ($); for an AO. The hourly total</u> due MISO from an AO for backing out all the AO's net Day-Ahead Virtual schedules, plus any adjustments due to an FOA Event.. The formula result is per Hour and rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

=  RT_VIRT_EN_AMT + FOA_VIRT_ADJ

*RT_VIRT_EN

<u>Real-Time Virtual Energy Amount ($); for an AO. The daily total due</u> MISO from an AO for backing out all the AO's net Day-Ahead Virtual schedules.

= ΣH   ( RT_VIRT_EN_HR )

## **D.18 Real Time Regulation Amount (RT_ASM_REG)**

The Real-Time Regulation Amount represents an AO’s compensations for Regulating Reserve in the Real-Time Energy and Operating Reserve Market, net of Regulating Reserve amounts in the Day-Ahead Energy and Operating Reserve Market. This amount also includes any Real-Time Mileage Total Make-Whole Payment, Additional Regulation Mileage payment, and Undeployed Regulation Mileage Amount.

The Real-Time Regulation Amount, Real-Time Mileage Total Make-Whole Payment, Additional Regulation Mileage payment, and Undeployed Regulation Mileage Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Real-Time statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM _._

### **D.18.1 Calculation Inputs for RT_ASM_REG**

*DA_MIL_POT_MWP <u>Day Ahead Mileage Potential Make-Whole Payment ($): at a Commercial</u> Pricing Node. The potential Make-Whole Payment to a Resource with undeployed Regulating Mileage *DA_UNUSED_MARGIN <u>Day Ahead Unused Net Positive Margin ($): at a Commercial Pricing</u> Node. The amount of unused margin based on the costs and revenues associated with Energy, Regulating Reserve, Spinning Reserve, Supplemental Reserve, and applicable Startup Cost and No Load Cost in the Day-Ahead Energy and Operating Reserve Market. *RT_MIL_POT_MWP <u>Real-Time Mileage Potential Make-Whole Payment ($): at a Commercial</u> Pricing Node. The potential Make-Whole Payment to a Resource with undeployed Regulating Mileage *RT_UNUSED_MARGIN <u>Real-Time Unused Net Positive Margin ($): at a Commercial Pricing</u> Node. The amount of unused margin based on the costs and revenues associated with the net Energy, Regulating Reserve, Spinning Reserve,

Supplemental Reserve, and applicable Startup Cost and No Load Cost in the Real-Time Energy and Operating Reserve Market. * REG_MIL_UNDP_AMT <u>Regulation Mileage Undeployed Amount ($): at a Commercial Pricing</u> Node. The charge to the Regulating Resource for its Regulation Mileage below the Hourly Real-Time Cleared Regulating Reserve based on the Real-Time Regulation Mileage MCP. *ADD_REG_MIL_VOL <u>Additional Regulation Mileage Volume (MWh); at a Commercial Pricing</u> Node. The amount of Target Regulation Mileage above the Hourly RealTime Cleared Regulating Reserve. *DA_SET_REG_VOL <u>Hourly Day-Ahead Regulation Operation Volume (MWh); the amount of</u> Regulating Reserve in the Day-Ahead Energy and Operating Reserve Market for a qualified Resource. **RT_SET_REG_MW <u>Real Time Regulation Operation Volume (MWh); at a Commercial</u> Pricing Node. The amount of Regulating Reserve in the Real-Time Energy and Operating Reserve Market for a qualified Resource. **RT_REG_MIL_MCP <u>Real Time Regulation Mileage Market Clearing Price ($/MW); at a</u> Commercial Pricing Node. **RT_REG_MCP <u>Real Time Regulating Reserve Market Clearing Price ($/MWh); at a</u> Commercial Pricing Node. **D.18.2 Intermediate Calculations for RT_ASM_REG** *RT_MIL_TOT_MWP Hourly Real Time Mileage Total Make-Whole Payment ($);for a CP Node.  The amount necessary to keep a Resource whole to its offered costs for any Undeployed Regulation Mileage. =∑CN (MAX(DA_MIL_POT_MWPCN - DA_UNUSED_MARGINCN,0) + MAX(RT_MIL_POT_MWPCN - RT_UNUSED_MARGINCN,0)) RT_REG_AMT <u>Hourly Real-Time Regulation Amount ($);  for a CP Node.</u> = ∑interval  ( ( ( RT_SET_REG_MW – DA_SET_REG_VOL ) * RT_REG_MCP ) / 12 ) RT_ADD_REG_MIL_AMT <u>Hourly Real-Time Additional Regulation Mileage Amount ($); for a CP</u> Node. = ∑interval  ( ADD_REG_MIL_VOL * RT_REG_MIL_MCP )

*RT_ASM_REG_CPN

<u>Hourly Real-Time Regulation Reserve Amount ($); for a CP Node.</u> =  ( RT_REG_AMT * -1 ) + ( RT_ADD_REG_MIL_AMT * -1 ) + REG_MIL_UNDP_AMT + ( RT_MIL_TOT_MWP * -1 )

### **D.18.3 Charge Type Calculation for RT_ASM_REG**

*^RT_ASM_REG_HR

<u>Hourly Real-Time Regulation Reserve Amount ($); at a Commercial</u> Pricing Node. Calculation is performed for Commercial Pricing Nodes clearing Regulating Reserve in the Real-Time Energy and Operating Reserve Market. . It also includes the Real-Time Mileage Total MakeWhole Payment, Additional Regulation Mileage payment, and the Undeployed Regulation Mileage Amount. The hourly amount is the product of net cleared megawatts and Real-Time Regulating Reserve Market Clearing Price plus any Real-Time Mileage Total Make-Whole Payment, Additional Regulation Mileage payment, and the Undeployed Regulation Mileage Amount.

= ∑CN  ( RT_ASM_REG_CPN)

*RT_ASM_REG

Daily Real-Time Regulating Reserve Amount ($); the total daily amount due to the Asset Owner that owns the qualified Generation Resources supplying the Regulating Reserve.

= ∑H  ( RT_ASM_REG_HR )

## **D.19 Real Time Spinning Reserve Amount (RT_ASM_SPIN)**

The Real-Time Spinning Reserve Amount represents an AO’s compensation for Spinning Reserve in the Real-Time Energy and Operating Reserve Market, net of Spinning Reserve amounts in the Day-Ahead Energy and Operating Reserve Market.

The Real-Time Spinning Reserve Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Real-Time statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM _._

### **D.19.1 Calculation Inputs for RT_ASM_SPIN**

*DA_SET_SPIN_VOL <u>Hourly Day-Ahead Spinning Reserve Operation Volume (MWh); the</u> amount of Spinning Reserve after product substitution in the Day-Ahead Energy and Operating Reserve Market for a qualified Resource.

**RT_SET_SPIN_MW <u>Real Time Spinning Reserve Operation Volume (MWh); at a Commercial</u> Pricing Node. The amount of Spinning Reserve after product substitution in the Real-Time Energy and Operating Reserve Market.

**RT_SPIN_MCP <u>Real Time Spinning Reserve Market Clearing Price ($/MWh); at a</u> Commercial Pricing Node

### **D.19.2 Intermediate Calculations for RT_ASM_SPIN**

*RT_ASM_SPIN_CPN <u>Hourly Real-Time Spinning Reserve Amount ($); for a CP Node.</u> = ∑interval  ( ( RT_SET_SPIN_MW – DA_SET_SPIN_VOL ) * RT_SPIN_MCP * 1/12 * -1 )

### **D.19.3 Charge Type Calculation for RT_ASM_SPIN**

*^RT_ASM_SPIN_HR <u>Hourly Real-Time Spinning Reserve Amount ($); at a Commercial Pricing</u> Node. Calculation is performed for Commercial Pricing Nodes clearing Spinning Reserve the Real-Time Energy and Operating Reserve Market. The hourly amount is the product of net cleared megawatts and RealTime Spinning Reserve Market Clearing Price.

   - = ∑CN  ( RT_ASM_SPIN_CPN )

- *RT_ASM_SPIN

<u>Real-Time Spinning Reserve Amount ($); the total daily amount due to</u> the AO that owns the qualified Resource or Resources clearing Spinning Reserve.

- = ∑H  ( RT_ASM_SPIN_HR )

## **D.20 Real Time Supplemental Reserve Amount (RT_ASM_SUPP)**

The Real-Time Supplemental Reserve Amount represents an AO’s compensation for clearing Supplemental Reserve in the Real-Time Energy and Operating Reserve Market, net of amounts cleared in the Day-Ahead Energy and Operating Reserve Market.

The Real-Time Supplemental Reserve Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Real-Time statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM _._

### **D.20.1 Calculation Inputs for RT_ASM_SUPP**

*DA_SET_SUPP_VOL <u>Hourly Day-Ahead Supplemental Reserve Operation Volume (MWh); the</u> amount of Supplemental Reserve after product substitution in the DayAhead Energy and Operating Reserve Market by a Supplemental Reserve Qualified Resource.

**RT_SET_SUPP_MW <u>Real Time Supplemental Reserve Operation Volume (MWh); at a</u> Commercial Pricing Node. The amount of Supplemental Reserve after product substitution in the Real-Time Energy and Operating Reserve Market. **RT_SUPP_MCP <u>Real Time Supplemental Reserve Market Clearing Price ($/MWh); at a</u> Commercial Pricing Node.

### **D.20.2 Intermediate Calculations for RT_ASM_SUPP**

*RT_ASM_SUPP_CPN <u>Hourly Real-Time Supplemental Reserve Amount ($); for a CP Node.</u> = ∑interval  ( ( RT_SET_SUPP_MW – DA_SET_SUPP_VOL ) * RT_SUPP_MCP * 1/12 * -1 )

### **D.20.3 Charge Type Calculation for RT_ASM_SUPP**

*^RT_ASM_SUPP_HR

<u>Hourly Real-Time Supplemental Reserve Amount ($); at a Commercial</u> Pricing Node. Calculation is performed for Commercial Pricing Nodes clearing Supplemental Reserve in the Real-Time Energy and Operating Reserve Market. The hourly amount is the product of cleared net Supplemental Reserve megawatts and Real-Time Supplemental Reserve Market Clearing Price.

= ∑CN   ( RT_ASM_SUPP_CPN )

*RT_ASM_SUPP

<u>Real-Time Supplemental Reserve Amount ($); the total daily amount due</u> to the AO that owns the Resource or Resources clearing the Supplemental Reserve.

= ∑H   ( RT_ASM_SUPP_HR )

## **D.21 Regulation Cost Distribution Amount (RT_ASM_REG_DIST)**

The Real-Time Regulation Reserve Cost Distribution Amount represents the allocation by AO Load, excluding Electric Storage Resources,  of the total cost of procurement of Regulating Reserve in the Day-Ahead and Real-Time Energy and Operating Reserve Market, the amount collected from the Undeployed Regulation Mileage Amount, and the amount paid for Mileage Make-Whole Payments. The amount is also offset by credits from the distribution of funds collected from the Real-Time Excessive/Deficient Energy Deployment Charge Amount (RT_ASM_EXE_DFE_DEP) associated with Operating Reserves.

The Real-Time Regulation Reserve Cost Distribution Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market and Reserves Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Real-Time statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM _._

### **D.21.1 Calculation Inputs for RT_ASM_REG_DIST**

*DA_MIL_POT_MWP <u>Day Ahead Mileage Potential Make-Whole Payment ($): please refer to</u> the previously defined calculation definition of this component. *DA_UNUSED_MARGIN <u>Day Ahead Unused Net Positive Margin ($): please refer to the</u> previously defined calculation definition of this component. *RT_MIL_POT_MWP <u>Real-Time Mileage Potential Make-Whole Payment ($): please refer to</u> the previously defined calculation definition of this component. *RT_UNUSED_MARGIN <u>Real-Time Unused Net Positive Margin ($): please refer to the previously</u> defined calculation definition of this component. *RT_BLL_MTR <u>Hourly Asset Withdrawal Volume at an asset CPNode (MWh); this</u> represents the total hourly Load volume at an asset Commercial Pricing Node where the asset is owned by the AO. An asset CPNode is any

||node associated with a GENRES, LOAD, EAR, DRR1 or DRR2 asset<br>entity.|
|---|---|
|*PCT_CPN_IN_ZN|Percent of CPNode in Reserve Zone(Unity); the percent share of the<br>Load at a Commercial Pricing Node applicable to a particular Reserve<br>Zone. The value is displayed as a number and should be divided by 100<br>for calculation purposes.|
|*PRE_888_REG|Regulation Pre-Order 888 Flag(Unity); this flag represents whether a<br>Carved Out Grand Fathered Agreement covers the Regulation Reserve<br>service required. The flag is displayed as an attribute of the GFACO<br>transaction and it has a value of “Y” or “N”. However, for calculation<br>display purposes the value of the flag shall be considered to be one (1)<br>for a value of “Y” and zero (0) for a value of “N”.|
|*RT_GFACOBuyer|Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is<br>the buyer and owns an Asset at the Commercial Pricing Node(MWh);<br>please refer to the previously defined calculation definition of this<br>component.|
|*RT_GFACOSeller|Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is<br>the seller and owns an Asset at the Commercial Pricing Node(MWh);<br>please refer to the previously defined calculation definition of this<br>component.|
|*DA_REG_VOL|Hourly Day-Ahead Cleared Regulation Volume at a Commercial Pricing<br>Node(MWh); please refer to the previously defined calculation definition<br>of this component.|
|*DA_REG_MCP|Hourly Day-Ahead Regulation Market Clearing Price($/MWh); the Day<br>Ahead clearing price at a Commercial Pricing Node in MISO footprint for<br>Regulation Reserve.|
|RT_REG_AMT|Hourly Real-Time Regulation Amount($);  for a CP Node.  Refer to<br>definition in RT_ASM_REG section.|
|*ASM_REG_DIST_EXEMPT|ASM Regulation Exemption Flag;this flag indicates the CPNode is<br>exempt from all ASM regulation charges. This status is entered at the<br>time of registration.|

REG_MIL_UNDP_AMT <u>Hourly Real Time Undeployed Regulation Mileage Charge Uplift Amount</u> ($); please refer to the previously defined calculation definition of this component. *MISO_ASM_REG_DIST_VOL <u>Hourly Regulation Cost Distribution-Liable Energy Withdrawal Volume</u> (MWh); for MISO footprint, excluding Export Schedules. *MISO_RT_ASM_REG_GFA_SELLER_DIST_VOL <u>Hourly Regulation Reserve GFA Distribution Volume (MWh); for MISO footprint.</u> **D.21.2 Intermediate Calculations for RT_ASM_REG_DIST**

RT_ASM_REG_GFA_SELLER_DIST_VOLCN <u>Hourly Regulation Reserve GFA Distribution Volume</u> (MWh); for a CPNode. Hourly ASM Regulation Reserve cost distributionliable GFACO energy withdrawal volume at the Sink CPNode. =   IF ASM_REG_DIST_EXEMPT = ‘N’ THEN {   ∑Transactions   (   RT_GFACOSELLER   *   PRE_888_REG   )   } ELSE 0

*RT_ASM_REG_GFA_SELLER_DIST_VOLAO-ZN <u>Hourly Regulation Reserve GFA Distribution Volume</u> (MWh); for an AO in a Reserve Zone. Hourly ASM Regulation Reserve cost distribution-liable GFACO energy withdrawal volume for an AO in a Reserve Zone. =∑CN   (   RT_ASM_REG_GFA_SELLER_DIST_VOLCN   * PCT_CPN_IN_ZN   ) ASM_REG_DIST_VOLCN <u>Hourly Regulation Reserve Distribution Volume (MWh); for a CPNode.</u> Hourly ASM Regulation Reserve cost distribution-liable energy withdrawal volume at the Sink CPNode minus eligible GFACO buyer withdrawal volume. =   IF ASM_REG_DIST_EXEMPT = ‘N’ THEN [ MAX ( RT_BLL_MTRCN , 0 )  -  { ∑Transactions  ( RT_GFACOBUYER  * PRE_888_REG ) } ] ELSE 0 *ASM_REG_DIST_VOLAO-ZN <u>Hourly Regulation Reserve Distribution Volume (MWh); for an AO in a</u> Reserve Zone. Hourly ASM Regulation Reserve cost distribution-liable non-GFACO energy withdrawal volume for an AO in a Reserve Zone. =∑CN   (   ASM_REG_DIST_VOLCN   *   PCT_CPN_IN_ZN   ) *ASM_REG_GFA_DIST_RATEZN <u>Hourly Regulation Reserve GFA Distribution Rate ($/MWh); for a</u> Reserve Zone. Hourly ASM Regulation Reserve procurement cost

distribution rate in a Reserve Zone for GFACO energy withdrawal volume.

=∑ CN   [  { (  DA_REG_VOLCN * DA_REG_MCPCN *  PCT_CPN_IN_ZN)  + ( RT_REG_AMTCN  *  PCT_CPN_IN_ZN)  - (REG_MIL_UNDP_AMT * PCT_CPN_IN_ZN) + (RT_MIL_TOT_MWP * PCT_CPN_IN_ZN) }  / { (RT_ASM_REG_GFA_SELLER_DIST_VOLCN *  PCT_CPN_IN_ZN )  + (ASM_REG_DIST_VOLCN *   PCT_CPN_IN_ZN ) } ]

*ASM_REG_DIST_RATEZN

- <u>Hourly Regulation Reserve Distribution Rate ($/MWh); for a Reserve</u> Zone. Hourly ASM Regulation Reserve procurement cost distribution rate in a particular Reserve Zone for non-GFACO energy withdrawal volume.

- = ∑CN   [ {   (   DA_REG_VOLCN   *   DA_REG_MCPCN * PCT_CPN_IN_ZN   )   +

(   RT_REG_AMTCN   * PCT_CPN_IN_ZN   )  - (REG_MIL_UNDP_AMT * PCT_CPN_IN_ZN) + (RT_MIL_TOT_MWP * PCT_CPN_IN_ZN) - (RT_ASM_REG_GFA_SELLER_DIST_VOLCN * PCT_CPN_IN_ZN * ASM_REG_GFA_DIST_RATEZN) }  / (ASM_REG_DIST_VOLCN *   PCT_CPN_IN_ZN)]

- *MISO_EDEDC_REG_UPLIFT <u>Hourly Real-Time Excessive/Deficient Energy Deployment Charge Uplift Amount for Regulating Reserves ($); this represents the total funds</u> collected through the part of Regulating Reserves in the RT_ASM_EXE_DFE_DEP Charge Type from all AOs.

   - =   ΣAO ( RT_ASM_EXE_DFE_DEP_REG_HR ) * -1

MISO_EDEDC_UPLIFT_RATE <u>Hourly EDEDC Uplift Rate ($/MWh); for all MISO. This rate is used to</u> allocate credits from the funds collected through the part of Regulating Reserves in RT_ASM_EXE_DFE_DEP Charge Type from all AOs. The funds are distributed pro-rata, based on Market Load Ratio Share, excluding Export Schedules.

- =   MISO_EDEDC_REG_UPLIFT   /   (   MISO_ASM_REG_DIST_VOL +   MISO_RT_ASM_REG_GFA_SELLER_DIST_VOL   )

### **D.21.3 Charge Type Calculation for RT_ASM_REG_DIST**

- *^ RT_ASM_REG_DIST_HRAO <u>Hourly Regulation Reserve Cost Distribution Amount ($); for an AO for all</u> Reserve Zone. The result is rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

   - =   ΣAO-ZN   [   (   ASM_REG_DIST_VOLAO-ZN * ASM_REG_DIST_RATEZN )   +

- (   RT_ASM_REG_GFA_SELLER_DIST_VOLAO-ZN   * ASM_REG_GFA_DIST_RATEZN   )   + (   (   ASM_REG_DIST_VOLAO-ZN    + RT_ASM_REG_GFA_SELLER_DIST_VOLAO-ZN   )   * MISO_EDEDC_UPLIFT_RATE   )   ]

* RT_ASM_REG_DIST <u>Daily Regulation Reserve Cost Distribution Amount ($); for an AO. This</u> is the AO’s daily total share of the cost of the Regulation Operating Reserve in MISO. = ΣH (   RT_ASM_REG_DIST_HR   )

## **D.22 Spinning Reserve Cost Distribution Amount (RT_ASM_SPIN_DIST)**

The Real-Time Spinning Reserve Cost Distribution Amount represents the allocation by AO Load, excluding Electric Storage Resources,  of the total cost of procurement of Spinning Reserve in the Day-Ahead and Real-Time Energy and Operating Reserve Market.

The Real-Time Spinning Reserve Cost Distribution Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Real-Time statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM _._

### **D.22.1 Calculation Inputs for RT_ASM_SPIN_DIST**

*RT_BLL_MTR <u>Hourly Asset Withdrawal Volume at an asset CPNode (MWh); this</u> represents the total hourly load volume at an asset Commercial Pricing Node where the asset is owned by the AO. An asset CPNode is any node associated with a GENRES, LOAD, EAR, DRR1 or DRR2 asset entity.

*PCT_CPN_IN_ZN <u>Percent of CPNode in Reserve Zone (Unity); the percent share of the</u> Load at a Commercial Pricing Node applicable to a particular Reserve Zone. The value is displayed as a number and should be divided by 100 for calculation purposes.

*PRE_888_SPIN

<u>Spinning Pre-Order 888 Flag (Unity); this flag represents whether a</u> Carved Out Grandfathered Agreement covers the Spinning Reserve service required. The flag is displayed as an attribute of the GFACO transaction and it has a value of “Y” or “N”. However, for calculation display purposes the value of the flag shall be considered to be one (1) for a value of “Y” and zero (0) for a value of “N”.

*RT_GFACOBuyer <u>Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is the buyer and owns an Asset at the Commercial Pricing Node (MWh);</u> please refer to the previously defined calculation definition of this component. *RT_GFACOSeller <u>Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is the seller and owns an Asset at the Commercial Pricing Node (MWh);</u> please refer to the previously defined calculation definition of this component. *RT_PHYSBuyer <u>Hourly Real-Time PBT Volume where the AO is the Buyer (MWh); a</u> Buyer is defined as an AO that receives energy from MISO, at a MISO defined interface Commercial Pricing, for export out of MISO. * RT_PHYS_TYPE <u>Real-Time Physical Schedule Type (value); the type code on a Real-</u> Time Physical Schedule. *DA_SET_SPIN_VOL <u>Hourly Day-Ahead Spinning Reserve Dispatch Volume (MWh); the</u> amount of Spinning Reserve after product substitution in the Day-Ahead Energy and Operating Reserve Market for a qualified Resource. *DA_SPIN_MCP <u>Hourly Day-Ahead Spinning Market Clearing Price ($/MWh); the Day</u> Ahead clearing price at a Commercial Pricing Node in MISO footprint for Spinning Reserve. *RT_ASM_SPIN_CPN <u>Hourly Real-Time Spinning Reserve Amount ($); for a CP Node.  Refer</u> to definition in RT_ASM_SPIN section. *ASM_SPIN_DIST_EXEMPT <u>ASM Spinning Exemption Flag; this flag indicates the CPNode is exempt</u> from all ASM spinning reserve charges. This status is entered at the time of registration.

### **D.22.2 Intermediate Calculations for RT_ASM_SPIN_DIST**

RT_ASM_SPIN_GFA_SELLER_DIST_VOLCN <u>Hourly Spinning Reserve GFA Distribution Volume (MWh); for a CPNode. Hourly ASM Spinning Reserve cost distribution-</u> liable GFACO energy withdrawal volume at the Sink CPNode. =   IF ASM_SPIN_DIST_EXEMPT = ‘N’ THEN {   ∑Transactions   (   RT_GFACOSELLER   *   PRE_888_SPIN   )   } ELSE 0

*RT_ASM_SPIN_GFA_SELLER_DIST_VOLAO-ZN <u>Hourly Spinning Reserve GFA Distribution Volume (MWh); for an AO in a Reserve Zone. Hourly ASM Spinning</u> Reserve cost distribution-liable GFACO energy withdrawal volume for an AO in a Reserve Zone. =∑CN   (   RT_ASM_SPIN_GFA_SELLER_DIST_VOLCN   * PCT_CPN_IN_ZN   ) ASM_SPIN_DIST_VOLCN <u>Hourly Spinning Reserve Distribution Volume (MWh); for a CPNode.</u> Hourly ASM Spinning Reserve cost distribution-liable energy withdrawal volume at the Sink CPNode which includes Export Schedules, except those from EAR Export Schedules and CTS transactions, and excludes eligible GFACO buyer withdrawal volume. =   IF ASM_SPIN_DIST_EXEMPT = ‘N’ THEN [ MAX ( RT_BLL_MTRCN , 0 )  -  { ∑Transactions  ( RT_GFACOBUYER  * PRE_888_SPIN ) } + {   ∑Transactions   (IF RT_PHYS_TYPE = ‘CTS’ THEN 0 ELSE RT_PHYSBUYER)   }   ] ELSE 0 *ASM_SPIN_DIST_VOLAO-ZN <u>Hourly Spinning Reserve Distribution Volume (MWh); for an AO in a</u> Reserve Zone. Hourly ASM Spinning Reserve cost distribution-liable non-GFACO energy withdrawal volume for an AO in a Reserve Zone. =∑CN   (   ASM_SPIN_DIST_VOLCN   *   PCT_CPN_IN_ZN   )

*ASM_SPIN_GFA_DIST_RATEZN <u>Hourly Spinning Reserve GFA Distribution Rate ($/MWh); for a</u> Reserve Zone. Hourly ASM Spinning Reserve procurement cost distribution rate in a Reserve Zone for GFACO energy withdrawal volume. =∑ CN  [ { ( DA_SET_SPIN_VOLCN * DA_SPIN_MCPCN * PCT_CPN_IN_ZN) + ( RT_ASM_SPIN_CPN * -1  *  PCT_CPN_IN_ZN)  }  / { (RT_ASM_SPIN_GFA_SELLER_DIST_VOLCN *  PCT_CPN_IN_ZN )  + (ASM_SPIN_DIST_VOLCN *   PCT_CPN_IN_ZN ) } ] *ASM_SPIN_DIST_RATEZN <u>Hourly Spinning Reserve Distribution Rate ($/MWh); for a Reserve Zone.</u> Hourly ASM Spinning Reserve procurement cost distribution rate in a particular Reserve Zone for non-GFACO energy withdrawal volume. = ∑CN  [ {   (   DA_SET_SPIN_VOLCN   *   DA_SPIN_MCPCN * PCT_CPN_IN_ZN   )   + (   RT_ASM_SPIN_CPN * -1 *   PCT_CPN_IN_ZN   )  -

(RT_ASM_SPIN_GFA_SELLER_DIST_VOLCN * PCT_CPN_IN_ZN * ASM_SPIN_GFA_DIST_RATEZN) }  /

(ASM_SPIN_DIST_VOLCN *   PCT_CPN_IN_ZN)]

### **D.22.3 Charge Type Calculation for RT_ASM_SPIN_DIST**

- *^RT_ASM_SPIN_DIST_HRAO <u>Hourly Spinning Reserve Cost Distribution Amount ($); for an AO for all</u> Reserve Zone. The result is rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

   - =   ΣAO-ZN   [   (   ASM_SPIN_DIST_VOLAO-ZN   * ASM_SPIN_DIST_RATEZN   )   +

   - (   RT_ASM_SPIN_GFA_SELLER_DIST_VOLAO-ZN   * ASM_SPIN_GFA_DIST_RATEZN   )   ]

- *RT_ASM_SPIN_DIST

<u>Daily Spinning Reserve Cost Distribution Amount ($); for an AO. This is</u> the AO’s daily total share of the cost of the Spinning Operating Reserve in MISO.

- = ΣH (   RT_ASM_SPIN_DIST_HR   )

## **D.23 Supplemental Reserve Cost Distribution Amount (RT_ASM_SUPP_DIST)**

The Real-Time Supplemental Reserve Cost Distribution Amount represents the allocation by AO Load, excluding Electric Storage Resources,  of the total cost of procurement of Supplemental Reserve in the Day-Ahead and Real-Time Energy and Operating Reserve Market.

The Real-Time Supplemental Reserve Cost Distribution Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market and Reserves Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Real-Time statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM _._

### **D.23.1 Calculation Inputs for RT_ASM_SUPP_DIST**

*RT_BLL_MTR <u>Hourly Asset Withdrawal Volume at an asset CPNode (MWh); this</u> represents the total hourly load volume at an asset Commercial Pricing Node where the asset is owned by the AO. An asset CPNode is any node associated with a GENRES, LOAD, EAR, DRR1 or DRR2 asset entity.

*PCT_CPN_IN_ZN <u>Percent of CPNode in Reserve Zone (Unity); the percent share of the</u> Load at a Commercial Pricing Node applicable to a particular Reserve Zone. The value is displayed as a number and should be divided by 100 for calculation purposes.

*PRE_888_SUPP <u>Supplemental Pre-Order 888 Flag (Unity); this flag represents whether a</u> Carved Out Grandfathered Agreement covers the Supplemental Reserve service required. The flag is displayed as an attribute of the GFACO transaction and it has a value of “Y” or “N”. However, for calculation display purposes the value of the flag shall be considered to be one (1) for a value of “Y” and zero (0) for a value of “N”.

- *RT_GFACOBuyer <u>Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is the buyer and owns an Asset at the Commercial Pricing Node (MWh);</u> please refer to the previously defined calculation definition of this component.

- *RT_GFACOSeller <u>Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is the seller and owns an Asset at the Commercial Pricing Node (MWh);</u> please refer to the previously defined calculation definition of this component.

- *RT_PHYSBuyer <u>Hourly Real-Time PBT Volume where the AO is the Buyer (MWh); a</u> Buyer is defined as an AO that receives energy from MISO, at a MISO defined interface Commercial Pricing, for export out of MISO.

- * RT_PHYS_TYPE <u>Real-Time Physical Schedule Type (value); the type code on a Real-</u> Time Physical Schedule.

- *DA_SET_SUPP_VOL <u>Hourly Day-Ahead Supplemental Reserve Dispatch Volume (MWh); at a</u> Commercial Pricing Node. The amount of Supplemental Reserve after product substitution in the Day-Ahead Energy and Operating Reserve Market by a Supplemental Reserve Qualified Resource.

- *DA_SUPP_MCP <u>Hourly Day-Ahead Supplemental Market Clearing Price ($/MWh); the</u> Day Ahead clearing price at a Commercial Pricing Node in MISO footprint for Supplemental Reserve.

- *RT_ASM_SUPP_CPN <u>Hourly Real-Time Supplemental Reserve Amount ($); for a CP Node.</u> Refer to definition in RT_ASM_SUPP section.

- *ASM_SUPP_DIST_EXEMPT <u>ASM Supplemental Exemption Flag; this flag indicates the CPNode is</u> exempt from all ASM supplemental reserve charges. This status is entered at the time of registration.

### **D.23.2 Intermediate Calculations for RT_ASM_SUPP_DIST**

- RT_ASM_SUPP_GFA_SELLER_DIST_VOLCN <u>Hourly Supplemental Reserve GFA Distribution Volume</u> (MWh); for a CPNode. Hourly ASM Supplemental Reserve cost distribution-liable GFACO energy withdrawal volume at the Sink CPNode.

   - =   IF ASM_SUPP_DIST_EXEMPT = ‘N’

   - THEN {   ∑Transactions   (   RT_GFACOSELLER   *   PRE_888_SUPP   )   }

##### ELSE 0

*RT_ASM_SUPP_GFA_SELLER_DIST_VOLAO-ZN <u>Hourly Supplemental Reserve GFA Distribution Volume (MWh); for an AO in a Reserve Zone. Hourly ASM Supplemental</u> Reserve cost distribution-liable GFACO energy withdrawal volume for an AO in a Reserve Zone. =∑CN   (   RT_ASM_SUPP_GFA_SELLER_DIST_VOLCN   * PCT_CPN_IN_ZN   ) ASM_SUPP_DIST_VOLCN <u>Hourly Supplemental Reserve Distribution Volume (MWh); for a</u> CPNode. Hourly ASM Supplemental Reserve cost distribution-liable energy withdrawal volume at the Sink CPNode which includes Export Schedules, except those from EAR Export Schedules and CTS transactions, and excludes eligible GFACO buyer withdrawal volume. =   IF ASM_SUPP_DIST_EXEMPT = ‘N’ THEN [ MAX ( RT_BLL_MTRCN , 0 )  -   { ∑Transactions  ( RT_GFACOBUYER *  PRE_888_SUPP ) } + {   ∑Transactions   (IF RT_PHYS_TYPE = ‘CTS’ THEN 0 ELSE RT_PHYSBUYER)   }   ] ELSE 0 *ASM_SUPP_DIST_VOLAO-ZN <u>Hourly Supplemental Reserve Distribution Volume (MWh); for an AO in a</u> Reserve Zone. Hourly ASM Supplemental Reserve cost distributionliable non-GFACO energy withdrawal volume for an AO in a Reserve Zone. =∑CN   (   ASM_SUPP_DIST_VOLCN   *   PCT_CPN_IN_ZN   ) *ASM_SUPP_GFA_DIST_RATE <u>Hourly Supplemental Reserve GFA Distribution Rate ($/MWh);</u> for a Reserve Zone. Hourly ASM Supplemental Reserve procurement cost distribution rate in a Reserve Zone for GFACO energy withdrawal volume. =∑CN ( ( ( DA_SET_SUPP_VOL * DA_SUPP_MCP * PCT_CPN_IN_ZN ) + ( RT_ASM_SUPP_CPN * -1 * PCT_CPN_IN_ZN ) ) / ( ( RT_ASM_SUPP_GFA_SELLER_DIST_VOL * PCT_CPN_IN_ZN ) + ( ASM_SUPP_DIST_VOL * PCT_CPN_IN_ZN ) ) ) *ASM_SUPP_DIST_RATEZN <u>Hourly Supplemental Reserve Distribution Rate ($/MWh); for a Reserve</u> Zone. Hourly ASM Supplemental Reserve procurement cost distribution rate in a particular Reserve Zone for non-GFACO energy withdrawal volume.

= ∑CN ( ( ( DA_SET_SUPP_VOL * DA_SUPP_MCP * PCT_CPN_IN_ZN )

+ ( RT_ASM_SUPP_CPN * -1 * PCT_CPN_IN_ZN ) -

( RT_ASM_SUPP_GFA_SELLER_DIST_VOL * PCT_CPN_IN_ZN * ASM_SUPP_GFA_DIST_RATEZN ) )  /

( ASM_SUPP_DIST_VOL * PCT_CPN_IN_ZN ) ) )

### **D.23.3 Charge Type Calculation for RT_ASM_SUPP_DIST**

*^RT_ASM_SUPP_DIST_HR <u>Hourly Supplemental Reserve Cost Distribution Amount ($); for an AO in</u>

all Reserve Zone. The result is rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

=   ΣAO-ZN   [   (   ASM_SUPP_DIST_VOLAO-ZN   * ASM_SUPP_DIST_RATEZN   )   +

(   RT_ASM_SUPP_GFA_SELLER_DIST_VOLAO-ZN   * ASM_SUPP_GFA_DIST_RATEZN   )   ]

*RT_ASM_SUPP_DIST

<u>Daily Supplemental Reserve Cost Distribution Amount ($); for an AO.</u> This is the AO’s daily total share of the cost of the Supplemental Operating Reserve in MISO.

= ΣH (   RT_ASM_SUPP_DIST_HR   )

## **D.24 Real Time Excessive Deficient Energy Deployment Charge Amount (RT_ASM_EXE_DFE_DEP)**

The Real-Time Excessive/Deficient Energy Deployment Charge Amount represents the charge to an AO owning Generation where the AO’s unit fails to follow Setpoint instructions or fails Regulation Mileage Performance Test for 4 consecutive intervals within 1 hour without an Exemption. This charge consists of taking back any cleared Day Ahead Regulation Operating Reserve payment, any cleared Net Real Time Regulation payment, any cleared Day Ahead Short-Term Reserve payment, any cleared net Real-Time Short-Term Reserve payment and also assesses a prorated share of the Day Ahead and Real Time Regulation Market cost. This charge also assesses the Locational Marginal Congestion Component to Excessive Energy, Deficient Energy, Excessive Withdrawal and Deficient Withdrawal. The Regulation Cost Distribution Amount is also assessed under these conditions.

The Real-Time Excessive/Deficient Energy Deployment Charge Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Real-Time statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM _._

### **D.24.1 Calculation Inputs for RT_ASM_EXE_DFE_DEP**

MIL_CHARGE_AMT Failure Mileage Performance Test Charge ($); at a Regulating Resource CPNode. This represents the charge amount for a Resource that failed the Regulation Mileage Performance Test in any Dispatch Interval in an hour. *RT_BLL_MTRCN-injection <u>Hourly Asset Injection Volume (MWh); at a resource CPNode. This</u> represents the total hourly injection volume at a Resource Commercial Pricing Node where the asset is owned by the AO. A Resource CPNode is any node associated with a GENRES, DRR I or DRR II asset entity. = MIN   (   RT_BLL_MTRGEN, +  RT_DRRII_INJ_VOL,  0   )

*DA_SET_REG_VOL <u>Hourly Day-Ahead Regulation Operation Volume (MWh); the amount of</u> Regulating Reserve in the Day-Ahead Energy and Operating Reserve Market for a qualified Resource. *DA_REG_MCP <u>Hourly Day-Ahead Regulation Market Clearing Price ($/MWh); the Day-</u> Ahead Market Clearing Price for Regulating Reserve at a Resource Commercial Pricing Node. RT_REG_AMT <u>Hourly Real-Time Regulation Amount ($);  for a CP Node.  (as defined in</u> RT_ASM_REG) = ∑interval  ( ( ( RT_SET_REG_MW – DA_SET_REG_VOL ) * RT_REG_MCP ) / 12 ) RT_ADD_REG_MIL_AMT <u>Hourly Real-Time Additional Regulation Mileage Amount ($); for a CP</u> Node. (as defined in RT_ASM_REG) = ∑interval  ( ADD_REG_MIL_VOL * RT_REG_MIL_MCP ) *DA_STR_VOL <u>Hourly Day-Ahead Short-Term Reserve Volume (MWh); the amount of</u> Short-Term Reserve in the Day-Ahead Energy and Operating Reserve Market for a qualified Resource. *DA_STR_MCP <u>Hourly Day-Ahead Short-Term Reserve Market Clearing Price ($/MWh);</u> the Day-Ahead Market Clearing Price for Short-Term Reserve at a Resource Commercial Pricing Node. *RT_ASM_STR_CPN <u>Hourly Real-Time Short-Term Reserve Amount ($); for a CP Node (as</u> defined in RT_ASM_STR). = ∑interval  ( ( ( RT_STR_MW – DA_STR_VOL ) * RT_STR_MCP ) * 1/12 ) *RT_BLL_MTRGEN <u>Hourly Real-Time Metered Billable Volume for Generation (MWh);</u> billable asset volume for Generation Resources, excluding DRR II Resources. Please refer to the previously defined calculation definition of this component. RT_DRRII_INJ_VOL <u>Hourly Real-Time DRR II Injection Volume (MWh); Energy injection</u> volume for a DRR II, calculated as minus one times the difference between the dispatch maximum and the billable meter load at the DRR II bus. Please refer to the previously defined calculation definition of this component.

*EEEF_HRLY <u>Hourly Excessive Energy Exemption Flag; at a Commercial Pricing Node</u> (unity); at a Commercial Pricing Node. This binary nature (value of “Y” or “N”) data point would cause the Excessive Energy Volume to be added to the Non-Excessive Energy Volume to be settled at LMP rather than the Excessive Energy Price when the exemption is issued (EEEF=”1”). In hours where EEEF=”Y”, the mathematical value of EEEF is 1 (for numerical calculation purposes). *FFDF_HRLY <u>Hourly Failure to Follow Dispatch Flag (unity); at a Commercial Pricing</u> Node. A Resource would be issued this flag when deemed not to abide by Setpoint Instructions as measured by SCADA data or, in case SCADA values are suspect, State Estimator values. In hours where FFDF=”Y”, the mathematical value of FFDF is 1 (for numerical calculation purposes) *FMPTF_HRLY <u>Hourly Failure Mileage Performance Test Flag (unity); at a Commercial</u> Pricing Node. This binary nature (value of “Y” or “N”) data point would cause the AO owning the Resource to be charged back the Additional Regulating Mileage Payment from Charge Type of RT_ASM_REG if the flag value is set to “Y”. *MISO_ASM_REG_DIST_VOL <u>Hourly Regulation Cost Distribution-Liable Energy Withdrawal Volume</u> (MWh); for MISO footprint, excluding Export Schedules. *MISO_RT_ASM_REG_GFA_SELLER_DIST_VOL <u>Hourly Regulation Reserve GFA Distribution Volume (MWh); for MISO footprint.</u> FFDF_CHi <u>Dispatch Interval Failure to Follow Dispatch Charge ($); at a Commercial</u> Pricing Node. This calculation is performed at Commercial Pricing Nodes where the AO owns the Resource which incurred the Hourly Failure to Follow Dispatch Flag. Calculation details are in the Post Operating Processor 5 Minute Calculation Guide.

### **D.24.2 Intermediate Calculations for RT_ASM_EXE_DFE_DEP**

*MISO_ASM_EXE_DFE_DEP_RT <u>Real Time Excessive/Deficient Charge Rate ($/MWh); for MISO</u> footprint. =  ΣCN ( ( ( DA_SET_REG_VOL * DA_REG_MCP ) + RT_REG_AMT + ( DA_STR_VOL * DA_STR_MCP ) + (RT_ASM_STR_CPN * -1) ) / ( MISO_ASM_REG_DIST_VOL + MISO_RT_ASM_REG_GFA_SELLER_DIST_VOL ) )

*RT_ASM_EXE_DFE_DEP_REG_HR <u>Hourly Excessive/Deficient Energy Deployment Charge for Regulating Reserve Capacity ($); for all Commercial Pricing Nodes for</u> an AO. This calculation is performed at Commercial Pricing Nodes where the AO owns the Resource which failed to follow Setpoint or failed to provide Regulating Mileage. = ΣCN  ( ( MAX( ( DA_SET_REG_VOL * DA_REG_MCP ) + RT_REG_AMT + ( DA_STR_VOL * DA_STR_MCP ) + (RT_STR_AMT_CPN * -1) , 0 ) + ( ( RT_BLL_MTRCN-injection * MAX ( MISO_ASM_EXE_DFE_DEP_RT, 0 ) ) * -1 ) ) * ( IF FMPTF_HRLY = 1, THEN 1, ELSEIF EEEF_HRLY = ”Y”, THEN 0, ELSE FFDF_HRLY ) )

*RT_ASM_EXE_DFE_DEP_MIL_HR <u>Hourly Excessive/Deficient Energy Deployment Charge for Regulating Mileage ($); for all Commercial Pricing Nodes for an AO. This</u> calculation is performed at Commercial Pricing Nodes where the AO owns the Resource which incurred either the Hourly or Dispatch Interval Failure Mileage Performance Test. = ( ΣCN  ( RT_ADD_REG_MIL_AMT * FMPTF_HRLY ) ) + ( ΣCN  ( MIL_CHARGE_AMT * ( IF FMPTF_HRLY 1, THEN 0, ELSE 1 ) )

*RT_FFDF_CHG_HR

<u>Hourly Failure to Follow Dispatch Charge ($); for all Commercial Pricing</u> Nodes for an AO. This calculation is performed at Commercial Pricing Nodes where the AO owns the Resource which incurred the Hourly Failure to Follow Dispatch Flag. = ( ΣCN FFDF_CHi)

### **D.24.3 Charge Type Calculation for RT_ASM_EXE_DFE_DEP**

*^RT_ASM_EXE_DFE_DEP_HR <u>Hourly Excessive/Deficient Energy Deployment Charge ($); for</u> all Commercial Pricing Nodes for an AO. This calculation is performed at Commercial Pricing Nodes where the AO owns the Resource which incurred the Setpoint following failure.

= RT_ASM_EXE_DFE_DEP_REG_HR + RT_ASM_EXE_DFE_DEP_MIL_HR+ RT_FFDF_CHG_HR

*RT_ASM_EXE_DFE_DEP

<u>Daily Real Time Excessive Deficient Energy Deployment Charge Amount</u> ($); for an AO. = ΣH   (   RT_ASM_EXE_DFE_DEP   )

## **D.25 Non-Excessive Energy Amount (RT_ASM_NXE)**

The Real-Time Non-Excessive Energy Amount represents an AO’s credit or charge for net energy injections at Resources owned by the AO. The Charge Type applies only to the volume that is less than or equal to the Resource’s Excessive Energy Threshold. Those injections are paid at the prevailing LMP for the Commercial Pricing Node associated with the Asset. SATOA resources are not included in this charge type.  They are settled using charge type RT_SATOA. Resources with a Day-Ahead Schedule and 6 or more Dispatch Intervals in an hour with no Actual Energy Injection that are identified as a Forced-Off Asset will be eligible for a settlement adjustment.  The adjustment is the product of the volume of the real-time deviation attributed to the FOA Event multiplied by the difference between the Real-Time Ex-Post LMP and Day-Ahead Ex-Post LMP, excluding ESRs that pay a retail rate. This adjustment will be added to the Real Time Non-Excessive Energy Amount. Demand Response Resources are not paid for net energy injections when the prevailing LMP is less than the NBPT and are charged for injections less than or equal to the Resource’s Day-Ahead Schedule.

The Real-Time Non-Excessive Energy Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

### **D.25.1 Calculation Inputs for RT_ASM_NXE**

**NXE

<u>Non-Excessive Resource Energy Volume (MWh); at a Commercial</u> Pricing Node. This value represents the energy output of a Resource circumscribed to its Excessive Energy Threshold.

*DA_LMP_EN

<u>Hourly Day-Ahead LMP ($/MWh); at a Commercial Pricing Node. The</u> Day-Ahead Energy and Operating Reserve Market clearing price for Energy at a given Commercial Pricing Node in the Transmission Provider Region, which is equivalent to the marginal cost of serving demand at the Commercial Pricing Node. The Day-Ahead LMP includes the Marginal Congestion Component (MCC) and the Marginal Losses Component (MLC).

|*DA_SCHDGEN|Hourly Day-Ahead Asset Schedule Volume for a Resource asset(MWh);<br>the Day-Ahead Asset Schedule Volume is the market cleared Resource<br>Offer Day-Ahead Asset schedule by asset for generation resources,<br>excluding DRR II Resources.|
|---|---|
|DA_DRRII_SCHD_VOL|Hourly Day-Ahead DRR II Schedule Volume (MWh); the calculated<br>volume representing injection for a DRR II in the Day-Ahead Market. This<br>injection volume for the DRR II is calculated as minus one times the<br>difference between the Day-Ahead dispatch maximum and the Day-<br>Ahead Schedule withdrawal bid volume for the DRR II. Please refer to<br>the previously defined calculation definition of this component.|
|ESR_RETAIL_FL|ESR Retail Flag(flag); for a ESR Commercial Pricing Node. The flag is<br>set to 1 when the ESR is subject to retail rates per Attachment HHH of<br>the MISO Tariff.|
|*FOA_FL|HourlyForced-Off Asset Flag(flag); for a Commercial Pricing Node.  The<br>flag is set to ‘Y’ when an FOA Event is declared and the resource is<br>located in the FOA Event area and is eligible per Schedule 54.|
|*FOA_NXE_FL|Hourly Forced-Off Asset Non-Excessive Energy Eligibility Flag(flag); for<br>a Commercial Pricing Node.  The hourly flag is set to ‘Y’ when the<br>Forced-Off Asset Flag is set to ‘Y’ and the resource has at least 6<br>Dispatch Intervals in an hour where NXEi = 0.|
|NBPT|Hourly Modeled Net Benefit Price Threshold ($); a market wide price<br>threshold modeled to represent the Hourly LMP price in which Demand<br>Response Resources become beneficial to the Market.|
|**RES_LP_VOLi|Resource Load Profiled Volume(MWh); at a Commercial Pricing Node.<br>This value represents the Resource Dispatch Interval Telemetry Volume<br>adjusted by the RT_ACT_MTR. If dispatch interval RT_ACT_MTR data<br>is provided for the Commercial Pricing Node, that value will be used.|
|*DRR_RT_NBPT_EXEMPT|_FL Hourly Real Time Demand Response Resource NBPT Exemption Flag<br>(flag); for a Demand Response Resource Commercial Pricing Node. A<br>“Y” value indicates the Demand Response Resource is exempt from<br>NBPT check for RT_LMP_EN_INT.|
|RT_FIN_NET|Hourly Real-Time Net FBT Load Obligation(MWh); for an AO at a|
||Generation Commercial Pricing Node; This volume represents any|

excess of FBT energy sold (and sourcing) less energy purchased (and sinking) at a Generation Asset, Please refer to the previously defined calculation definition of this component.

RT_GFACO_NET

<u>Hourly Real-Time Net Carved-Out Grandfathered Transactions (MWh);</u> for an AO at a Generation Commercial Pricing Node. Please refer to the previously defined calculation definition of this component.

**RT_LMP_EN_INT

<u>Five Minute Real-Time LMP ($/MWh); at a Commercial Pricing Node.</u> The Real-Time Energy and Operating Reserve Market clearing price for Energy at a given Commercial Pricing Node.

### **D.25.2 Intermediate Calculations for RT_ASM_NXE**

FOA_NXE_VOL

<u>Real-Time Non-Excessive Energy Volume for FOA Event (MWh); for an</u> eligible Commercial Pricing Node. A Commercial Pricing Node is eligible when the resource has 6 or more intervals of no Actual Energy Injection. This value represents injection below a resource’s Day Ahead Schedule as a result of an FOA Event. Electric Storage Resource (ESR) with a Day Ahead Schedule to charge that is not subject to retail rates, this value represents discharge above the resource’s Day Ahead Schedule. = IF FOA_NXE_FL = ‘Y’ THEN

IF NXEi  <> 0 THEN 0 ELSE IF Commercial Pricing Node Type = ESR THEN IF ESR RETAIL_FL = ‘Y’ THEN 0 ELSE If DA_SCHD > 0 THEN MIN (( NXEi + SCHD_OFFSET_VOL) *-1,0) ELSE MAX ( ( NXEi + SCHD_OFFSET_VOL ) * -1 , 0 ) ELSE MAX ( ( NXEi + SCHD_OFFSET_VOL ) * -1 , 0 ) ELSE 0

*FOA_NXE_ADJ <u>Hourly Real-Time Non-Excessive Energy Adjusted Amount for FOA Event ($); for an eligible Commercial Pricing Node.</u> = ∑interval  ( ( FOA_ NXE_VOLi * ( RT_LMP_INT – DA_LMP ) ) / 12 ) * (-1)

SCHD_OFFSET_VOL <u>Hourly Schedule Volume (MWh); for a CP Node.</u> = ( DA_SCHDGEN + DA_DRRII_SCHD_VOL - RT_FIN_NET - RT_GFACO_NET )

RT_ESR_REBATEi Real-Time Dispatch Interval ESR Rebate ($); for a CP Node. This value represents the amount ot be refunded to an ESR due to the resource paying retail rates. = IF ESR_RETAIL_FL = Y THEN IF DA_SCHD > 0 THEN [ MIN ( (RES_LP_VOLi – DA_SCHD) * -1, DA_SCHD) * RT_LMP_INT ] / 12 ELSE IF RES_LP_VOLi > 0  THEN ((RES_LP_VOLi *-1) * RT_LMP_INT) / 12 ELSE 0 *RT_ESR_REBATE Hourly Real-Time ESR Rebate ($); for a CP Node. = ∑interval RT_ESR_REBATEi *RT_LMP_EN_INT_DRR <u>Demand Response Resource Five Minute Real-Time LMP ($/MWh); at a</u> Demand Response Commercial Pricing Node. Demand Response Resources price when Real Time LMP is equal to or greater than the Net Benefits Price Threshold, unless exempt due to a CRD deployment or testing. = IF DRR_RT_NBPT_EXEMPT_FL = ‘Y’ THEN RT_LMP_EN_INT_DRR ELSE IF RT_LMP_EN_INT_DRR < NBPT THEN 0 ELSE RT_LMP_EN_INT_DRR *RT_ASM_NXE_CPN_DRR <u>Hourly Real-Time DRR Non-Excessive Energy Amount ($); for a Demand</u> Response Resource CP Node.

= ∑interval  [ IF  ( NXEi + SCHD_OFFSET_VOL ) < 0 THEN ( ( NXEi + SCHD_OFFSET_VOL ) * RT_LMP_EN_INT ) / 12 * (-1) ELSE ( ( NXEi + SCHD_OFFSET_VOL ) * RT_LMP_EN_INT_DRR ) / 12 * (-1) ]  + FOA_NXE_ADJ

*RT_ASM_NXE_CPN <u>Hourly Real-Time Non-Excessive Energy Amount ($); for a CP Node</u> = ∑interval  [ ( ( NXEi + SCHD_OFFSET_VOL ) * RT_LMP_EN_INT ) / 12 ) * (-1) ] + RT_ESR_REBATE + FOA_NXE_ADJ

### **D.25.3 Charge Type Calculation for RT_ASM_NXE**

*^RT_ASM_NXE_HR

<u>Hourly Real-Time Non-Excessive Energy Amount ($); for an AO. This</u> calculation is performed at Commercial Pricing Nodes where the AO owns the Resource to which the energy output corresponds.

= ΣCN   ( RT_ASM_NXE_CPN + RT_ASM_NXE_CPN_DRR )

*RT_ASM_NXE <u>Daily Real-Time Non-Excessive Energy Amount ($); for an AO.</u> = ΣH   (   RT_ASM_NXE_HR   )

## **D.26 Excessive Energy Amount (RT_ASM_EXE)**

The Real-Time Excessive Energy Amount represents an AO’s credit or charge for net energy injections of a Resource owned by the AO that are above the Resource’s Excessive Energy Threshold. The injections are paid the lesser of the prevailing LMP or Excessive Energy Price for the Commercial Pricing Node associated with the Asset. Additionally, an Energy Storage Resource is charged for Excessive Energy Withdrawal based on the Excessive Withdrawal Price. Demand Response Resources are not paid for Excessive Energy when the Excessive Energy Price is less than the NBPT.

The Real-Time Excessive Energy Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

### **D.26.1 Calculation Inputs for RT_ASM_EXE**

**EXE Dispatch Interval Excessive Resource Energy Volume (MWh); for an AO at a Commercial Pricing Node. This value represents the energy output of a Resource beyond the Excessive Energy Threshold of the Resource as calculated by MISO.

**EXP Dispatch Interval Excessive Energy Price ($/MWh); at a Commercial Pricing Node. The EXP is equal to the lesser of the ex-post LMP and the energy offer price at the targeted energy base point.

**EEW Dispatch Interval Excessive Resource Energy Withdrawal Volume (MWh); for an AO at a Commercial Pricing Node. This value represents the energy withdrawal of a Resource beyond the Deficient Energy Threshold of the Resource as calculated by MISO.

**EWP Dispatch Interval Excessive Energy Withdrawal Price ($/MWh); at a Commercial Pricing Node. The EWP is equal to the greater of the expost LMP and the energy offer price at the targeted energy base point.

### **D.26.2 Intermediate Calculations for RT_ASM_EXE**

*RT_ASM_EXE_CPN

<u>Hourly Real-Time Excessive Energy Amount ($); for a CP Node.</u> = ΣInterval ( ( EXEi * EXPi * -1 ) + ( EEWi * EWPi )   / 12 )

### **D.26.3 Charge Type Calculation for RT_ASM_EXE**

*^ RT_ASM_EXE_HR <u>Hourly Real-Time Excessive Energy Amount ($); for an AO. This</u> calculation is performed at Commercial Pricing Nodes where the AO owns the Resource to which the excessive energy output corresponds.

= ΣCN  ( RT_EXE_CPN )

- *RT_ASM_EXE

<u>Daily Real-Time Excessive Energy Amount ($); for an AO.</u>

**=** ΣH  (  RT_ASM_EXE_HR  )

## **D.27 Net Regulation Adjustment Amount (RT_ASM_NRGA)**

The Real-Time Net Regulation Adjustment Amount represents charges or credits to a Resource providing deployed Regulation Service such that the Resource is indifferent to deploying Energy above or below is Dispatch Target for Energy to provide the Regulation Service. Both regulation-up and regulation-down deployments are considered under this Charge Type. This Charge type is calculated on an interval basis as described in the Post Operating Processor Calculation Guide _._

The Real-Time Net Regulation Adjustment Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Real-Time statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM _._

### **D.27.1 Calculation Inputs for RT_ASM_NRGA**

* NRGA <u>Hourly Net Regulation Generation Adjustment ($); at a Commercial</u> Pricing Node. This amount accounts for the LMP-settled Regulation generation output away from the Resource’s Offer curve at which it was dispatched.

### **D.27.2 Intermediate Calculations for RT_ASM_NRGA**

There are no intermediate calculations.

### **D.27.3 Charge Type Calculation for RT_ASM_NRGA**

*^ RT_ASM_NRGA_HR <u>Hourly Net Regulation Generation Adjustment Amount ($); for an AO.</u> This calculation is performed at Commercial Pricing Nodes where the AO owns the Resource that provided the Regulation Service.

= ΣCN   (   NRGA   )

*RT_ASM_NRGA <u>Daily Net Regulation Generation Adjustment ($);  for an AO.</u> = ΣH  (   RT_ASM_NRGA_HR   )

## **D.28 Contingency Reserve Deployment Failure Charge Amount (RT_ASM_CRDFC)**

The Real-Time Contingency Deployment Failure Charge Amount represents the charge incurred by Resources that fail to deploy Contingency Reserves at or above the Contingency Reserve Deployment Instruction.

The Real-Time Contingency Deployment Failure Charge Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Real-Time statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM _._

### **D.28.1 Calculation Inputs for RT_ASM_CRDFC**

*SHORTFALL_MW <u>Contingency Reserve Deployment Shortfall (MWh); at a Commercial</u> Pricing Node. This volume represents the Contingency Reserve Deployment Instruction minus the actual amount of Contingency Reserve deployed at the end of a given Contingency Reserve Deployment Period. *RT_LMP_EN_INT <u>Five Minute Real-Time LMP ($/MWh); at a Commercial Pricing Node.</u> The Real-Time Energy and Operating Reserve Market clearing price for Energy at a given Commercial Pricing Node in the Transmission Provider Region, which is equivalent to the marginal cost of serving demand at the Commercial Pricing Node. The Real-Time Locational Margin Price includes the MCC and the MLC.

### **D.28.2 Intermediate Calculations for RT_ASM_CRDFC**

*RT_LMP_CRDEVENT <u>Real-Time LMP of the Event ($/MWh); for a CP Node.  This value</u> represents the average of the Dispatch Interval RT_LMP_EN_INT for those Dispatch Intervals of the Contingency Reserve Deployment event.

*RT_ASM_CRDFC_CPN <u>Hourly Contingency Reserve Deployment Failure Charge ($); for a CP</u> Node. = ΣEvent   (  MAX ( SHORTFALL_MW * RT_LMP_CRDEVENT, 0 ) )

### **D.28.3 Charge Type Calculation for RT_ASM_CRDFC**

*^RT_ASM_CRDFC_HR <u>Hourly Contingency Reserve Deployment Failure Charge ($); for an AO.</u> This calculation is performed at Commercial Pricing Nodes where the AO owns the Resource that incurred the Contingency Reserve Deployment Shortfall.

- = ΣCN   (  RT_ASM_CRDFC_CPN )

*RT_ASM_CRDFC <u>Daily Contingency Reserve Deployment Failure Charge ($); for an AO.</u> = ΣH   (   RT_ASM_CRDFC_HR   )

## **D.29 Demand Response Allocation Uplift Amount (RT_DRR_UPL)**

The Real-Time Demand Response Allocation Uplift Amount represents the charges incurred by Asset Owners to compensate Demand Response Resources deployed and deemed beneficial based on the NBPT, in the Real-Time Energy and Operating Reserve Market. The charges are first apportioned to each Reserve Zone allocated to the Real-Time Energy Purchasers in the affected Reserve Zones, not to exceed the amount of Real-Time Energy Purchases for that Reserve Zone for a given hour. The excess is then recovered from all Asset Owners based on Load Ratio Share.

An asterisk (*) denotes a determinant that is displayed on an AO’s Real-Time statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM _._

### **D.29.1 Calculation Inputs for RT_DRR_UPL**

*DA_PHYSBuyer <u>Hourly Day-Ahead PBT Volume where the AO is the Transaction Buyer</u> (MWh); a Buyer is defined as an AO that receives energy from MISO, at a MISO defined Interface Commercial Pricing, for export out of MISO. The transaction volume is always presented as a positive value. *DA_PHYSSeller <u>Hourly Day-Ahead PBT Volume where the AO is the Transaction Seller</u> (MWh); a Seller is defined as an AO that supplies energy to MISO, at a MISO defined Interface Commercial Pricing Node, for import into MISO. The transaction volume is always presented as a positive value. *DA_SCHD <u>Hourly Day-Ahead Asset Schedule Volume (MWh); the Day-Ahead Asset</u> Schedule Volume is the market cleared offered generation, bid Load or offered DRR schedule by asset. A positive schedule represents a Load obligation and a negative schedule represents a supply obligation. There can be only a single schedule per asset. *DRR_ADJ_MTR <u>Demand Response Resource MW Reduction Volume (MWh); These</u> values are derived from submitted Meter Data provided by the Asset Owner of a Demand Response Resource.

|*NBPT|Hourly Modeled Net Benefit Price Threshold ($); amarket wide price<br>threshold modeled to represent the Hourly LMP price in which Demand<br>Response Resources become beneficial to the Market.|
|---|---|
|NXE|Hourly Non-Excessive Resource Energy Volume(MWh); at a<br>Commercial Pricing Node. This value represents the energy output of a<br>Resource circumscribed to its Excessive Energy Threshold. Please refer<br>to the previously defined calculation definition of this component.|
|.<br>*PCT_CPN_IN_ZN|Percent of CPNode in Reserve Zone(Unity); the percent share of the<br>Load at a Commercial Pricing Node applicable to a particular Reserve<br>Zone. The value is displayed as a number and should be divided by 100<br>for calculation purposes.|
|*RT_BLL_MTR|Real-Time Metered Billable Volume at a Commercial Pricing Node<br>(MWh); billable asset volume. When generation, Load, or DRR meter<br>data has been submitted by an MDMA, then the actual submitted volume<br>is used for settlements; otherwise alternate volume calculated by the<br>State Estimator is used. Please refer to the previously defined calculation<br>definition of this component.|
|RT_FIN_NET|Hourly Real-Time Net FBT Load Obligation(MWh); for an AO at a<br>Generation Commercial Pricing Node; This volume represents any<br>excess of FBT energy sold (and sourcing) less energy purchased (and<br>sinking) at a Generation Asset, Please refer to the previously defined<br>calculation definition of this component.|
|RT_GFACO_NET|Hourly Real-Time Net Carved-Out Grandfathered Transactions(MWh);<br>for an AO at a Generation Commercial Pricing Node. Please refer to the<br>previously defined calculation definition of this component.|
|*RT_LMP_EN_INT|Five minute Real-Time LMP($/MWh); at a Commercial Pricing Node.<br>The Real-Time Energy and Operating Reserve Market clearing price for<br>Energy at a given Commercial Pricing Node in the Transmission Provider<br>Region, which is equivalent to the marginal cost of serving demand at<br>the Commercial Pricing Node. The Real-Time Locational Margin Price<br>includes the MCC and the MLC.|

- *RT_PHYSBuyer <u>Hourly Real-Time PBT Volume (MWh); at a Commercial Pricing Node</u> where the AO is the Buyer (i.e., the AO is buying energy from MISO)

*RT_PHYSSeller <u>Hourly Real-Time PBT Volume (MWh); at a Commercial Pricing Node</u> where the AO is the Seller (i.e., the AO is selling energy to MISO)

SCHD_OFFSET_VOL <u>Hourly Schedule Volume (MWh); for a CP Node. Please refer to the</u> previously defined calculation definition of this component.

### **D.29.2 Intermediate Calculations for RT_DRR_UPL**

DRR_COMP_DRR

<u>Demand Response Compensation Amount ($); for each Demand</u> Response Resource Commercial Pricing Nodes. The formula result is displayed in dollars ($). The cost of Demand Response Resources is calculated for each Dispatch Interval when the 5 minute Real-Time LMP of the DRR CPNode is equal to or greater than the Net Benefits Price Threshold.

= ∑Interval ( IF RT_LMP_EN_INT ≥ NBPT THEN MAX((NXE + SCHD_OFFSET_VOL),0) * RT_LMP_EN_INT * 1/12 ELSE 0 )

DRR_COMP_ZN <u>Demand Response Resource Compensation by Reserve Zone ($): For</u> each Reserve Zone, the Hourly Demand Response Resource Compensation.

= ∑CN ( DRR_COMP_DRR * PCT_CPN_IN_ZN )

DRR_INJ_ZN

<u>Demand Response Reserve Zone Actual Injection Volume (MWh); for a</u> Reserve Zone with Demand Response Resource. The result represents the Actual Energy Injection Volume for all DRRs in a Reserve Zone = ∑CN ( DRR_ADJ_MTR * PCT_CPN_IN_ZN )

RT_EN_PUR_VOL_CPN <u>Hourly Real-Time Energy Purchases Volume (MWh); for a CP Node and</u> excluding EAR Export Schedules. This calculation represents the volume of Real-Time Energy Purchases for a CPNode

= ∑CN  [ MAX ( RT_BLL_MTR   -   DA_SCHD   +   RT_FIN_NET  + RT_GFACO_NET +   ∑ZN  MAX( DRR_ADJ_MTR ) , 0 ) +

MAX (RT_PHYSBUYER – DA_PHYSBUYER , 0 )  +  MAX (DA_PHYSSELLER – RT_PHYSSELLER , 0 ) ]

*RT_EN_PUR_VOL <u>Hourly Real-Time Energy Purchases (MWh); for each AO in a Reserve</u> Zone. This calculation represents the volume of Real-Time Energy Purchases for an Asset Owner for each Reserve Zone. = ∑AO-ZN  ( RT_EN_PUR_VOL_CPN *  PCT_CPN_IN_ZN ) *ZN_RT_EN_PUR_VOL <u>Hourly Real-Time Energy Purchases (MWh); for each Reserve Zone.</u> = ∑ZN  ( RT_EN_PUR_VOL ) *DRR_UPL_COMP <u>Hourly Demand Response Allocation Uplift Charge ($); for a Reserve</u> Zone. The cost of Demand Response Resources determined to be beneficial to the market as assessed by the Net Benefits Price Threshold and is allocated to the Reserve Zones in which the DRR Actual Injection occurred. In the event the DRR Actual Energy Injection exceeds the total Real-Time Energy Purchases in the Reserve Zone, the DRR compensation recovered by the Reserve Zone will be adjusted by quotient of Real-Time Energy Purchases and all DRR Actual Energy Injections within the Reserve Zone. = IF DRR_INJ_ZN ≤ ZN_RT_EN_PUR_VOL THEN DRR_COMP_ZN ELSE DRR_COMP_ZN * (  ZN_RT_EN_PUR_VOL / DRR_INJ_ZN) END IF **D.29.3 Charge Type Calculation for RT_DRR_UPL**

*^ RT_DRR_UPL_HR <u>Hourly Demand Response Allocation Uplift Charge ($); for an AO in a</u> Reserve Zone. The cost of Demand Response Resources is allocated to Asset Owners via the share of the Real-Time Energy Purchase Volume to the zonal Real-Time Energy Purchase Volume. = ∑AO [ DRR_UPL_COMP * ( RT_EN_PUR_VOL / ZN_RT_EN_PUR_VOL ) ] *RT_DRR_UPL <u>Daily Demand Response Allocation Uplift Charge ($); for an AO in a</u> Reserve Zone. = ΣH   (   RT_DRR_UPL_HR   )

## **D.30 Resource Adequacy Auction Amount (RT_RAA)**

The Real-Time Resource Adequacy Auction Amount represents the charges and credits related to the procurement of capacity and planning resources for reliability purposes.

The Real-Time Resource Adequacy Auction Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

An asterisk (*) denotes a determinant that is displayed on an AO’s Real-Time statement.

A caret (^) symbol represents the result is rounded based on MISO Market Settlements rounding methodology in the Market Settlements BPM _._

### **D.30.1 Calculation Inputs for RT_RAA**

*RT_BLL_MTR <u>Hourly Asset Withdrawal Volume at an asset CPNode (MWh); please</u> refer to the previously defined calculation definition of this component. *RA_ACP <u>Daily Resource Adequacy Auction Clearing Price ($/MW); for a Zone.</u> The capacity price at a Local Resource Zone resulting from the Planning Resource Auction. *RA_ZRC <u>Daily Resource Adequacy Zonal Resource Credit (MW); for an AO. A</u> UCAP-based MW that serves as the basis for resources providing capacity in the auction. RA_CLR_PRMR <u>Daily Resource Adequacy Cleared Planning Reserve Margin Requirement (MW); for an AO. The annual forecasted Demand</u> coincident with MISO’s annual peak, i.e., the Coincident Peak Demand forecast, including transmission losses, times one plus the Planning Reserve Margin of the Local Resource Zone where the Load is located. RA_ADJ_PRMR <u>Daily Resource Adequacy Adjusted Planning Reserve Margin Requirement (MW); for an AO. The Cleared Planning Reserve Margin</u> Requirement adjusted for those AOs using the Default Method for Retail Load Shifting.

- *RA_FRAP_PRMR <u>Daily Fixed Resource Adequacy Plan for Planning Reserve Margin Requirement (MW); for an AO. This amount represents identified</u> resources that an LSE has ownership or contractual rights that will be relied upon to meet the LSE’s Planning Reserve Margin Requirement in each Local Resource Zone.

*RA_FRAP_ZRC <u>Daily Fixed Resource Adequacy Plan for Zonal Resource Credit (MW);</u> for an AO. This amount represents identified resources that an LSE has ownership or contractual rights that will be relied upon to meet the LSE’s share of the Local Clearing Requirement in each Local Resource Zone.

*RA_RBDC_OPT_OUT_PRMR Reliability Based Demand Curve Opt Out Megawatts: This amount represents that an Asset Owner has opted out of the RBDC auction and will be satisfying their Resource Adequacy requirements outside the auction. *RA_RBDC_OPT_OUT_ZRC <u>Reliability Based Demand Curve Opt Out Megawatts: This amount</u> represents that an Asset Owner has opted out of the RBDC auction and will be satisfying their Resource Adequacy requirements outside the auction. RA_ZRC_RED_MW <u>Daily Resource Adequacy Zonal Resource Credit Reduction (MW): for a</u> Zone. This amount represents the total ZRC within a given zone resulting from reductions in ZRCs due to Diversified Contracts and Disqualifications. *RA_HEDGE <u>Daily Resource Adequacy Hedge (MW); for an AO for a distinct</u> Source/Sink Zone. This value represents those MWs from existing capacity agreements which hold LSEs harmless from price separation as a result of adding locational requirements to the Resource Adequacy provisions. RA_ZN_NET_BNFT <u>Daily Zonal Net Benefit ($); for a Zone. This value represents the</u> reduction in the amount paid by Load in a LRZ to reflect the actual cost of the resources obtained to meet the capacity requirement of such Load. *RA_HUC <u>Daily Historic Unit Consideration ($); for an AO.  Credit for an AO’s share</u> of Planning Resource Auction revenue resulting from historical transmission ownership or contractual arrangements.

*RA_HUC_MW Daily Historic Unit Consideration Megawatts (MW); This represents the megawatts associated with an AO’s share of  Planning Resource Auction revenue resulting from historical transmission ownership or contractual arrangements.

*RA_MISC_ADJ

<u>Daily Miscellaneous Adjustment</u> ($); for an AO. Charge or credit for an AO’s share of Resource Adequacy related penalties and redistribution of revenue, i.e., penalties associated with the Planning Resource Auction.

*RA_MWP <u>Daily Resource Adequacy Make Whole Payment ($); for an AO.  Credit</u> for an AO’s share of Planning Resource Auction revenue resulting from two (2) or more shortage seasons in the Planning Resource Auction.

*RA_MWP_ALLOC <u>Daily Resource Adequacy Make Whole Payment Allocation Amount ($);</u> for an AO.  Allocation of revenues from RA_MWP redistributed per Module E-1.

### **D.30.2 Intermediate Calculations for RT_RAA**

*RA_PRMR <u>Daily Resource Adequacy Planning Reserve Margin Requirement (MW);</u> for an AO within a given Zone.

= **IF** “Default Method” **THEN** RA_ADJ_PRMR **ELSE** RA_CLR_PRMR

RAA_BUYER <u>Daily Resource Adequacy Auction Buyer amount ($); for an AO.</u> = ΣAO-ZONE  ( RA_PRMR – RA_FRAP_PRMR - RA_RBDC_OPT_OUT_PRMR) *  RA_ACP

RAA_SELLER <u>Daily Resource Adequacy Auction Seller amount ($); for an AO.</u> = ΣAO-ZONE   ( RA_ZRC – RA_FRAP_ZRC - RBDC_OPT_OUT_ZRC ) * RA_ACP  *  (-1)

RA_ZRC_RED_BNFT <u>Daily Zonal Resource Credit Reduction Benefit ($); for a Zone.</u> = RA_ZRC_RED_MW * RA_ACP

*RA_BNFT_RATE <u>Daily Zonal Benefit Rate ($/MW); for a Zone.</u>

= ( RA_ZRC_RED_BNFT ) / ( ΣAO-ZONE   RA_PRMR ) RA_TOT_RED_BNFT <u>Daily Zonal Reduction Benefit ($); for an AO within a given Zone.</u> = RA_PRMR *  RA_BNFT_RATE  *  (-1) *RA_NET_BNFT_RATE <u>Daily Zonal Net Benefit Rate ($/MW); for a Zone.</u> = (RA_ZN_NET_BNFT) / (ΣAO-ZONE   RA_PRMR - ΣAO-ZONE   RA_HEDGE – ΣAO-ZONE   RA_HUC_MW) *RA_TOT_NET_BNFT <u>Daily Zonal Total Benefit ($); for an AO within a given Zone.</u> = ( RA_PRMR – RA_HEDGE_MW – RA_HUC_MW) * RA_NET_BNFT_RATE  *  (-1) RA_TOT_HEDGE_BNFT <u>Daily Hedge Benefit ($); for an AO.</u> = ( RA_ACPSINK – RA_ACPSOURCE ) * RA_HEDGE_MW  *  (-1) RA_TOT_BNFT <u>Daily Zonal Reduction Benefit ($); for an AO within a given Zone.</u> =  RA_TOT_RED_BNFT  +  RA_TOT_NET_BNFT   + RA_TOT_HEDGE_BNFT + RT_HUC + RA_MISC_ADJ +RA_MWP + RA_MWP_ALLOC

### **D.30.2.1 Charge Type Calculation for RT_RAA**

*RT_RAA <u>Daily Resource Adequacy Auction Amount ($); for an AO.</u> = ΣAO   (   RAA_BUYER + RAA_SELLER + RA_TOT_BNFT   )

## **D.31 Real-Time MVP Distribution (RT_ MVP_DIST)**

The Real Time MVP Distribution amount represents an AO’s monthly credit from MISO held MVP ARRs. The MVP ARRs are treated as options and will always result in credits to those AO’s who paid for the MVP Projects. The funds will be distributed using a load ratio share based on Monthly Net Actual Withdrawals (MNAEWs). MNAEW is comprised of both non-grandfathered energy withdrawals and exports for a given calendar month. This is the same ratio share by which AO’s are charged for MVP Projects. The MVP ARR revenue and MNAEW will be calculated by region (planning area) and the resulting credits summed to a single value. Electric Storage Resource withdrawals are exempt from this distribution. This calculation is performed upon settlement or resettlement of the last Operating Day of each calendar month.

### **D.31.1 Calculation Inputs for RT_MVP_DIST**

MNAEWREG <u>MVP Monthly Net Actual Energy Withdrawals for a region (MW):</u> Non-grandfathered nodal energy withdraw for a MISO region for the calendar month.

MISO_FEAS_DISC_FCTPK_TYP <u>MISO Discount Factor for Feasible ARRs (factor). Discount</u> factor used when ARR Auction Revenues are less than total monies to be paid to Feasible ARRs. Please refer to the definition for this determinant found elsewhere in this document.

### **D.31.2 Intermediate Calculations for RT_MVP_DIST**

FEAS_TARG PK_TYP / REG <u>Target Amount of Feasible MVP ARRs for a given peak type and</u> region ($); = Σ REG ((1 / ARR_DUR PK_TYP) * (ARR_FEAS_MW PK_TYP  * ARR_PRC PK_TYP))

MVP_ARR_FEAS_ACTPK_TYP / REG <u>Actual Amount of MVP Feasible ARRs for a given peak</u> type and region ($).

= FEAS_TARG PK_TYP / REG * MISO_FEAS_DISC_FCT PK_TYP

*AO_MNAEWREG <u>MNAEW for an Asset Owner and a Region (MW); MVP Monthly</u> Net Actual Energy Withdrawal volume for an Asset Owner and a region in the calendar month. = Σ AO REG { MNAEW } *MISO_MNAEWREG <u>MNAEW for all Asset Owners and a Region (MW); MVP Monthly</u> Net Actual Energy Withdrawal volume for all Asset Owners and a region in the calendar month. = Σ MISO REG { MNAEW }

AO_MNAEW_LRSREG <u>MVP ARR Distribution Ratio for Asset Owner and Region (ratio);</u> Ratio share used to distribute the FTR_ARR_ARR_TXN charge type amount held by MISO and representing all in-service MVP Projects. A given Asset Owner’s MNAEW for the month is divided by the MISO-wide MNAEW for the month. = AO_MNAEWREG  /  MISO_MNAEWREG *MISO_RT_MVP_DISTREG <u>Total MVP ARR Transaction Amount for Projects for a MISO Region ($); This is the total of ARR transaction amounts</u> representing MVP Projects which will be distributed to a given region’s MVP rate payers. = Σ { MVP_ARR_FEAS_ACTPK TYP / REG}

### **D.31.3 Charge Type Calculation for RT_MVP_DIST**

*^RT_MVP_DIST <u>MVP_ARR_Distribution for an Asset Owner ($); An Asset Owner’s</u> share of the ARR transaction monies distributed to MVP rate payers. = Σ ( MISO_RT_MVP_DISTREG  * AO_MNAEW_LRSREG)

## **D.32 Real-Time Ramp Capability Amount (RT_RC_AMT)**

The Real-Time Ramp Capability Amount represents an AO’s compensation for Ramp Capability in the Real-Time Energy and Operating Reserve Market, net of Ramp Capability amounts in the Day-Ahead Energy and Operating Reserve Market.

The Real-Time Ramp Capability Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

### **D.32.1 Calculation Inputs for RT_RC_AMT**

*DA_DRC_VOL <u>Day-Ahead Down Ramp Capability Volume (MWh); at a Commercial</u> Pricing Node. The amount of Down Ramp Capability volume in the DayAhead Energy and Operating Reserve Market.

*DA_URC_VOL <u>Day-Ahead Up Ramp Capability Volume (MWh); at a Commercial Pricing</u> Node. The amount of Up Ramp Capability volume in the Day-Ahead Energy and Operating Reserve Market.

**RT_DRC_VOL <u>Real-Time Down Ramp Capability Volume (MWh); at a Commercial</u> Pricing Node. The amount of Down Ramp Capability volume in the RealTime Energy and Operating Reserve Market.

**RT_DRC_MCP <u>Real-Time Down Ramp Capability Market Clearing Price ($/MWh); at a</u> Commercial Pricing Node. **RT_URC_VOL <u>Real-Time Up Ramp Capability Volume (MWh); at a Commercial Pricing</u> Node. The amount of Up Ramp Capability volume in the Real-Time Energy and Operating Reserve Market.

**RT_URC_MCP <u>Real-Time Up Ramp Capability Market Clearing Price ($/MWh); at a</u> Commercial Pricing Node.

### **D.32.2 Intermediate Calculations for RT_RC_AMT**

RT_DRC <u>Hourly Real-Time Down Ramp Capability Amount ($); This amount</u> represents the Hourly net Down Ramp Capability Volume multiplied by the Down Ramp Capability Market Clearing Price.

= ∑interval ( (  RT_DRC_VOL  - DA_DRC_VOL ) * RT_DRC_MCP ) /12

RT_URC <u>Hourly Real-Time Up Ramp Capability Amount ($); This amount</u> represents the Hourly net Up Ramp Capability Volume multiplied by the Up Ramp Capability Market Clearing Price. = ∑interval ( ( RT_URC_VOL  - DA_URC_VOL ) * RT_URC_MCP ) /12 *RT_RC_CPN <u>Hourly Real-Time Ramp Capability for CP Node ($); for a CP Node.</u> = ( RT_DRC + RT_URC ) * -1

### **D.32.3 Charge Type Calculations for RT_RC_AMT**

^RT_RC_AMT_HR <u>Hourly Real-Time Ramp Capability Amount ($); at a Commercial Pricing</u> Node. Calculation is performed for Commercial Pricing Nodes clearing Ramp Capability in the Real-Time Energy and Operating Reserve Market. The hourly amount is the sum of the Up Ramp Capability and Down Ramp Capability amounts. = ∑CN  ( RT_RC_CPN ) *RT_RC_AMT <u>Real-Time Ramp Capability Amount ($); the total daily amount due to the</u> Asset Owner that owns the qualified Resource or Resources clearing Ramp Capability. = ∑H   (   RT_RC_AMT_HR   )

## **D.33 Real-Time Schedule 49 Cost Distribution Amount (RT_SCHD_49_DIST)**

The Real-Time Schedule 49 Cost Distribution Amount is designed to recover the cost for Available System Capacity (ASC) Usage based on Tariff Schedule 49.  Each month a share of the ASC costs is allocated MISO-wide to Market Participants in an amount equal to the Monthly Excess Congestion Factor multiplied by the Monthly Settlement Costs and allocated based on their Modified-Wide Market Load Ratio Share.  The Monthly Excess Congestion Factor will initially be set at 60% based on historical data and may be updated periodically to minimize the annual resettlement amount. The Monthly Excess Congestion Factor will be posted on MISO’s public website. The remaining Settlement Agreement Costs are then allocated based on the Midwest Non-Binding Import Percentage (in MWh) and the Midwest Modified Market Load Ratio Share for Midwest Market Participants, and by the South Non-Binding Import Percentage (in MWh) and South Modified Market Load Ratio Share for Southern Market Participants.  The Modified Market Load Ratio Share includes the Actual Energy Withdrawals, Export Schedules, and Post-Integration Pseudotie volumes of a Market Participant.

An annual Resettlement will take place after each yearly period (outlined below).  This Resettlement will be based on the actual Day-Ahead and Real-Time excess congestion on the Regional Directional Transfer (RDT) constraint for the period to determine the actual charges that should have been levied, less the monthly charges actually billed during the period.

Like the Monthly Cost Allocation Methodology, the annual Resettlement will be calculated separately for Midwest and South Market Participants.  The RDT Excess Congestion costs will include Day Ahead congestion (less any FTR credits based on positions held across the RDT interface) plus any Real-Time excess congestion on the RDT constraint.

For Midwest Market Participants, the calculation will utilize the lesser of the RDT Excess Congestion and the annual Settlements Agreement Costs and multiply the figure by the Modified Market Load Ratio Share.  The outcome will be added to the greater of the Settlement Agreement Costs minus the RDT Excess Congestion or 0 multiplied by the Annual Midwest Non-Binding Import Percent and the Midwest Modified Market Load Ratio

Share.  The resulting figure represents charges the Midwest Market Participant should have received throughout the annual period.  This figure is then netted against the Monthly Schedule 49 charges that were billed during the annual period for Midwest Market Participants resulting in a Resettlement charge or credit.

Similarly for South Market Participants, the calculation will utilize the lesser of the RDT Excess Congestion and the annual Settlements Agreement Costs and multiply the figure by the Modified Market Load Ratio Share.  The outcome will be added to the greater of the Settlement Agreement Costs minus the RDT Excess Congestion or 0 multiplied by the Annual South Non-Binding Import Percent and the South Modified Market Load Ratio Share.  The resulting figure represents charges the South Market Participant should have received throughout the annual period.  This figure is then netted against the Monthly Schedule 49 charges that were billed during the annual period for each South Market Participants resulting in a Resettlement charge or credit.

The Real-Time Schedule 49 Cost Distribution Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.  The charges will be calculated on the last calendar day of the month, however no charges will appear on the S7 or S14 statements.  The initial charge will be calculated on the S55 to coincide with the payment schedule as defined in the JOA Agreement. Incremental charges or credits will appear on the S105 statement.

The annual Resettlement figure, including billing determinants will be included in the RealTime Schedule 49 Cost Distribution Amount on the Real-Time Energy and Operating Reserve Market Settlement Statement.  These charges will be calculated on the last day of the annual period.  No charges will appear on the S7 or S14 statements.  The initial charge will be calculated on the S55 of the final day of the annual period to coincide with the payment schedule as defined in the JOA Agreement.  Incremental charges or credits will appear on the S105 statement.

The following Annual Cost Allocation Resettlement Periods will constitute a “year” as it pertains to the resettlement calculations:

- February 1, 2021, through January 31, 2022

- February 1, 2022, through December 31, 2022

- January 1, 2023, through December 31, 2023

- January 1 through December 31 for all periods thereafter

### **D.33.1 Calculation Inputs for RT_SCHD_49_DIST**

*MONTHLY_COST_AMT <u>Monthly Cost Amount ($); the monthly cost incurred by MISO under the</u> JOA Settlement.  The amount is set based on the ASC Usage Capacity Factor for the previous year and remains constant during the following year.

*ANNUAL_COST_AMT <u>Annual Cost Amount ($); the annual cost incurred by MISO under the JOA</u> Settlement Agreement.  The amount is set based on the ASC Usage Capacity Factor for the previous year as defined in Articles II and IV of the JOA Settlement. *MECSF_PCT <u>Monthly Excess Congestion Settlement Factor (%);</u> The factor utilized in monthly settlements to apportion Settlement Agreement Costs between Modified Market Load Ratio Share and sub-regional allocation.  This factor will be initially set at 60% and may be updated periodically to minimize the annual resettlement and will be posted on MISO’s public website. *NB_IMPORT_PCT <u>Non-Binding Percent Factor (%); The factor utilized in monthly settlements</u> to apportion Settlement Agreement Costs remaining after the Monthly Congestion Settlement Factor is applied. *MIDWEST_IMP_PCT <u>Midwest Import Percent (%); the monthly share of non-binding hourly</u> market flows (MWh) above the contract path capacity in the South to Midwest direction. *SOUTH_IMP_PCT <u>South Import Percent (%); the monthly share of non-binding hourly</u> market flows (MWh) above the contract path capacity in the Midwest to South direction. *MDW_NB_IMP_PCT_YR <u>Annual Non-Binding Import Percent (factor); for the Midwest Region.  The</u> yearly non-binding import percent for the Midwest Region. *SO_NB_IMP_PCT_YR <u>Annual Non-Binding Import Percent (factor); for the South Region.  The</u> yearly non-binding import percent for the South Region.

*RDT_EXCESS_CONG <u>Regional Directional Transfer (RDT) Excess Congestion ($); Day-Ahead</u> congestion on the RDT constraint net of any FTR credits that are due to FTR holders based on FTR positions held across the RDT interface plus any Real-Time excess congestion on the RDT constraint. N_GFA_ARC <u>Hourly Real-Time Billable Schedule less Grandfathered Agreement Transaction Volume and Real-Time ARC Adjustment (MWh); please</u> refer to the previously defined calculation definition of this component. RT_DRRII_INJ_VOL <u>Hourly Real-Time DRR II Injection Volume (MWh); the energy injection</u> volume for a DRR II, calculated as minus one times the difference between the dispatch maximum and the billable meter load at the DRR II bus. Please refer to the previously defined calculation definition of this component. *RT_PHYSBuyer <u>Hourly Real-Time PBT Volume where the AO is the Buyer (MWh); the</u> Buyer is defined as an AO that receives energy from MISO at an Interface Commercial Pricing Node for export out of MISO.  Only wheel out type physical schedules are included in this calculation. *PCT_INT_IN_ MDW <u>Percent of Interface CPNode in the Midwest Region (Unity); the percent</u> share of an Interface Commercial Pricing Node applicable to the Midwest Region. The value is displayed as a number and should be divided by 100 for calculation purposes. *PCT_INT_IN_ SO <u>Percent of Interface CPNode in the South Region</u> (Unity); the percent share of an Interface Commercial Pricing Node applicable to the South Region. The value is displayed as a number and should be divided by 100 for calculation purposes. *RT_FINPseudo-Seller <u>Hourly Real-Time (pseudo) FBT Volume at a Commercial Pricing Node where the AO is the Transaction Seller (MWh); the Seller is defined as</u> the AO that supplies the FBT volume at the source Commercial Pricing Node. The transaction volume is always presented as a positive value. RT Schedule 49 Distribution only considers pseudo-tie Financial Schedules where the source pseudo-tie generator has an effective date greater than or equal to January 1, 2014 and the sink is at an Interface CPNode.

### **D.33.2 Intermediate Calculations for RT_SCHD_49_DIST**

AO LOAD_VOL_ MDW <u>AO Monthly Load Volume (MWH); for the Midwest Region.  Monthly sum</u> of an AO’s load volume for Midwest Region.  The region is determined by the LBA of the CPNode. =∑MDWREG  IF N_GFA_ARC > 0 or RT_DRRII_INJ_VOL > 0 THEN ( N_GFA_ARC + RT_DRRII_INJ_VOL ) AO LOAD_VOL_MDW_YR <u>AO Annual Load Volume (MWH); for the Midwest Region.  Annual sum</u> of an AO’s load volume for Midwest Region.  The region is determined by the LBA of the CPNode.

- = ∑ YEAR  AO LOAD_VOL_ MDW

AO LOAD_VOL_SO <u>AO Monthly Load Volume (MWH); for the South Region.  Monthly sum of</u> an AO’s load volume for South Region.  The region is determined by the LBA of the CPNode. =∑SOREG  IF N_GFA_ARC > 0 or RT_DRRII_INJ_VOL > 0 THEN ( N_GFA_ARC + RT_DRRII_INJ_VOL ) AO LOAD_VOL_SO_YR <u>AO Annual Load Volume (MWH); for the South Region.  Annual sum of</u> an AO’s load volume for South Region.  The region is determined by the LBA of the CPNode. = ∑ YEAR  AO LOAD_VOL_SO AO LOAD_VOL_YR <u>AO Annual Load Volume (MWH); for the MISO Market.  Annual sum of</u> an AO’s load volume for market wide. = ∑ ( AO LOAD_VOL_SO_YR + AO LOAD_VOL_MDW_YR ) AO_EXPORT_VOL_MDW <u>AO Monthly Export Volume (MWH); for the Midwest Region.  Monthly sum</u> of an AO’s real-time wheel out export schedule volume in the Midwest Region.  The region is determined by the sink Interface CPNode on the export schedule. =∑MDWREG  ( RT_PHYSBUYER * PCT_INT_IN_MDW )

AO_EXPORT_VOL_MDW_YR <u>Annual AO Export Volume (MWH); for the Midwest Region.  Annual sum</u> of an AO’s real-time wheel out export schedule volume in the Midwest Region.  The region is determined by the sink Interface CPNode on the export schedule. =∑YEAR  ( AO_EXPORT_VOL_MDW ) AO_EXPORT_VOL_SO <u>AO Monthly Export Volume (MWH); for the South Region.  Monthly sum</u> of an AO’s real-time wheel out export schedule volume for the South Region.  The region is determined by the sink Interface CPNode on the export schedule. =∑SOREG  ( RT_PHYSBUYER * PCT_INT_IN_SO ) AO_EXPORT_VOL_SO_YR <u>Annual AO Export Volume (MWH); for the South Region.  Annual sum of</u> an AO’s real-time wheel out export schedule volume in the South Region. The region is determined by the sink Interface CPNode on the export schedule. =∑YEAR  ( AO_EXPORT_VOL_SO )

AO_EXPORT_VOL_YR <u>Annual AO Export Volume (MWH); for the MISO Market.  Annual sum of</u> an AO’s real-time wheel out export schedule volume market wide.  The region is determined by the sink Interface CPNode on the export schedule. =∑ ( AO_EXPORT_VOL_MDW_YR + AO_EXPORT_VOL_SO_YR ) AO_PSEUDO_VOL_MDW <u>AO Monthly Pseudo-tie Volume (MWH); for the Midwest Region. Monthly</u> sum of an AO’s pseudo-tie volume for the Midwest Region.  The region is determined by the sink Interface CPNode on the financial schedule. =∑MDWREG  ( RT_FINPseudo-Seller * PCT_INT_IN_MDW ) AO_PSEUDO_VOL_MDW_YR <u>Annual AO Pseudo-tie Volume (MWH); for the Midwest Region. Annual</u> sum of an AO’s pseudo-tie volume for the Midwest Region.  The region is determined by the sink Interface CPNode on the financial schedule. =∑Year  ( AO_PSEUDO_VOL_MDW ) AO_PSEUDO_VOL_SO <u>AO Monthly Pseudo-tie Volume</u> (MWH); for the South Region. Monthly sum of an AO’s pseudo-tie volume for the South Region.  The region is determined by the sink Interface CPNode on the financial schedule. =∑SOREG  ( RT_FINPseudo-Seller * PCT_INT_IN_SO ) AO_PSEUDO_VOL_SO_YR <u>AO Monthly Pseudo-tie Volume</u> (MWH); for the South Region. Monthly sum of an AO’s pseudo-tie volume for the South Region.  The region is determined by the sink Interface CPNode on the financial schedule. =∑Year  ( AO_PSEUDO_VOL_SO ) AO_PSEUDO_VOL_YR Annual <u>AO Pseudo-tie Volume (MWH); for the Midwest Region. Annual</u> sum of an AO’s pseudo-tie volume for the Midwest Region.  The region is determined by the sink Interface CPNode on the financial schedule. =∑Year  ( AO_PSEUDO_VOL_MDW_YR + AO_PSEUDO_VOL_SO_YR  ) AO_TOTAL_VOL_MDW <u>AO Monthly Total Volume</u> (MWh); for the Midwest Region.  Sum of the load, export, and pseudo-tie volume for an AO for the Midwest Region. =∑ ( AO_LOAD_VOL_MDW + AO_EXPORT_VOL_MDW + AO_PSEUDO_VOL _MDW ) AO_TOTAL_VOL_MDW_YR <u>Annual AO Total Volume (MWh); for the Midwest Region.  Sum of the load,</u> export, and pseudo-tie volume for an AO for the Midwest Region. =∑Year ( AO_TOTAL_VOL_MDW )

AO_TOTAL_VOL_SO <u>AO Monthly Total Volume (MWh); for the South Region.  Sum of the load,</u> export, and pseudo-tie volume for an AO for the South Region. =∑ ( AO_LOAD_VOL_SO + AO_EXPORT_VOL_SO + AO_PSEUDO_VOL_SO ) AO_TOTAL_VOL_SO_YR <u>Annual AO Total Volume (MWh); for the South Region.  Sum of the load,</u> export, and pseudo-tie volume for an AO for the South Region. =∑Year ( AO_TOTAL_VOL_SO ) AO_TOTAL_VOL_YR <u>Annual AO Total Volume (MWh); for the MISO Market.  Sum of the load,</u> export, and pseudo-tie volume for an AO market wide. =∑Year ( AO_TOTAL_VOL_MDW_YR + AO_TOTAL_VOL_SO ) MDW_TOTAL_VOL <u>Monthly Total Volume (MWh); for the Midwest Region. Sum of all AO’s</u> total volumes in the Midwest Region. =∑ ( AO_TOTAL_VOL_MDW ) SO_TOTAL_VOL <u>Monthly Total Volume (MWh); for the South Region.  Sum of all AO’s</u> total volumes in the South Region. =∑ ( AO_TOTAL_VOL_SO )* AO_MLRS_MDW <u>AO Modified Load Ratio Share (factor); in the Midwest</u> Region.  An AO’s monthly ratio share of the total volume in the Midwest Region. = ( AO_TOTAL_VOL_MDW / MDW_TOTAL_VOL ) *AO_MDW_AMT <u>AO Modified Load Ratio Share Amount ($); in the Midwest Region.  An</u> AO’s dollar amount of the Monthly Cost Amount after applying the NonBinding Import Percent, Midwest Import Percent and distributed by their Midwest Market Load Ration Share. = ( AO_MLRS_MDW * MIDWEST_IMP_PCT * NB_IMPORT_AMT ) *AO_MDW_AMT_YR <u>Asset Owner’s Annual Amount ($); for Midwest Region.  An Asset Owner’s</u> amount of the maximum of the Annual Cost Amount - RDT Excess Congestion Amount or $0, times the annual Non-Binding Import Percent and the AO’s annual Midwest Modified Market Load Ratio Share. = ((max (ANNUAL_COST_AMT – RDT_EXCESS_CONG, 0) * MDW_NB_IMP_PCT_YR * AO_MDW_MKT_MLRS_YR ) * AO_MDW_MKT_MLRS_YR <u>Annual AO Modified Load Ratio Share (factor); in the Midwest Region.  An</u> AO’s annual ratio share of the total volume in the Midwest Region. =∑Year ( AO_TOTAL_VOL_MDW / MDW_TOTAL_VOL )

* AO_MLRS_SO <u>AO Modified Load Ratio Share (factor); in the South Region.  An AO’s</u> monthly ratio share of the total volume in the South Region. = ( AO_TOTAL_VOL_SO / SO_TOTAL_VOL ) *AO_SO_AMT <u>AO Modified Load Ratio Share Amount ($); in the South Region.  An</u> AO’s dollar amount of the Monthly Cost Amount after applying the NonBinding Import Percent, South Import Percent and distributed by their South Market Load Ration Share. = ( AO_MLRS_SO * SOUTH_IMP_PCT * NB_IMPORT_AMT )

*AO_SO_AMT_YR <u>Asset Owner’s Annual Amount ($); for South Region.  An Asset Owner’s</u> amount of the maximum of the Annual Cost Amount - RDT Excess Congestion Amount or $0, times the annual Non-Binding Import Percent and the AO’s annual South Modified Market Load Ratio Share. = ((max (ANNUAL_COST_AMT – RDT_EXCESS_CONG, 0) * SO_NB_IMP_PCT_YR * AO_SO_MKT_MLRS_YR ) * AO_SO_MKT_MLRS_YR <u>Annual AO Modified Load Ratio Share (factor); in the South Region.  An</u> AO’s annual ratio share of the total volume in the South Region. =∑Year ( AO_TOTAL_VOL_SO / SO_TOTAL_VOL ) AO_MKT_TOTAL_VOL <u>AO Market-wide Monthly Total Volume (MWh); for an AO.  Monthly sum</u> of an AO’s total volume market wide. =  ( AO_TOTAL_VOL_MDW + AO_TOTAL_VOL_SO )

AO_MKT_TOTAL_VOL_YR <u>Annual AO Market-wide Total Volume (MWh); for an AO.  Annual sum of</u> an AO’s total volume market wide. =∑ Year  ( AO_TOTAL_VOL_MDW + AO_TOTAL_VOL_SO ) MISO_MKT_TOTAL_VOL <u>MISO Market-wide Monthly Total Volume (MWh); for MISO.  Monthly</u> Market-wide sum of total volumes. =∑ ( MDW_TOTAL_VOL + SO_TOTAL_VOL )

MISO_MKT_TOTAL_VOL_YR <u>MISO Market-wide Annual Total Volume (MWh); for MISO.  Annual</u> Market-wide sum of total volumes. =∑ Year ( MISO_MKT_TOTAL_VOL ) *AO_MKT_MLRS <u>AO Market-wide Modified Load Ratio Share (factor); by AO.  An AO’s</u> ratio share of the total volume in the market. =  ( AO_MKT_TOTAL_VOL / MISO_MKT_TOTAL_VOL )

*AO_MKT_MLRS_YR <u>Annual AO Market-wide Modified Load Ratio Share (factor); by AO.  An</u> AO’s ratio share of the total volume in the market. =∑ YEAR   ( AO_MKT_TOTAL_VOL / MISO_MKT_TOTAL_VOL ) *MECSF_AMT <u>Monthly Excess Congestion Settlement (Factor) Amount ($); The portion</u> of the Monthly Cost Amount utilized in monthly settlements to be distributed to Asset Owners via their Modified Market Load Ration Share. = ( MONTHLY_COST_AMT * MECSF_PCT ) *AO_MECSF_AMT <u>An AO’s Monthly Share of the Monthly Excess Congestion Settlement Amount ($); An AO’s share of the Monthly Excess Congestion</u> Settlement Amount based on their Modified Market Load Ratio Share. = ( MONTHLY_COST_AMT * MECSF_PCT * AO_MKT_MLRS ) *AO_MKT_MDW_PCT <u>AO Market Midwest Percent (factor); An AO’s percent of their Total</u> Volume in the Midwest Region. =  IF ( AO_MKT_TOTAL_VOL = 0 ) THEN 0 ELSE ( AO_TOTAL_VOL_MDW / AO_MKT_TOTAL_VOL ) *AO_MKT_SO_PCT <u>AO Market South Percent (factor); An AO’s percent of their Total Volume</u> in the South Region. = IF ( AO_MKT_TOTAL_VOL = 0 ) THEN 0 ELSE ( AO_TOTAL_VOL_SO / AO_MKT_TOTAL_VOL ) *AO_MECSF_MDW_AMT <u>AO MECSF Midwest Amount ($); An AO’s Midwest amount of their</u> MECSF based on the ratio of their Total Volume in the Midwest Region. = ( AO_MKT_MDW_PCT * AO_MECSF_AMT )

*AO_MECSF_SO_AMT <u>AO MECSF South Amount ($); An AO’s South amount of their MECSF</u> based on the ratio of their Total Volume in the South Region. = ( AO_MKT_SO_PCT * AO_MECSF_AMT ) *AO_MKT_WIDE_AMT_YR <u>An AO’s Annual Share of the Annual Excess Congestion Settlement Amount or the Annual Cost Amount ($); An AO’s annual share of the</u> lesser of the Monthly Excess Congestion Settlement Amount or the Annual Cost Amount based on their annual Modified Market Load Ratio Share. = ( min ( RDT_EXCESS_CONG, ANNUAL_COST_AMT ) * (AO_MKT_MLRS_YR) *AO_MKT_MDW_PCT_YR <u>Annual AO Market Midwest Percent (factor); An AO’s annual percent of</u> their Total Volume in the Midwest Region.

- =∑Year ( AO_TOTAL_VOL_MDW / AO_MKT_TOTAL_VOL )

- *AO_MKT_SO_PCT_YR <u>Annual AO Market South Percent (factor); An AO’s annual percent of their</u> Total Volume in the South Region. =∑Year ( AO_TOTAL_VOL_SO / AO_MKT_TOTAL_VOL )

- *AO_MKT_MDW_AMT_YR <u>Annual AO Market Midwest Amount ($); An AO’s annual Midwest amount</u> of their annual Market Wide Amount based on the ratio of their Total Volume in the Midwest Region. = ( AO_MKT_WIDE_AMT_YR * AO_MKT_MDW_PCT_YR )

- *AO_MKT_SO_AMT_YR <u>Annual AO South Midwest Amount ($); An AO’s annual South amount of</u> their annual Market Wide Amount based on the ratio of their Total Volume in the South Region. = ( AO_MKT_WIDE_AMT_YR * AO_MKT_SO_PCT_YR )

- *NB_IMPORT_AMT <u>Non-Binding Import (Factor) Amount ($); The portion of the Monthly Cost</u> Amount utilized in monthly settlements to be distributed to Midwest and South Asset Owners based on their region’s Non-Binding Import Percentage and regional Modified Market Load Ratio Share respectively. = ( MONTHLY_COST_AMT * NB_IMPORT PCT )

- *RT_SCHD_49_DIST_MDW <u>Real-Time Schedule 49 Cost Distribution Amount for a Midwest Market Participant ($); A Midwest Market Participant’s share of the Monthly Cost</u> Amount based on their load ratio share of the market plus their share of the regional non-binding import amount based on the Midwest Import Percentage and their regional load ratio share. = ( AO_MECSF_MDW_AMT +  AO_MDW_AMT )

- *RT_SCHD_49_DIST_MDW_YR Annual Real-Time Schedule 49 Cost Distribution Amount for a Midwest <u>Market Participant ($); A Midwest Asset Owner’s sum of Real Time</u> Schedule 49 Distribution Charges for the year. =∑ YEAR ( RT_SCHD_49_DIST_MDW )

*RT_SCHD_49_DIST_SO <u>Real-Time Schedule 49 Cost Distribution Amount for a South Asset Owner ($); A South Asset Owner share of the Monthly Cost Amount</u> based on their load ratio share of the market plus their share of the regional non-binding import amount based on the South Import Percentage and their regional load ratio share.

= ( AO_MECSF_SO_AMT +  AO_SO_AMT)

- *RT_SCHD_49_DIST_SO_YR <u>Annual Real-Time Schedule 49 Cost Distribution Amount for a South</u>

   - <u>Asset Owner ($); A South Asset Owner’s sum of Real Time Schedule 49</u> Distribution Charges for the year.

=∑ YEAR ( RT_SCHD_49_DIST_SO )

- *RT_SCHD_49_DIST_MDW_RS Annual Real-Time Schedule 49 Distribution Resettlement ($); for a Midwest Asset Owner.  A Midwest Asset Owner’s annual resettlement amount based on actual annual excess congestion on the RDT Constraint minus their monthly Real-Time Schedule 49 Distribution Charges for the year.

   - = ( AO_MKT_MDW_AMT_YR + AO_MDW_AMT_YR - RT_SCHD_49_DIST_MDW_YR )

- *RT_SCHD_49_DIST_SO_RS <u>Annual Real-Time Schedule 49 Distribution Resettlement ($); for a South</u> Asset Owner.  A South Asset Owner’s annual resettlement amount based on actual annual excess congestion on the RDT Constraint minus their monthly Real-Time Schedule 49 Distribution Charges for the year. = ( AO_MKT_SO_AMT_YR + AO_SO_AMT_YR - RT_SCHD_49_DIST_SO_YR )

### **D.33.3 Charge Type Calculation for RT_SCHD_49_DIST**

*^RT_SCHD_49_DIST

<u>Real-Time Schedule 49 Cost Distribution Amount</u> ($); for an AO. The formula result is for a particular month and will also include the Annual Cost Resettlement Amount on the S55 for the last day of the year.  The amount is rounded to the nearest cent. The formula result is displayed in dollars.

= *RT_SCHD_49_DIST_MDW + *RT_SCHD_49_DIST_SO +

*RT_SCHD_49_DIST_ MDW_RS + *RT_SCHD_49_DIST_SO_RS

## **D.34 Real-Time Short-Term Reserve Amount (RT_ASM_STR)**

The Real-Time Short-Term Reserve Amount represents an AO’s compensation for Short-Term Reserve in the Real-Time Energy and Operating Reserve Market, net of Short-Term Reserve amounts in the Day-Ahead Energy and Operating Reserve Market.

The Real-Time Short-Term Reserve Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

### **D.34.1 Calculation Inputs for RT_ASM_STR**

*DA_STR_VOL

<u>Hourly Day-Ahead Short-Term Reserve Volume (MWh); the amount of Short-Term Reserve cleared in the Day-Ahead Energy and Operating</u> Reserve Market for a qualified Resource.

**RT_STR_MW

<u>Real Time Short-Term Reserve Volume (MWh); at a Commercial Pricing</u> Node. The amount of Short-Term Reserve cleared in the Real-Time Energy and Operating Reserve Market.

**RT_STR_MCP

<u>Real Time Short-Term Reserve Market Clearing Price ($/MWh); at a</u> Commercial Pricing Node. The Dispatch Interval Real-Time Market Clearing Price for Short-Term Resreve at a given Commercial Pricing Node

### **D.34.2 Intermediate Calculations for RT_ASM_STR**

*RT_ASM_STR_CPN

<u>Hourly Real-Time Short-Term Reserve Amount ($); for a CP Node.</u> = ∑interval  ( ( RT_STR_MW – DA_STR_VOL ) * RT_STR_MCP * 1/12 * -1 )

### **D.34.3 Charge Type Calculation for RT_ASM_STR**

*^RT_ASM_STR_HR

<u>Hourly Real-Time Short-Term Reserve Amount ($); at a Commercial</u> Pricing Node. Calculation is performed for Commercial Pricing Nodes clearing Short-Term Reserve in the Real-Time Energy and Operating Reserve Market. The hourly amount is the product of net cleared megawatts and Real-Time Short-Term Reserve Market Clearing Price. = ∑CN  ( RT_ASM_STR_CPN )

- *RT_ASM_STR

<u>Real-Time Short-Term Reserve Amount ($); the total daily amount due to</u> the AO that owns the qualified Resource or Resources clearing ShortTerm Reserve.

- = ∑H  ( RT_ASM_STR_HR )

## **D.35 Short-Term Reserve Cost Distribution Amount (RT_ASM_STR_DIST)**

The Real-Time Short-Term Reserve Cost Distribution Amount represents the allocation to Load and Exports by AO for the total cost of procurement of Short-Term Reserve in the Day-Ahead and Real-Time Energy and Operating Reserve Market.

The Real-Time Short-Term Reserve Cost Distribution Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

### **D.35.1 Calculation Inputs for RT_ASM_STR_DIST**

*RT_BLL_MTR <u>Hourly Asset Withdrawal Volume at an asset CPNode (MWh); this</u> represents the total hourly load volume at an asset Commercial Pricing Node where the asset is owned by the AO. An asset CPNode is any node associated with a GENRES, LOAD, EAR, DRR1 or DRR2 asset entity. *PCT_CPN_IN_ZN <u>Percent of CPNode in Reserve Zone (Unity); the percent share of the</u> Load at a Commercial Pricing Node applicable to a particular Reserve Zone. The value is displayed as a number and should be divided by 100 for calculation purposes. *RT_GFACOBuyer <u>Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is the buyer and owns an Asset at the Commercial Pricing Node (MWh);</u> please refer to the previously defined calculation definition of this component. *RT_GFACOSeller <u>Hourly Real-Time Carved-Out GFA Transaction Volume where the AO is the seller and owns an Asset at the Commercial Pricing Node (MWh);</u> please refer to the previously defined calculation definition of this component. *RT_PHYSBuyer <u>Hourly Real-Time PBT Volume where the AO is the Buyer (MWh); a</u> Buyer is defined as an AO that receives energy from MISO, at a MISO defined interface Commercial Pricing, for export out of MISO.

*RT_PHYS_TYPE <u>Real-Time Physical Schedule Type (value); the type code on a Real-</u> Time Physical Schedule. *DA_STR_VOL <u>Hourly Day-Ahead Short-Term Reserve Volume (MWh); the amount of</u> Short-Term Reserve cleared in the Day-Ahead Energy and Operating Reserve Market for a qualified Resource. *DA_STR_MCP <u>Hourly Day-Ahead Short-Term Reserve Market Clearing Price ($/MWh);</u> the hourly Short-Term Reserve Market Clearing Price at a Commercial Pricing Node. *RT_ASM_STR_CPN <u>Hourly Real-Time Short-Term Reserve Amount ($); for a CP Node.</u> Refer to definition in RT_ASM_STR section. *ASM_STR_DIST_EXEMPT <u>ASM Short-Term Exemption Flag; this flag indicates the CPNode is</u> exempt from all ASM Short-Term Reserve charges. This status is entered at the time of registration.

### **D.35.2 Intermediate Calculations for RT_ASM_STR_DIST**

RT_ASM_STR_GFA_SELLER_DIST_VOLCN <u>Hourly Short-Term Reserve GFA Distribution Volume (MWh); for a CPNode. Hourly ASM Short-Term Reserve cost distribution-</u> liable GFACO energy withdrawal volume at the Sink CPNode. =   IF ASM_STR_DIST_EXEMPT = ‘N’ THEN ∑Transactions   (   RT_GFACOSELLER   ) ELSE 0

*RT_ASM_STR_GFA_SELLER_DIST_VOLAO-ZN <u>Hourly Short-Term Reserve GFA Distribution Volume (MWh); for an AO in a Reserve Zone. Hourly ASM Short-Term</u> Reserve cost distribution-liable GFACO energy withdrawal volume for an AO in a Reserve Zone. =∑CN   (   RT_ASM_STR_GFA_SELLER_DIST_VOLCN   * PCT_CPN_IN_ZN   )

ASM_STR_DIST_VOLCN <u>Hourly Short-Term Reserve Distribution Volume (MWh); for a CPNode.</u> Hourly ASM Short-Term Reserve cost distribution-liable energy withdrawal volume at the Sink CPNode which includes Export Schedules, except those from EAR Export Schedules and CTS transactions, and excludes eligible GFACO buyer withdrawal volume. =   IF ASM_STR_DIST_EXEMPT = ‘N’

THEN [ MAX ( RT_BLL_MTRCN , 0 )  -  ∑Transactions  ( RT_GFACOBUYER ) + ∑Transactions (IF RT_PHYS_TYPE = ‘CTS’ THEN 0 ELSE RT_PHYSBUYER) ] ELSE 0

*ASM_STR_DIST_VOLAO-ZN <u>Hourly Short-Term Reserve Distribution Volume (MWh); for an AO in a</u> Reserve Zone. Hourly ASM Short-Term Reserve cost distribution-liable non-GFACO energy withdrawal volume for an AO in a Reserve Zone. =∑CN   (   ASM_STR_DIST_VOLCN   *   PCT_CPN_IN_ZN   )

*ASM_STR_GFA_DIST_RATEZN <u>Hourly Short-Term Reserve GFA Distribution Rate ($/MWh); for</u> a Reserve Zone. Hourly ASM Short-Term Reserve procurement cost distribution rate in a Reserve Zone for GFACO energy withdrawal volume.

=∑ CN  [ { ( DA_STR_VOLCN * DA_STR_MCPCN * PCT_CPN_IN_ZN) + ( RT_ASM_STR_CPN * -1  *  PCT_CPN_IN_ZN)  }  /

{ (RT_ASM_STR_GFA_SELLER_DIST_VOLCN *  PCT_CPN_IN_ZN )  + (ASM_STR_DIST_VOLCN *   PCT_CPN_IN_ZN ) } ]

*ASM_STR_DIST_RATEZN <u>Hourly Short-Term Reserve Distribution Rate ($/MWh); for a Reserve</u> Zone. Hourly ASM Short-Term Reserve procurement cost distribution rate in a particular Reserve Zone for non-GFACO energy withdrawal volume.

= ∑CN  [ { ( DA_STR_VOLCN * DA_STR_MCPCN * PCT_CPN_IN_ZN )   + ( RT_ASM_STR_CPN * -1 *   PCT_CPN_IN_ZN )  - (RT_ASM_STR_GFA_SELLER_DIST_VOLCN * PCT_CPN_IN_ZN * ASM_STR_GFA_DIST_RATEZN) }  / (ASM_STR_DIST_VOLCN *   PCT_CPN_IN_ZN)]

### **D.35.3 Charge Type Calculation for RT_ASM_STR_DIST**

*^RT_ASM_STR_DIST_HRAO <u>Hourly Short-Term Reserve Cost Distribution Amount ($); for an AO for</u> all Reserve Zones. The result is rounded to the nearest cent. The hourly values are displayed beneath the Charge Type total in the Line Item section of the statement.

=   ΣAO-ZN   [   (   ASM_STR_DIST_VOLAO-ZN   * ASM_STR_DIST_RATEZN   )   +

(  RT_ASM_STR_GFA_SELLER_DIST_VOLAO-ZN   * ASM_STR_GFA_DIST_RATEZN   )   ]

*RT_ASM_STR_DIST

<u>Daily Short-Term Reserve Cost Distribution Amount ($); for an AO. This</u> is the AO’s daily total share of the cost of Short-Term Reserve in MISO. = ΣH (   RT_ASM_STR_DIST_HR   )

## **D.36 Short-Term Reserve Deployment Failure Charge Amount (RT_ASM_STRDFC)**

The Real-Time Short-Term Reserve Deployment Failure Charge Amount represents the charge incurred by Resources that fail to deploy Off-Line Short-Term Reserves at or above the Economic Minimum Dispatch within the Short-Term Reserve Depeployment Period.

The Real-Time Short-Term Reserve Deployment Failure Charge Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

### **D.36.1 Calculation Inputs for RT_ASM_STRDFC**

*STR_SHORTFALL_MW <u>Short-Term Reserve Deployment Shortfall (MWh); at a Commercial</u> Pricing Node. This volume represents the maximum of the difference between the Resource’s Economic Minimum Dispatch and the Actual Energy Injection of the Resouce at the end of the Short-Term Reserve Deployment Period or zero.

*RT_LMP_EN_INT

<u>Five Minute Real-Time LMP ($/MWh); at a Commercial Pricing Node.</u> The Real-Time Energy and Operating Reserve Market clearing price for Energy at a given Commercial Pricing Node in the Transmission Provider Region, which is equivalent to the marginal cost of serving demand at the Commercial Pricing Node. The Real-Time Locational Margin Price includes the MCC and the MLC.

### **D.36.2 Intermediate Calculations for RT_ASM_STRDFC**

*RT_LMP_STRDP <u>Real-Time LMP for the Deployment Period ($/MWh); for a CP Node.</u> This value represents the average of the Dispatch Interval RT_LMP_EN_INT for those Dispatch Intervals of the Short-Term Reserve Deployment Period. *RT_ASM_STRDFC_CPN <u>Hourly Short-Term Reserve Deployment Failure Charge ($); for a CP</u> Node. = ( MAX ( STR_SHORTFALL_MW * RT_LMP_STRDP, 0 ) )

### **D.36.3 Charge Type Calculation for RT_ASM_STRDFC**

*^RT_ASM_STRDFC_HR <u>Hourly Short-Term Reserve Deployment Failure Charge ($); for an AO.</u> This calculation is performed at Commercial Pricing Nodes where the AO

owns the Resources that incurred the Short-Term Reserve Deployment Shortfall. = ΣCN   (  RT_ASM_STRDFC_CPN ) *RT_ASM_STRDFC <u>Daily Short-Term Reserve Deployment Failure Charge ($); for an AO.</u> = ΣH   (   RT_ASM_STRDFC_HR   )

## **D.37 Real-Time Storage as Transmission Only Asset Amount (RT_SATOA)**

The Real-Time Storage as Transmission Only Asset Amount represents an AO’s charges and credits for energy withdraws and injections in the Real-Time Energy and Operating Reserve Market. This charge type is only applicable to assets registered as SATOA. SATOAs are required to submit actual meter data for settlements.

The Real-Time Storage as Transmission Only Asset Amount, including billing determinants, is displayed on the Real-Time Energy and Operating Reserve Market Settlement Statement.

### **D.37.1 Calculation Inputs for RT_SATOA**

**NXE

<u>Non-Excessive Resource Energy Volume (MWh); at a Commercial</u> Pricing Node. This value represents the energy injected or withdrawn by a SATOA.

**RT_LMP_EN_INT

<u>Five Minute Real-Time LMP ($/MWh); at a Commercial Pricing Node.</u> The Real-Time Energy and Operating Reserve Market price for Energy at a given Commercial Pricing Node.

### **D.37.2 Intermediate Calculations for RT_SATOA**

*RT_SATOA_CPN <u>Hourly Real-Time Storage as Transmission Only Asset Amount ($); for a</u> CPNode

= ∑interval  ( (  NXE * RT_LMP_EN_INT ) / 12 ) * (-1)

### **D.37.3 Charge Type Calculation for RT_SATOA**

*^RT_SATOA_HR <u>Hourly Real-Time Storage as Transmission Only Asset Amount ($); for</u> an AO.

= ΣCN   ( RT_SATOA_CPN )

- *RT_SATOA <u>Daily Real-Time Storage as Transmission Only Asset Amount ($); for an</u> AO. = ΣH   (   RT_SATOA_HR   )

## **E. References**

- BPM-005 Market Settlements

- Energy and Operating Reserve Market Tariff

## **F. Disclaimer**

This dcument is prepared for informational purposes only, to support the application of the provisions of the Tariff and the services provided thereunder. MISO may revise or terminate this document at any time at its discretion without notice. While every effort will be made by MISO to update this document and inform its users of changes as soon as practicable, it is the responsibility of the user to ensure use of the most recent version of this document in conjunction with the Tariff and other applicable documents, including, but not limited to, the applicable NERC Standards. Nothing in this document shall be interpreted to contradict, amend, or supersede the Tariff. MISO is not responsible for any reliance on this document by others, or for any errors or omissions or misleading information contained herein. In the event of a conflict between this document, including any definitions, and either the Tariff, NERC Standards, or NERC Glossary, the Tariff, NERC Standards, or NERC Glossary shall prevail. In the event of a conflict between the Tariff and the NERC Standards, or NERC Glossary, the Tariff shall prevail until or unless the Federal Energy Regulatory Commission (“FERC”) orders otherwise. Any perceived conflicts or questions should be directed to the Legal Department.

## **G. Revision History**

|**Doc Number**|**Description**|**Revised by:**|**Effective Date**|
|---|---|---|---|
|MS-OP-029-r61|Updates to Section  D.14.6.1  as per Docket No.<br>ER26-3755-000|J. Cruz|NOV-11-2026|
|MS-OP-029-r60|Updated DDC_NDL_CAP_ESR_VOL calculation<br>in section D.14.6.1 to include DA_STR_VOL|J. Cruz|SEP-23-2026|
|MS-OP-029-r59|Removed<br>multiple<br>redundant<br>definitions<br>of<br>mathematical functions AVG, ABS, IF, MIN and<br>MAX.   Removed multiple redundant lines<br>regarding the asterisk, double asterisk and caret<br>symbols.|M. Cook|JUL-01-2026|
|MS-OP-029-r58|Updates to Sections D.13.1.4 and D.24 per<br>Docket No. ER26-1521|M. Dawson|JUN-01-2026|
|MS-OP-029-r57|Annual Review Completed|E. Fjellman|JAN-29-2026|

|MS-OP-029-r56|Update<br>made<br>to<br>AO_MKT_SO_PCT<br>and<br>AO_MKT_MDW_PCT to handle zero divisor.<br>Removed RA_EDC_PRMR|M. Cook|SEP-09-2025|
|---|---|---|---|
|MS-OP-029-r55|Update made in Section D.29.2 formula to only<br>account for DRR compensation for when the NXE<br>exceeds their DA Schedule for Injection as per<br>Docket No. ER25-1729-000|J. Cruz|JUL-19-2025|
|MS-OP-029-r54|Updates were made in Sections B.1.2, B.1.3,<br>B.1.4, D.1.2, D.7.1, D.7.2, D.13.8, D.14.6, D.25,<br>D.25.1, D.25.2, D.25.3, D.26, D.29, D.29.1,<br>D.29.2 and D.29.3 as per Docket No. ER25-1729-<br>000|J. Cruz|JUL-19-2025|
|MS-OP-029-r53|Updated the definitions and calculation related to<br>DAMAP and RTORSGP Eligibility Removal Flags<br>under  Sections D.16.1 and D.16.3 respectively.<br>Updated definitions and calculations related to<br>RBDC Opt Out for RT_RAA under sections D.30.1<br>and D.30.2.|J. Cruz<br>N. Buckner|APR-30-2025|
|MS-OP-029-r52|Annual Review Completed|E. Fjellman|JAN-10-2025|
|MS-OP-029-r51|Updates made to include Forced-Off Asset (FOA)<br>settlement/Schedule 54 in the following sections:<br>A.4.1, D.1, D.17, D.25  Effective  JUN-03-2024<br>Updated Section D.16.1 and D.16.3 to include<br>DAMAP and RTORSGP Eligibility Removal Flags|R.Terry<br>M. Dawson|SEP-10-2024<br>Sep-10-2024|
|MS-OP-029-r50|Updated to include changes where<br>RA_HUC_MW will be subtracted from PRMR in<br>the calculations for RA_TOT_NET_BNFT and<br>RA_NET_BNFT_RATE. Changes to D.30.1<br>Calculation Inputs for RT_RAA|N. Buckner|SEP-1-2024|
|MS-OP-029-r49|Annual Review Completed|E. Fjellman|FEB-1-2024|
|MS-OP-029-r48|Updated to include Resource Adequacy<br>Seasonal Auction Changes to: D.30|S. Thompson|JUN-01-2023|
||Updated to include IMM Mitigation changes to:<br>B.12 and D.15|M.Dawson|APR-01-2023|
||Annual Review Completed|E. Fjellman|JUN-01-2023|
|MS-OP-029-r47|Updated Section D.30 to include the new<br>RA_MISC_ADJ bill determinant|D. Moenter|SEP-15-2022|
|MS-OP-029-r46|Updated to include Electric Storage Resources<br>with changes to:  A.4.1, A.5, B.1.1, B.1.4, B.11,<br>B.12, B.12.1, D.10, D.13, D.14, D.14.1, D.14.2.1,<br>D.14.6.1, D.14.6.2, D.15, D.21, D.22, D,23, D.25,<br>D.25.1,  D.25.2, D.26, D.26.1, D.26.2, D.31, and<br>D.31.1 .|M. Dawson|JUN-06-2022|

### MS-OP-029-r61

||Updated to include Storage As Transmission<br>Only Asset (SATOA) with changes to:<br>D.1, D.1.2, and D.25.  New section D.37 added.|||
|---|---|---|---|
|MS-OP-029-r45|Update Section D.14.6 DDC_NDL_CAP_VOL<br>calculation for DA_STR_VOL – this change is<br>effective starting on DEC-07-2021|M. Dawson|FEB-01-2022|
|MS-OP-029-r44|Added / Updated Intermediate Calculations for<br>RT_SCHD_49_DIST in Section D.33.2.  Also<br>updated Exhibit A.4-1.|M. Barber|FEB-01-2022|
|MS-OP-029-r43|Updated RT_SCHD_49_DIST inputs and<br>calculations based on tariff language /<br>methodology change.  Sections D.33.1–D.33.3.|M. Barber|FEB-01-2022|
|MS-OP-029-r42|Update in section D.24.2 to correct sign<br>convention of RT STR determinant|C. Delk|DEC-07-2021|
|MS-OP-029-r41|Updates were made for the new STR product in<br>the following sections:<br>A.3.1, A.3.3, A.4.1, B.12, B.12.2, B.18, B.18.1,<br>B.18.2, B.18.3, D.13, D.13.1.5, D.13.11,<br>D.13.11.1, D.13.11.2, D.14.1, D.14.6.1, D.15,<br>D.15.1, D.15.2, D.16.1, D.16.3, D.24, D.24.1,<br>D.24.2.<br>The following sections were added:<br>Section D.34 Real-Time Short-Term Reserve<br>Amount (RT_ASM_STR)<br>D.35 Short-Term Reserve Cost Distribution<br>Amount (RT_ASM_STR_DIST)<br>D.36 Short-Term Reserve Deployment Failure<br>Charge Amount (RT_ASM_STRDFC)|B. Selear<br>A. DeRose|DEC-07-2021|
|MS-OP-029-r40|Annual Review completed.|E. Fjellman|JAN-29-2021|
|MS-OP-029-r39|Updates to the following charge types for the<br>nomination and allocation process change to<br>infeasible ARRs:<br>FTR_ARR_ARR_TXN<br>FTR_ARR_INF_UPL<br>FTR_ARR_STG2_DIST|B. Selear|JUN-01-2020|
|MS-OP-029-r38|Add new section D.33 RT Schedule 49 Cost<br>Distribution Amount.  Code effective November<br>1, 2019|C. Delk|Feb-14-2020|
|MS-OP-029-r37|Annual Review completed.<br>Updated C.8 Financial Transmission Rights<br>Guarantee Uplift Payment (FTR_GUL) language<br>in 2) since monthly and yearly calculations are<br>performed at the same time.<br>Updated MISO_RT_EC calculation to include all<br>ASM components in D.13.1.4.<br>Updated MISO_RT_CC calculation in D.13.1.4.|E. Fjellman|FEB-01-2020|

||Corrected general misspellings and<br>capitalizations.|||
|---|---|---|---|
|MS-OP-029-r36|<br>Updated D.16 RT_PV_MWP for Uninstructed<br>Deviation to include Performance Factor and<br>Ramp Rate Factor Calculation Inputs<br>Updated D.30 RT_RAA to add Historical Unit<br>Consideration (HUC) effective June 1, 2019<br>Updated D.7 RT_ADMIN to change calculation of<br>pseudo-tie volume per FERC Order ER19-34-<br>002 effective March 1, 2019|E. Fjellman<br>C. Delk|MAY-01-2019|
|MS-OP-029-r35|Annual Review completed.<br>Updated D.12 RT_NASSET_EN for partial hour<br>settlements. (effective Feb 1, 2019)<br>Updated C.1, C.3 and C.5.  Change timing of<br>FTR yearly allocation to occur on each<br>settlement instance. (effective Dec 31, 2019)<br>Updated D.15 for Enhanced Make Whole<br>Payments and Offline Supplemental Reserves.<br>(effective Dec 1, 2018)|E. Fjellman<br>C. Delk<br>C.Delk<br>T. Seybert<br>B. Lipinksi|FEB-01-2019|
|MS-OP-029-r34|Updated for 5 minute settlements|J. Howard<br>R. Terry|JUL-01-2018|
|MS-OP-029-r33|Annual review completed.<br>Updated B.4 DA_ADMIN to remove<br>ADMIN_TXN_CNT and ADMIN_TXN_RATE.<br>Updated B.11.2 DA_RSG_DIST to remove<br>D1_NI_PBK from calculation of AEW.<br>Updated C.1 FTR _HR_ALC to remove<br>CFTR_FL and GEN_OUTAGE. Updated<br>definition of AO_FTR_ADJ_PRF.<br>Updated C.3 FTR_MN_ALC to add<br>MISO_RT_GFACO_RBT_CG to calculation of<br>MISO_CO_CG_EXCESS. Added<br>MISO_FTR_MO_TXN to funding portion of<br>FTR_MN_ALC_FCT.<br>Updated D.1 RT_ASSET_EN to remove<br>D1_NI_PBK. . Updated definition of<br>RT_BLL_MTR.<br>Updated D.14 to remove D1_NI_PBK.|C. Delk|APR-16-2018|

||Updated definition of AEW and GEN_PERF in<br>D.14.2.1<br>Updated definition of AEW in D.14.4.<br>Updated definition of AEW and GEN_PERF in<br>D.14.6.1.<br>Updated D.30 RT_RAA to remove<br>RA_EDC_PEAK, MISO_PEAK_HR, and<br>PRMRao-edc. .|||
|---|---|---|---|
|MS-OP-029-r32|Updated sections D.13 RT_RNU, D.14<br>RT_RSG_DIST1, D.22 RT_ASM_SPIN_DIST<br>and D.23 RT_ASM_SUPP_DIST to exempt<br>Coordinated Transaction Schedules (CTS) per<br>FREC Order in Docket No. ER16-533-000.<br>Effective Date is October 3, 2017.<br>Modifications to the definition and calculation for<br>MISO_EDEDC_REG_UPLIFT in Section D.21<br>RT_ASM_REG_DIST.|C. Delk<br>B. Lipinski|OCT-03-2017|
|MS-OP-029-r31|Updated Section B.11 (DA_RSG_DIST) and<br>D.14 (RT_RSG_DIST1) to account for internally<br>commercially pseudo-tied EP Nodes per FERC<br>Order in Docket No. ER12-678-008. Effective<br>Date is per order,  SEP-1-2012|M. Dawson<br>E. Fjellman|MAR-15-2017|
||Annual review completed.|||
|MS-OP-029-r30|Modifications required to exempt EAR Export<br>Schedules in Sections D.13 (RT_RNU), D.14<br>(RT_RSG_DIST1), D.22 (RT_ASM_SPIN_DIST),<br>D.23 (RT_ASM_SUPP_DIST) and D.29<br>(RT_DRR_UPL) per FERC Order in Docket No.<br>ER16-2580.<br>Modifications to remove GFA Carve Outs from<br>being charged for Schedule 24. Code effective<br>date is October 1, 2016. Updates to sections B.5<br>(DA_SCHD_24_ALC) and D.8<br>(RT_SCHD_24_ALC).|M. Dawson|NOV-12-2016|
|MS-OP-029-r29|Modifications required per FERC Order in Docket<br>No. ER15-685-002.|M. Dawson|JUN-22-2016|
|MS-OP-029-r28|Modifications required per Ramp Capability<br>FERC Order in Docket No. ER14-2156-000:<br>- Added new Section B. 17 (DA_RC_AMT)<br>- Added new Section D. 32 (RT_RC_AMT)<br>- Revisions to B.12 (DA_RSG_MWP), D. 13<br>(RT_RNU), D.15 (RT_RSG_MWP), and D.16<br>(RT_PV_MWP).|A. Alewine|MAY-01-2016|
|MS-OP-029-r27|Annual Review completed. Modifications to<br>section D.14 (RT_RSG_DIST1) per 10/30/2015<br>Section 205 Filing, Docket No. ER16-213-001|M. Dawson|JAN-15-2016|

|MS-OP-029-r26|Modifications to Section B.12 (DA_RSG_MWP)<br>and Section D.15 (RT_RSG_MWP)|A. Alewine|OCT-01-2015|
|---|---|---|---|
||Updated Real Time JOA formula to include Day<br>Ahead activity in section D.13|D. Croy||
|MS-OP-029-r25|Modifications to Section B.12 (DA_RSG_MWP)<br>and Section D.15 (RT_RSG_MWP) per<br>04/28/2015 Section 205 Filing, Docket No. ER15-<br>1571-000.|A. Alewine|JUN-30-2015|
||Modifications to Section D.12 (RT_NASSET_EN)<br>per FERC Order 764|||
|MS-OP-029-r24|Modified Interchange Schedules for EAR unit<br>Bidirectional offer enhancement<br>Added ELMP Settlement Changes<br>Replaced “PSS” with “WebTrans”|P. Wang<br>P. Wang|MAR-01-2015|
||Revisions for Order 719 (Host Load Zone<br>Removal)|L. Hall||
||Annual review completed.|E. Fjellman||
|MS-OP-029-r23|Updated FTR_ARR_INF_UPL to separate uplift<br>for First and Second Planning Areas<br>Updated RT_RSG_ASSET_CR_HR in<br>RT_RSG_MWP section.<br>Updated RT_RAA calculation for 2014-15<br>planning year.|L. Hall<br>J. Howard|JUN-02-2014|
|MS-OP-029-r22|Changes added to Section D.14 to reflect FERC<br>filing “2013-08-07 Docket No. ER13-2124-000”.|M. Dawson|MAR-17-2014|
||Change to the FTR monthly charge type for the<br>multi period monthly auction seasonal<br>transaction|S. Mansouri||
||Added LBA ratio share allocation method to<br>RT_MISC charge type.|S. Mansouri||
|MS-OP-029-r21|Removed the language net DA clearing from<br>RT_RSG_REG_REV, RT_RSG_SPIN_REV, and<br>RT_RSG_SUPP_REV in section D.15<br>(RT_RSG_MWP).<br>Correct DART_ADMIN_RATE to<br>ENERGY_MKT_RATE and update Section B.4<br>(DA_ADMIN) and Section D.7 (RT_ADMIN)|J. Howard<br>R. Terry|DEC-16-2013|
|MS-OP-029-r20|Modification to Section D.15 (RT_RSG_MWP),<br>per 10/16/2013 Section 205 Filing, Docket No.<br>ER-14-106-000.|A. Alewine|OCT-17-2013|

||Added LBA_AEW and AO_LBA_AEW to<br>statements|||
|---|---|---|---|
|MS-OP-029-r19|Updated Section B.11.3 (DA_VLR_RSG_DIST)<br>and Section D.14.3 (VLR_DIST) to exclude<br>charges to Grandfathered Carve-out Load.|M. Dawson|SEP-04-2013|
|MS-OP-029-r18|Added Resource Adequacy Auction Amount|J. Howard|JUN-01-2013|
||Annual Review Completed|B. Selear||
|MS-OP-029-r17|Updated formula and definition for<br>CMC_NDL_VIRT_VOL to comply with pending<br>FERC order.|B. Selear|APR-27-2013|
||Corrected the following determinants in the<br>determinant name table (exhibit A.4.1):<br>•<br>RT_ASM_EXE_DFE_DEP_MIL_HR<br>•<br>RT_ASM_EXE_DFE_DEP_REG_HR|||
|MS-OP-029-r16|Comply with FERC order No. 755 and MISO<br>FERC filing “2012-04-30 Docket No. ER12-1664-<br>000” to modify the following Charge Types for<br>Regulation Mileage payment and related<br>changes:<br>RT_ASM_REG: Add components for Real-Time<br>Additional Regulation Mileage payment, Mileage<br>make-Whole Payment, and Regulation Mileage<br>Shortfall charge;<br>RT_RNU: The credit of Additional Regulation<br>Mileage in RT_ASM_REG, and Failure Mileage<br>Performance Test Charge are allocated though<br>this charge type;<br>RT_ASM_REG_DIST: The funds collected due<br>to Regulation Mileage Shortfall in Charge Type<br>RT_ASM_REG and Mileage Make-Whole<br>Payment are distributed though this charge type;<br>RT_ASM_EXE_DFE_DEP: The failure<br>Regulation Mileage performance charge is<br>distributed through this charge type;<br>Corrected some typos<br>Added asterisk to DRR_ADJ_MTR indicating it<br>will appear on statements<br>Updated Exhibit A.4-1 to reflect VLR<br>determinants appearing on statements|P. Wang<br>B. Selear<br>B. Selear|DEC-17-2012|
||Corrected RT_DRR_ADJ_ASSET_VOL to reflect<br>that EXEDRRis a negative value|R. Terry||

|MS-OP-029-r15|Added Real-Time Demand Response Allocation<br>Uplift Charge Type<br>Removed section D.29, Marginal Forgone Retail<br>Rate Charge<br>Added Section D.29, Demand Response<br>Allocation Uplift Amount<br>New Determinants, Demand Response<br>Reduction Volume (DRR_ADJ_MTR) and Net<br>Benefit Price Threshold for Demand Response<br>(NBPT)<br>Amended sections D1.2, D1.3, D2.2.2, D7.2,<br>D13.1, D13.8, 13.9, D14.2.1, and D14.6.1, for<br>Demand Response Compensation<br>Amended sections D14.2, 14.4, and 14.6 for<br>consistency.|R. Terry|JUN-01-2012|
|---|---|---|---|
|MS-OP-029-r14|Added Mitigated Day-Ahead and Real-Time RSG<br>Make-Whole Payment information and<br>calculation data for Generation Resource Voltage<br>and Local Reliability commitments per<br>12/22/2011 Section 205 Filing ER-12-679-000.<br>These calculation changes will be effective<br>9/1/2012 per the FERC order received on<br>3/30/12 accepting and suspending these<br>revisions for five months.<br>Added Product Substitution flags for both Day-<br>Ahead and Real-Time Markets<br>Corrected MISO_RT_RSG_MWP formula (sign<br>conventions) in sections D.13.5.2 and D.14.6.2|R. Leonard|APR-01-2012|
|MS-OP-029-r13|Corrected MISO_RT_RSG_DIST2 inputs from<br>RT_ASOF_MWP to RT_RSG_ASSET_CR_HR<br>in sections D.13.5.1 and D.13.5.2<br>Removed asterisk from<br>RT_RSG_ASSET_CR_HR in section D.14.1<br>Corrected MISO_RT_RSG_MWP formula in<br>section D.14.3.2|B. Selear|JUN-01-2011|
|MS-OP-029-r12|Corrected HEADROOM calculation in section<br>D.14.3.1<br>Added MRD_FL to section D.16.1|B. Selear|JUN-01-2011|
|MS-OP-029-r11|MISO branding updates<br>Corrected “Transaction Type” to “Schedule Type”<br>for DA_PHYSHVDCand RT_PHYSHVDC<br>determinants|B. Selear|JUN-01-2011|
|MS-OP-029-r10|Updated Headroom definition per FERC Order<br>and CMC_NDL_VIRT_VOL definition.|M. Dawson|JUN-01-2011|
|MS-OP-029-r9|Changed CMC_NDL_VIRT_VOL calculation to<br>be compliant with FERC Order.  Removed 2%<br>cut-off value for CCF per FERC Order.  Added<br>CCF to statements.  Correction to<br>CMC_NDL_DR_VOL.|C. Delk|APR-15-2011|

|MS-OP-029-r8|Updated for RSG Redesign.<br>Added MAX to RT_ASM_CRDFC_HR|L. Hall|APR-01-2011|
|---|---|---|---|
|MS-OP-029-r7<br>|Corrected the AO_STG2_MW determinant for<br>the FTR_ARR_STG2_DIST calculation (section<br>C.12.2)to include a missingMAX function<br>|D. Croy<br>|AUG-30-2010<br>|
|MS-OP-029-r6|Removal of EEEF and inclusion of RSG_XMPT<br>within RT_RSG_DIST1 due to the FERC Order<br>on RSG Exemptions|M. Dawson|AUG-30-2010|
|MS-OP-029-r5|Corrected FTR_MN_ALC calculation input in<br>Section C.3.1 from RT_LMP_CG to<br>DA_LMP_CG Corrected Rate calculation in<br>section D.24.2<br>Updated Section D.29.3 to remove reference of<br>Contingency Reserves|B. Selear<br>J. Howard<br>K. Crespo|SEP-01-2010|
|MS-OP-029-r4|Removed Issue Date column from Revision<br>History per Controlled Documents<br>Updated DA_NASSET_EN and<br>RT_NASSET_EN formulas to include the<br>settlement of HVDC transactions<br>Clarified language for:<br>DA_REG_MCP<br>DA_SPIN_MCP<br>DA_SUPP_MCP<br>RT_REG_MCP<br>RT_SPIN_MCP<br>RT_SUPP_MCP|K. Crespo<br>D. Croy<br>C. Delk|JAN-29-2010|
||Added Section D.29 for Marginal Foregone Retail<br>Rate Charge (RT_MFRRC)|||
|MS-OP-029-r3|Updated RT_ASM_EXE_DFE_DEP_HR formula<br>based on tariff language change.|M. Dawson|OCT-01-2009|
|MS-OP-029-r2|Updated effective dates for *RSG_AWE flag in<br>Section D.14.1|M. Dawson|JUN-01-2009|
|MS-OP-029-r1|Update to correct formulas for<br>FTR_ARR_INF_UPL and FTR_ARR_ARR_TXN<br>when Retail Load Shift Adjustment is applied.<br>Update to clarify DA_ASSET_EN,<br>RT_ASSET_EN, and RT_ASM_NXE<br>Update to remove special provision for settling<br>Counterflow FTRs|R. Terry|JUN-01-2009|
|MS-OP-029|Establish separate Controlled Document instead<br>of BPM Attachment A; Update formulas for ASM|C. Delk|JAN-06-2009|
