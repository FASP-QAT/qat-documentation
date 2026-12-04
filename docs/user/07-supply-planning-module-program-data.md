---
id: supply-planning-module-program-data
title: "2. Program Management"
sidebar_label: "2. Program Management"
sidebar_position: 2
---

# 2. Program Management

A program in QAT is defined by one country, one or more technical area(s), one region (generally, national level, but could be sub-national), and one organization (generally MOH). 

There are two big categories of program data: Background Data (editable by program admins) and Transactional data (the “big 3” – consumption, inventory, shipments - which are editable by program admins and users).

<table style={{ width: '100%', borderCollapse: 'collapse', border: '1px solid #ccc', margin: '20px 0' }}>
  <thead>
    <tr>
      <th style={{ border: 'none', backgroundColor: 'transparent', width: '20%' }}></th>
      <th style={{ border: '1px solid #ccc', padding: '10px', textAlign: 'left', fontWeight: 'bold', width: '25%', backgroundColor: '#eaeaea' }}>Data Category</th>
      <th style={{ border: '1px solid #ccc', padding: '10px', textAlign: 'left', fontWeight: 'bold', width: '55%', backgroundColor: '#eaeaea' }}>Details</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowSpan="3" style={{ border: '1px solid #ccc', padding: '10px', verticalAlign: 'middle', textAlign: 'center', backgroundColor: '#eaeaea', fontWeight: 'normal', color: '#000' }}>
        Background Data
      </td>
      <td style={{ border: '1px solid #ccc', padding: '10px', fontWeight: 'bold', color: '#000' }}>Program Settings</td>
      <td style={{ border: '1px solid #ccc', padding: '10px', color: '#000' }}>Program Manager, Freight %, Lead Times</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ccc', padding: '10px', fontWeight: 'bold', color: '#000' }}>Product Info</td>
      <td style={{ border: '1px solid #ccc', padding: '10px', color: '#000' }}>Planning units – min, reorder interval, alternate reporting units</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ccc', padding: '10px', fontWeight: 'bold', color: '#000' }}>Budget</td>
      <td style={{ border: '1px solid #ccc', padding: '10px', color: '#000' }}>Funding source, amounts, beginning and ending dates, etc.</td>
    </tr>
    <tr>
      <td rowSpan="3" style={{ border: '1px solid #ccc', padding: '10px', verticalAlign: 'middle', textAlign: 'center', backgroundColor: '#eaeaea', fontWeight: 'normal', color: '#000' }}>
        Transactional Data<br/>(“Big 3”)<br/>for each product
      </td>
      <td style={{ border: '1px solid #ccc', padding: '10px', fontWeight: 'bold', color: '#000' }}>Consumption</td>
      <td style={{ border: '1px solid #ccc', padding: '10px', color: '#000' }}>
        Forecasted consumption<br/>
        And actual consumption, as it becomes available
      </td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ccc', padding: '10px', fontWeight: 'bold', color: '#000' }}>Stock</td>
      <td style={{ border: '1px solid #ccc', padding: '10px', color: '#000' }}>Inventory counts & Adjustments</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ccc', padding: '10px', fontWeight: 'bold', color: '#000' }}>Shipments</td>
      <td style={{ border: '1px solid #ccc', padding: '10px', color: '#000' }}>
        Quantities, receive date, status, procurement agent, funder & associated budget<br/>
        (if available) batch #s & expiry dates
      </td>
    </tr>
  </tbody>
</table>

*Table: Program level data*


## A. Alternate Reporting Units

An alternate reporting unit (ARU) is the product and unit that the country’s data (consumption, inventory & adjustments) is reported in and it could have the same description as the planning unit, forecasting unit, procurement unit, or in an altogether different packaging description. The ARU is defined within a particular country and requires entering a conversion factor from the ARU to the planning unit it is associated with (could be 1). **Application, Realm, and Program Admins** can add/edit ARU for a country and program. Alternate reporting units are useful when:
1. Data sources report data in different units (e.g. pieces vs packs)
2. There’s another common name in country (e.g. brand name)

**To see the list of all alternate reporting units in one country:**
1. Select “Program Management” and then “Alternate Reporting Unit”.
2. Select the program from the dropdown.

