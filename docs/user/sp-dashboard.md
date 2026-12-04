---
id: sp-dashboard
title: "1. Dashboard"
sidebar_label: "1. Dashboard"
sidebar_position: 1
---

# 1. Dashboard

The supply planning dashboard provides a comprehensive interface with enhanced visualizations and analytics. It is structured into three main sections: Ticker, Overview, Program Spotlight.

![Dashboard](/img/media/image77.png)

_Supply Planning Dashboard_

1. **Ticker** – This section displays key information through three automatically scrolling tiles.
To manually navigate the tiles, click the dots at the bottom of the tiles. Each tile links to relevant screens. Click on the tile name to be directed to that screen (if you lack access, an appropriate message will display). For example, clicking on the ‘ERP linking’ tile will take you to the ERP Linking screen.
    - **Realm:** Provides global metrics, such as the number of countries, users, supply plan-
   ning programs, and forecasting programs.
    - **My Access:** Highlights the supply plans you have access to, including downloaded supply plans.
    - **ERP Linking:** Displays number of linked shipments by realm and downloaded programs.

![Dashboard Ticker](/img/media/image78.png)

_Dashboard Ticker_

2. **Overview** – This table offers a high-level summary of one or more programs based on your access.

![Overview Section](/img/media/image79.png)

_Overview Section_

  **Selecting Programs:**
  - Programs can be server-based or downloaded but not both
  - Multi-select available for programs
  - Offline mode limits selection to downloaded programs only, with the checkbox for server programs greyed out
  - For server programs, some columns/features (e.g., action column and QPL links) are not displayed
  - *Note: downloaded and server versions may display different data, if items have be updated on the local version and not uploaded, or if the QPL has been recalculated based on today's date.*
  
  **Features of the Overview Table**
  Each column is designed to present actionable data:
  - **Tooltips:** Hover over tool tip icon in each column for further details
  - **Sorting:** Programs are sorted alphabetically, with an asterisk indicating final and approved versions.
  - **Links and Icons:**
      - The 'Action' column allows users to delete out a local program as well as click on the cloud icons to be re-directed to the upload or download screens. The cloud icon will appear in red if that downloaded version is outdated. The 'Action' column does not appear on the overview table for server programs.
      - Clicking on the number in the 'Open QAT Problems' column will direct the user to the QAT Problem List (QPL) for that program. This does not appear for server programs.
      - Clicking on the status in the 'Review Status' column will direct the user to the Supply Plan Version & Review screen while clicking on the notebook icon in the same cell will open up the notes history for that program.

![Version Notes](/img/media/image80.png)

_Version Notes_

3. **Program Spotlight** – This section provides detailed insights into a single program’s key metrics. Make sure to utilize tooltips and embedded links for efficient navigation and data exploration. All 5 sections have a tool tip next to the header and each header is linked to a QAT screen that you can access by clicking on the header.

  **Selecting a program:**
  - Supports server or downloaded programs (single select only)
  - Server programs default to the latest version (draft or final)
  - Offline mode limits selection to downloaded programs.
  
  **Report Period:**
  - Only affects the Shipments, Forecast Error, and Expiries sections. The Overall Supply Plan Score and Data Quality section are based on the QPL calculations and the Stock Status section is always 18 months into the future (including current month)
  - **Server programs:** Defaults to 6 months past and 18 months future (editable)
  - **Downloaded programs:** Defaults to 6 months past and 18 months future (non-editable on the dashboard). Admins can set custom defaults by program via the Update Program Info screen.

![Dashboard Default Report Period](/img/media/image81.png)

_Dashboard Default Report Period in Program Settings_

  **Spotlight Metrics**
  
  **Overall Supply Plan Score**
  - The large dial displays the Overall Supply Plan Score for a specific program. The Overall Supply Plan Score is an average of the Quality Score and the Stock Status Score. In general, higher scores indicate stronger supply plan performance. For more information on how scores are calculated, see the Supply Plan Scorecard Report.
  
  **Stock Status:**
  - Bar graph displays the percentage of months in the report period by stock category. Can hover over graph for detailed breakdowns.
  - Visual customization: Can hide legend elements or copy/paste graph.
  - The accompanying table shows stockout details per planning unit (PU).
  - Displays the Stock Status Score, which is based on the number of months (18 months in future) each planning unit is stocked‑to‑plan.

![Stock Status Section](/img/media/image82.png)

_Stock Status Section_

  **Data Quality:**
  - Reflects QAT problem List metrics, independent of the report period.
  - Updates dynamically with changes made in QPL if user has refreshed the QPL. Otherwise, user can click the refresh icon next to the Data Quality header to refresh the data displayed.
  - Diplays the Data Quality Score, which is an average of the percentage the supply plan is in-compliance according to the four data quality dials.
  - Dials for:
    - Forecasted consumption: Counts the number of PUs that have at least one month of missing forecasted consumption in the next 18 months.
    - Actual Inventory: Counts the number of PUs that have no recent actual inventory data in the last 3 months.
    - Actual Consumption: Counts the number of PUs that either have no actual consumption data in the last 3 months or a gap in actual consumption data in the last 6 months.
    - Shipments: Counts the number of PUs that have shipments with receive dates in the past, or shipments that should have been "submitted" based on program lead times.

![Data Quality Section](/img/media/image85.png)

_Data Quality Section_

  **Forecast Error (Server Versions Only):**
  - Average percentage error calculated for the report period.
  - Errors above a set threshold (default 50%) are highlighted in red. Admins can adjust thresholds per PU and program in the 'Update Planning Units' screen.
  - Missing data displays a caution icon with an explanatory note.

![Forecast Error Section](/img/media/image83.png)

_Forecast Error Section_

  **Shipments:**
  - Pie chart of shipments by funding source, procurement agent, or status using the dropdown to designate which one.
  - Hover over pie chart for cost breakdowns. The cost breakdown is using the total value of shipments in that report period as the denominator.
  - The accompanying table shows the # of shipments with funding TBD in the report period.

![Shipment Section](/img/media/image84.png)

_Shipment Section_

  **Expiries:**
  - Displays expiries within the report period, including quantity and total cost
  - Total expiry value across all planning units for the selected program appear at the top right of the section.

![Expiries Section](/img/media/image86.png)

_Expiries Section_