**To add alternate reporting units to a country:**
1. Select “Program Management” and then “Alternate Reporting Unit”.
2. Select the program from the dropdown.
3. Click on the “Add Row” button at the bottom right corner of the screen, or right-click on any row to add another.
4. Enter the details in the newly created row and click on “Submit”.<br/>
   <ol style={{ listStyleType: 'lower-alpha' }}>
       <li>**Note**: the conversion factor can be ‘divide’ or ‘multiply’.</li>
   </ol>
<div style={{textAlign: 'center'}}>

![ARUs](/img/media/image118.png)

*Figure: ARUs*

</div>

**Note:** for each planning unit added to a program, QAT will automatically create an Alternate Reporting Unit with a 1:1 conversion factor. QAT will use the Planning Unit description as the Alternate Reporting Unit description.


## B. Program Settings

Program managers in QAT can define their general program parameters, by selecting from a list of dropdowns that contain realm-level master data for each the fields. These general parameters for the supply planning module include program name, program manager, default freight percentages for air, sea, & road freight, lead times by shipment status, and notes. General parameters for the forecasting module include program name, program manager, and notes. **Program users** will be able to list/view all the programs they have access to, while only **Program Admins** are able to update any of the program’s general parameters.

Update program information:
1. Click on "Program Management" and then select "Program Settings"
2. Click on the program that needs to be updated<br/>
    <ol style={{ listStyleType: 'lower-alpha' }}>
        <li>Program Admins can add/remove procurement agents and funding sources that already exist<br/>in QAT to their program. This will in turn, add/remove the procurement agents to the<br/>dropdown fields in the [Shipment Data entry](#b3-shipment-data) screens. If a user would like to add a<br/>procurement agent to their program that does not exist in QAT, they can take out a ticket<br/>with the [QAT HelpDesk](./05-getting-started.md#i-qat-helpdesk-and-tickets) system.</li>
    </ol>

<div style={{textAlign: 'center'}}>

![Update Program Info - Supply Planning Module](/img/media/image113.png)

*Figure: Program Settings*

</div>

3. Program admins can scroll down to see a list of users who have access to their program. Program admins are encouraged to review this list regularly to ensure those all those users who are listed have a business purpose to view, edit or manage that supply plan.
4. Update fields as desired, and click “Submit”

**Note:** QAT only allows Realm-level Admin or App-level Admins to update the fields which are in gray in the Program Settings screen. If a user requires these fields to be updated, they can take out a ticket with the [QAT HelpDesk](./05-getting-started.md#i-qat-helpdesk-and-tickets) system.


## C. Planning Unit Settings

The planning unit is the product used in QAT as the basis for planning procurements, and displaying consumption, shipments, inventory, and adjustments. A planning unit name is usually inclusive of a full description up to the primary packaging; thus, its nomenclature closely follows the pack size in which dispensing happens, i.e., one bottle of 30 tablets, blister of 10x10 capsules, etc.

The QAT planning unit catalog is considered realm-level master data, meaning any additions / edits / subtractions from that catalog are managed at the realm-level and apply to all programs within that realm.

Every program must have at least one planning unit that **Program Admins** can select from the realm-level catalog to add to their programs or deactivate from their programs. **Program Admins** can also update any parameter related to a particular planning unit, including the reorder frequency, minimum months of stock, average monthly consumption calculation, local procurement agent lead time, shelf life, and price. Planning units can be deactivated from the program if no longer in use, allowing the program admins to keep all the legacy data. If the planning unit does not exist in the QAT catalog, please raise a ticket through the QAT Helpdesk so that it can be created for the entire realm. See more on ticketing in section [QAT Helpdesk and Tickets](./05-getting-started.md#i-qat-helpdesk-and-tickets).

<div style={{textAlign: 'center'}}>

![Parameters to update per planning unit](/img/media/image115.png)

*Figure: Parameters to update per planning unit*

</div>

**Planning Unit Parameters:**
- **Conversion Factor (FU:PU):** A non-editable field providing information on the conversion factor between the chosen PU and its associated FU
- **Plan By:** choose between “MOS” for those planning units that are consumed in large quantities or “Quantity” for those planning units that are consumed in low quantities, or for emergency purposes with high expiries
- **Reorder Interval (in months):** the number of months between shipments. Reorder interval + Min MOS = Max MOS
- **Min Months of Stock (MOS):** the minimum amount of inventory, in months, that should be available on-hand to meet demand and avoid stockouts
- **Min Quantity:** the minimum quantity of inventory that is determined to be needed on-hand
- **Average Monthly Consumption (AMC) calculation:** which is the average quantity a product is used over a selected period of time, will take an average of the program admin-entered values for “Months in future (including current month)” and “Months in past”
- **Local Procurement Lead Time:** the entire lead time (‘planned to received’), in months, for locally procured planning units. Ideally in local procurement, the lead time would be much shorter than that for international.
- **Distribution Lead Time:** Number of months between shipment receipt and the product to be distributed down to the lowest level. Used for suggested shipments ahead of understock.
- **Shelf Life:** number of months from shipment receipt (status = received) until expiry. This is an average number of months for the planning unit – for entering exact batch data, including expiry dates see [Supply Planning: Project Expired Stock and Batch Information](./08-supply-planning-module-supply-planning.md#e-supply-planning-project-expired-stock-and-batch-information)
- **Forecast Error Threshold (%):** a value used in the Forecast Error (Monthly) and Forecast Error (by PU) consumption reports as a demarcation of whether a forecast error is deemed too high
- **Catalog Price:** average price of a single planning unit, which will be used in calculating shipment costs. Price per program and procurement agent can be more granularly updated in Program/Procurement Agent-specific Information or specific shipment prices can be updated in the Shipment data entry screen.
- **Notes:** a free text field to add relevant planning unit information (i.e. phasing-in/out timelines, if the planning unit is central/national-level data, etc.). These notes are available for viewing in the Supply Plan report, Supply Plan Version & Review Supply Planning screen, Supply Planning screen, & Scenario Planning screen.

**Update planning units within a program:**
1. Ensure that you are working in ‘online’ mode. Select “Program Management” and then “Planning Unit Settings”
2. Select the program to display the planning units currently managed<br/>
    <ol style={{ listStyleType: 'lower-alpha' }}>
        <li>If intending to update or reactivate a deactivated planning unit, choose “Inactive” from the planning unit Status dropdown</li>
    </ol>
3. Double-click on the cell (parameter) that needs updating
4. Click “Submit” to save the changes

**Add planning units to a program:**
1. Ensure that you are working in ‘online’ mode. Select “Program Management” and then “Update Planning Units”.
2. Select the program to display the planning units currently managed
3. Click on the blue “Add Row” button on the bottom right of the screen and a new row will appear at the top of the table.<br/>
    <ol style={{ listStyleType: 'lower-alpha' }}>
        <li>Alternatively, right-click on any row in the table and select “Insert new row before” or “Insert new row after”.</li>
    </ol>
4. Begin by typing the first three letters of the desired planning unit to be added
5. Complete all the cells (parameters) in that row
6. Click “Submit” to save the changes

**Note:** If a required planning unit is not available in the dropdown, and thus on the QAT catalog, please<br/>raise a ticket through the QAT Helpdesk so that it can be created for the entire realm. See more on<br/>ticketing in section <a href="./05-getting-started.md#i-qat-helpdesk-and-tickets">QAT Helpdesk and Tickets</a>.


## D. Program/Procurement Agent Settings

QAT users can manage specific details (freight costs, lead times, unit costs) for procurement agents and planning units within a supply plan. For example, a user may want to enter the UNDP price for malaria rapid diagnostic tests (mRDT) in the program FASPonia-Malaria. Users also have the ability to designate freight percentages, lead times (including local lead times), and unit prices for specific planning units, procurement agents, or a combination of the two.

**Features and Rules:**
- **Program + Procurement Agent Combination:** If creating a program and procurement agent combination, the price column will become non-editable if the planning unit is set to ‘All’ since the price already exists in a different screen.
- **Freight Costs, Lead Times, and Unit Prices:** At least one of these columns must have a numeric value when adding or editing rows.
- **Mandatory Fields:** Only the first three columns (Program, Planning Unit, and Procurement Agent) are required to add a row.
- **Constraints:**
  - Only one row is allowed per program/planning unit/procurement agent combination.
  - If a procurement agent row includes 'All' planning units, the unit price column will be non-editable.

**Usage in Supply Planning Module:**
These program/procurement agent/planning unit-specific details will impact the supply planning module as follows:
- **Freight Percentages:** Prioritized by program/procurement agent settings and then program-wide settings.
- **Lead Times:** Prioritized by program/procurement agent settings, then realm procurement agent settings, and finally program-wide settings.
- **Unit Prices:** Prioritized by program/procurement agent settings, then realm procurement agent settings, and finally program-wide settings.

**Steps to Add or Edit Program/Procurement Agent-specific info:**
1. From the menu, select “Program Management” and then “Program/Procurement Agent Settings”.
2. Select the program from the dropdown in the top left of the screen.
3. Add row by clicking the "Add Row" button at the bottom right of the screen or by right clicking on the table and choosing "Add Row". Fill in the required fields for each planning unit-procurement agent combination. A few reminders from above:<br/>
   <ol style={{ listStyleType: 'lower-alpha' }}>
       <li>If creating a program and procurement agent combination, the price column will become non-editable if the planning unit is set to ‘All’ since the price already exists in a different screen.</li>
       <li>At least one of these columns must have a numeric value when adding or editing rows.</li>
       <li>Only the first three columns (Program, Planning Unit, and Procurement Agent) are required to add a row.</li>
       <li>Only one row is allowed per program/planning unit/procurement agent combination.</li>
   </ol>

<div style={{textAlign: 'center'}}>

![Adding Program/Procurement Agent Info for a planning unit](/img/media/image117.png)

*Figure: Adding Program/Procurement Agent Settings for a planning unit*

</div>

7. Click “Submit” to save the changes.
8. Click on Master Data Sync after making changes (applies to any item under Program Management).


## E. Lead Times

QAT uses six shipment statuses to track the progression of a shipment from planning to product receipt. Each of those steps in the shipment lifecycle has an associated lead time that is used to estimate when the next action should happen at each step. Lead times are expressed in months and can be partial months or even zero. The priority order for lead times settings is as follows: **Local Procurements** take the highest priority, followed by **Program/Procurement Agent** settings then **Realm Procurement Agent** settings, and then **Program-wide** settings.

<div style={{textAlign: 'center'}}>

<div style={{textAlign: 'center', overflowX: 'auto', margin: '20px 0'}}>
<svg viewBox="0 0 760 80" style={{ minWidth: '600px', width: '100%', maxWidth: '800px', height: 'auto' }}>
  <g transform="translate(10, 10)">
    <g transform="translate(0, 0)">
      <polygon points="0,0 100,0 120,30 100,60 0,60" fill="#fff" stroke="#5b9bd5" strokeWidth="2.5" />
      <polygon points="3,3 98,3 115,30 98,57 3,57" fill="none" stroke="#5b9bd5" strokeWidth="1.5" />
      <text x="55" y="30" fontFamily="system-ui, sans-serif" fontSize="14px" fontWeight="bold" textAnchor="middle" dominantBaseline="central" fill="#000">Planned</text>
    </g>
    <g transform="translate(125, 0)">
      <polygon points="0,0 100,0 120,30 100,60 0,60 20,30" fill="#fff" stroke="#5b9bd5" strokeWidth="2.5" />
      <polygon points="6,3 98,3 115,30 98,57 6,57 23,30" fill="none" stroke="#5b9bd5" strokeWidth="1.5" />
      <text x="65" y="30" fontFamily="system-ui, sans-serif" fontSize="14px" fontWeight="bold" textAnchor="middle" dominantBaseline="central" fill="#000">Submitted</text>
    </g>
    <g transform="translate(250, 0)">
      <polygon points="0,0 100,0 120,30 100,60 0,60 20,30" fill="#fff" stroke="#5b9bd5" strokeWidth="2.5" />
      <polygon points="6,3 98,3 115,30 98,57 6,57 23,30" fill="none" stroke="#5b9bd5" strokeWidth="1.5" />
      <text x="65" y="30" fontFamily="system-ui, sans-serif" fontSize="14px" fontWeight="bold" textAnchor="middle" dominantBaseline="central" fill="#000">Approved</text>
    </g>
    <g transform="translate(375, 0)">
      <polygon points="0,0 100,0 120,30 100,60 0,60 20,30" fill="#fff" stroke="#5b9bd5" strokeWidth="2.5" />
      <polygon points="6,3 98,3 115,30 98,57 6,57 23,30" fill="none" stroke="#5b9bd5" strokeWidth="1.5" />
      <text x="65" y="30" fontFamily="system-ui, sans-serif" fontSize="14px" fontWeight="bold" textAnchor="middle" dominantBaseline="central" fill="#000">Shipped</text>
    </g>
    <g transform="translate(500, 0)">
      <polygon points="0,0 100,0 120,30 100,60 0,60 20,30" fill="#fff" stroke="#5b9bd5" strokeWidth="2.5" />
      <polygon points="6,3 98,3 115,30 98,57 6,57 23,30" fill="none" stroke="#5b9bd5" strokeWidth="1.5" />
      <text x="65" y="30" fontFamily="system-ui, sans-serif" fontSize="14px" fontWeight="bold" textAnchor="middle" dominantBaseline="central" fill="#000">Arrived</text>
    </g>
    <g transform="translate(625, 0)">
      <polygon points="0,0 100,0 120,30 100,60 0,60 20,30" fill="#fff" stroke="#5b9bd5" strokeWidth="2.5" />
      <polygon points="6,3 98,3 115,30 98,57 6,57 23,30" fill="none" stroke="#5b9bd5" strokeWidth="1.5" />
      <text x="65" y="30" fontFamily="system-ui, sans-serif" fontSize="14px" fontWeight="bold" textAnchor="middle" dominantBaseline="central" fill="#000">Received</text>
    </g>
  </g>
</svg>
</div>

*Figure: QAT shipment statuses*

</div>

Basic lead time logic definitions are provided below:

| Lead time (from – to) | Definition |
| :--- | :--- |
| **Planned to Submitted** | Number of months from identifying procurement need to placing an order with a procurement agent |
| **Submitted to Approved** | Number of months between order placement and approval of order. This lead time can be defined for each procurement agent.|
| **Approved to Shipped** | Number of months between order approval and dispatch from the procurement agent/supplier. This lead time can be defined for each procurement agent.|
| **Shipped to Arrived by Air** | Transit time via air between order dispatch until arrival at port of entry -in number of months.|
| **Shipped to Arrived by Sea** | Transit time via ocean between order dispatch via air until arrival at port of entry -in number of months.|
| **Shipped to Arrived by Road** | Transit time via road between order dispatch via road until arrival at requested point of delivery –in number of months.|
| **Arrived to Received** | Number of months from arrival at port of entry until reception into the warehouse. |

*Table: Lead times by shipment stage - definitions*

**Priority Order for Lead Time Settings**

The priority order for lead time configurations is as follows:
1. **Local Procurements:** These have the highest priority. If the "Local" checkbox is selected in the 'Shipment Data Entry' screen, local procurement lead times are used, first with the Program/Procurement Agent Local lead times, then the Program-wide Local lead times.
2. **Program/Procurement Agent Settings:** These lead times are defined by planning unit and procurement agent. They can be configured in the ‘Program/Procurement Agent Settings’ screen.
3. **Realm Procurement Agent Settings:** These are used if no lead time is defined at the Program/Procurement Agent Settings level. Additionally, the applicable lead time is based on the procurement agent selected in the 'Shipment Data Entry' screen. These settings can only be updated by a Realm Admin.
4. **Program-wide Settings:** These are used when no lead time is defined at the Program/Procurement Agent Setting or Realm Procurement Agent level. These lead times can be configured in the ‘Program Settings’ and ‘Planning Units Settings’ screens.

![Lead Time Precedence](/img/media/image413.png)

_Figure: Lead Time Precedence_

**Enter/update the Local lead times:**
1. Go to “Program Management” and then click on “Planning Unit Settings” (see [Planning Units Settings](#a2-planning-units))
2. Select the program from the dropdown on the top left.
3. Enter the default program lead time for local procurement.
4. Click “Submit” to save the changes.

![Local Procurement Lead Times](/img/media/image119.png)

_Figure: Planning Unit Settings - Local Procurement Lead Time_

OR
1. Go to “Program Management” and then click on "Program/Procurement Agent Settings"
2. Select the program from the dropdown on the top left.
3. Enter the default program lead time for local procurement by planning unit and procurement agent.
4. Click “Submit” to save the changes.

![Local Procurement Lead Times2](/img/media/image414.png)

_Figure: Program/Procurement Agent Settings - Local Procurement Lead Time_

**Enter/update the Program/Procurement Agent Setting lead times**
1. Go to “Program Management” and then click on "Program/Procurement Agent Settings"
2. Select the program from the dropdown on the top left.
3. Enter the default program lead times by planning unit and procurement agent.
4. Click “Submit” to save the changes.
5. For more information, refer to [Program/Procurement Agent Settings](#a3-programprocurement-agent-specific-information).

![Program/Procurement Lead Times](/img/media/image415.png)

_Figure: Program/Procurement Agent Settings - Lead Times_

**Enter/update the program-wide level lead times:**
1. Go to “Program Management” and then click on “Program Settings” (see [Program Settings](#a1-program-information)).
2. Scroll down to the second half of the page where all the lead time fields are.
3. Enter the default program lead times per step.
4. Click “Update” to save the changes.

![Program-wide Lead Times](/img/media/image416.png)

_Figure: Planning Unit Settings - Program-wide Lead Times_



## F. Budget

<div style={{float: 'right', marginLeft: '15px', width: '250px'}}>

![Budget sidebar](/img/media/image120.png)

</div>

A budget represents an amount (estimated or actual) of capital for a set period that is to be spent on buying commodities for the program.

Go to “Program Management” and then “Budget” to view a list of all budgets for your program(s).

A budget can be tagged to one program or multiple programs. For example, if FSP-Lab-A has budget x, FSP-Lab-B can also link its program to budget x. If a program is delinked from a budget, the user will be forced to un-tag all shipments from that budget before uploading the version to the server. Any program admin that has access to a program can edit a budget that is associated with the program; however, he/she will only be able to add/remove programs that they have access to.

To add or remove programs from a budget, click into the budget and then select or de-select from the first dropdown.

<div style={{textAlign: 'center', clear: 'both'}}>

![Multiple Program](/img/media/image121.png)

Figure: Adding Multiple Programs to a Single Budget

</div>

If a budget is highlighted in red, it indicates that the budget has either passed the ‘End Date’ and/or the ‘Used Amount’ has exceeded the ‘Budget Amount’.

**Add a Budget**
1. In the “Budget” screen, go to the top right corner and click on the blue “+” icon. ![icon](/img/media/image122.png)
2. A new screen titled “Add Budget” will appear.
3. Enter the required details.
4. Click the “Submit” button.<br/>
   <ol style={{ listStyleType: 'lower-alpha' }}>
       <li>**Note:** <em>A Program cannot have multiple budgets with the same Funding Source and Budget Display Name. An error message will pop up if this is the case.</em></li>

   </ol>
**Update a Budget**
1. Go to the Budget screen.
2. Left click on the budget that you want to update.
3. A new screen will appear titled “Update Budget”
4. Update the details of the selected budget as appropriate.
5. Click “Update” to save the changes.

<div style={{textAlign: 'center'}}>

![Budget Screen](/img/media/image123.png)

Figure: Budget Screen

</div>

<br/>

<div style={{textAlign: 'center'}}>

![Update Budget](/img/media/image124.png)

Figure: Update Budget Screen

</div>


## G. Supply Plan Version & Review

- <u>Who?</u> This function is available for **Application/Realm/Program Admins, Program Users, Supply Plan Reviewers, and Supply Plan Viewers**
- <u>When?</u> The user must be online. Supply Plan Reviewers will receive an email from QAT whenever a supply plan is uploaded as final (i.e. ready for review).
- <u>Why?</u> This function allows users to **review the supply plan review status of supply plans.**
  - **Supply planners** (program admins & users) can check on the status of their review
  - **Supply plan reviewers** can view the review queue
  - **Supply Plan viewers** can check on the status of supply plan reviews
- <u>How?</u>
  1. Go to “Program Management” > “Supply Plan Version and Review” and the below screen will be displayed. Select the Report Period, Country, Program, Version Type, and Status. In this table, users can see the status of all supply plans and any version comments. Users can also use the search, filter and sort options (see [Navigation and Menu Bar](05-getting-started.md#j-navigation-and-menu-bar)) to find specific programs.

<div style={{textAlign: 'center'}}>

![Supply Plan Versions and Review](/img/media/image106.png)

_Supply Plan Versions and Review_

</div>

2. Click any row in the table to open the details for that supply plan.
   _**For Supply Plan Reviewers ONLY –**_

<ol style={{ listStyleType: 'lower-alpha', paddingLeft: '20px' }}>
<li>Use the first tab “Supply Planning” to review the stock status and data elements of any given planning unit</li>
<li>
       Use the second tab “QAT Problem List” to review any issues within the supply plan.

<ol style={{ listStyleType: 'lower-roman', paddingLeft: '20px' }}>
<li>Use the “Reviewed” column and check the checkbox in each row as you review them. All issues other than “in compliance” or “resolved” must be checked as “reviewed” in order for you to approve or reject the plan.</li>
<li>Use the “Enter Reviewer Notes” column to note any feedback for the supply planner.</li>
<li>Update the “Problem Status” as needed – Leave issues as “Addressed” if you want the supply planner to review them again in the next review cycle (the issue will become “open” in the next version). Mark issues as “Resolved” if they don’t need to be reviewed again even in future review cycles. Mark issues as “Open” if you want to communicate to the reviewer that they need to update their comments.</li>
<li>
           If there is a problem that should be addressed by the supply planner, but is not automatically flagged by the QAT Problem List, the reviewer can add a manual problem by clicking the “+” symbol <img src="/img/media/image103.png" alt="plus symbol" style={{ verticalAlign: 'middle' }} /> in the top right of the screen.

<ol style={{ listStyleType: 'decimal', paddingLeft: '20px' }}>
<li>Manual problems must have an associated planning unit, criticality, description, and suggestion. These problems will be added as a separate row in the QAT Problem List for supply planners to address.</li>
</ol>
</li>
</ol>
</li>
<li>
After reviewing, change the status of the Supply Plan to Approved or Needs Revision, provide notes (mandatory), and click "Update"
<ol style={{ listStyleType: 'lower-roman', paddingLeft: '20px' }}>
<li>
Utilize the Version Notes History to view overall notes on the supply plan through time.

<div style={{textAlign: 'center'}}>

![View Notes History Button](/img/media/image107.png)

_View Notes History Button_

</div>

<div style={{textAlign: 'center'}}>

![Version Notes History Example](/img/media/image108.png)

_Version Notes History Example_

</div>
</li>
<li>
<b>Note:</b> There is an additional status for “No Review Needed” that can be used when a duplicate supply plan is uploaded or a supply plan is uploaded outside of the submission period window.

<div style={{textAlign: 'center'}}>

![Supply Plan Version and Review (second screen)](/img/media/image109.png)

_Supply Plan Version and Review (second screen)_

</div>
</li>
</ol>
</li>
</ol>

3. The user that submitted the supply plan for review will be notified by email when their submission is either Approved, Needs Revision, No Review Needed. Rules for supply plan review email notifications are as follows:
<ol style={{ listStyleType: 'lower-alpha', paddingLeft: '20px' }}>
<li>
Notification of <b>Uploaded</b> final supply plan
<ol style={{ listStyleType: 'lower-roman', paddingLeft: '20px' }}>
<li>Sent to: All supply plan reviewers with access to that program.</li>
<li>Cc'd: User who uploaded the version</li>
<li>Bcc'd: All program admins with access to that program.</li>
</ol>
</li>
<li>
Notification of <b>Needs Revision</b> supply plan:
<ol style={{ listStyleType: 'lower-roman', paddingLeft: '20px' }}>
<li>Sent to: The user who uploaded the supply plan.</li>
<li>Cc'd: Reviewer who requested revisions to the version</li>
<li>Bcc'd: All reviewers with access to that program as well as admins with access to that program.</li>
</ol>
</li>
<li>
Notification of <b>Approved</b> supply plan:
<ol style={{ listStyleType: 'lower-roman', paddingLeft: '20px' }}>
<li>Sent to: The user who uploaded the plan.</li>
<li>Cc'd: All users who have access to that program except for app admins and reports viewer.</li>
</ol>
</li>
<li>
Notification of <b>No Review Needed</b> supply plan:
<ol style={{ listStyleType: 'lower-roman', paddingLeft: '20px' }}>
<li>Sent to: The user who uploaded the plan</li>
<li>Cc'd: The supply plan reviewer</li>
</ol>
</li>
</ol>

