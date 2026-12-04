---
id: versions-upload
title: "4. Upload"
sidebar_label: "4. Upload"
sidebar_position: 4
---

# 4. Upload


- <u>Who?</u>
  - **Supply Planning:** Application/Realm/Program Admins, and Program Users. Not available or needed for Report Viewers
  - **Forecasting:** Application/Realm/Program Admins and Program Users. Not available or needed for Forecast Viewers
- <u>Why?</u>
  - **Uploading as draft:**
    - **Supply Plans/Forecasts:** Share the local version of program data with the server and other users (uploading as draft)
  - **Uploading as final:**
    - **Supply Planning:** Indicate to all users that the supply plan has been fully updated, and also to initiate the supply plan review process
    - **Forecasting:** Allow final forecasts to be importable into the supply plan
- <u>What happens when a user uploads a program?</u> When the user uploads a Program, it becomes the latest version on the server and is available for all other users to download or view
  - Note that if a truncated version of the supply plan program was downloaded (e.g. v10), when the user uploads their local version (becoming v11), the new version on the server will contain all the data, not just the subset the user worked with.
- <u>When?</u> The user must be online to upload a program

**Supply Plan Module** - How to Upload a Program:

1. Ensure you are in the Supply Plan Module

<ol style={{ listStyleType: 'lower-alpha', paddingLeft: '20px' }}>
<li>Go to "Program Management" > "Upload Version."</li>
<li>Or, Click the <img src="/img/media/image98.png" alt="upload icon" style={{ verticalAlign: 'middle' }} /> icon in the top right bar in QAT</li>
</ol>

<div style={{ display: 'flex', flexDirection: 'row', gap: '2%', flexWrap: 'wrap' }}>

<div style={{ flex: '1 1 50%', minWidth: '300px' }}>

2. Use **Program** dropdown to select the appropriate program, if it is not already selected (only downloaded programs will be visible)
3. Select a **Version Type** using the dropdown:

<ol style={{ listStyleType: 'lower-alpha', paddingLeft: '20px' }}>
<li><b>Draft Version:</b> Indicates the supply plan is a work in progress. Use this to share a supply plan with others, but not ready to be submitted into the supply plan review process.</li>
<li><b>Final Version:</b> Indicates that the supply plan has reached a final status, and is being submitted to the supply plan review process. Note that QAT will not allow the user to upload as final with any “Open” issues in the QAT Problem List. Please use the QAT problem list (see <a href="08-supply-planning-module-supply-planning.md#closing-and-addressing-problems">Closing and Addressing Problems</a>) to mark any open issue as "Addressed" with an explanatory note, or move issue to "in compliance" via data entry first.</li>
</ol>
</div>

<div style={{ flex: '1 1 45%', minWidth: '300px' }}>

<div style={{textAlign: 'center'}}>

![Upload Version](/img/media/image99.png)

_Supply Planning - Upload Version_

</div>

| Feature                                          | DRAFT | FINAL |
| :----------------------------------------------- | :---: | :---: |
| Must be online to upload local version to server |   ✓   |   ✓   |
| Data sent to linked ERP system(s)                |   ✕   |   ✓   |
| ‘Open’ issues allowed on QAT Problem List        |   ✓   |   ✕   |
| Supply Plan Reviewer will be informed            |   ✕   |   ✓   |

<div style={{textAlign: 'center'}}>

_Uploading Supply Plan as Draft vs Final_

</div>

</div>

</div>

4. In **Notes**, type any overall notes about this version, such as summarizing the major changes made to the supply plan and the reasoning behind those changes.
5. In the 4 tabs – Consumption, Inventory, Shipment, QAT Problem list – QAT will display a detailed comparison of supply plan details between the "Local version" and the "Server version." Review each tab for any highlighted records. <span style={{backgroundColor: '#ffff00'}}>Yellow</span> records require your action before you can upload the supply plan

<div style={{ marginLeft: '20px', marginTop: '10px' }}>
     <b>Legend Explanation:</b>

<ul style={{ marginTop: '5px', listStyleType: 'disc' }}>
<li><span style={{backgroundColor: '#c2e0c6'}}>Green</span>: represents changes that have been made in the local version; by uploading your program, these changes will save to the online server as a new version.</li>
<li><span style={{backgroundColor: '#cfe2f3'}}>Light blue</span>: represents changes made by another user that has already been uploaded to the live/online version - because this is a data point that you did not edit, the server version will persist for this/these records.</li>
<li><span style={{backgroundColor: '#ffff00'}}>Yellow</span>: represents a conflict in data between the local version and the server version for the same data cell. You must resolve all yellow conflicts before the Upload button appears. To resolve a conflict, right click on the relevant row, and select "Resolve Conflict." In the pop-up screen, choose whether to keep the <span style={{backgroundColor: '#c2e0c6'}}>local version of the data</span> or the <span style={{backgroundColor: '#cfe2f3'}}>server version of the data</span>.</li>
</ul>
</div>

<div style={{textAlign: 'center'}}>

![Resolving Conflict while uploading supply plan](/img/media/image100.png)

_Resolving Conflict while uploading supply plan_

</div>

6. After reviewing all updates and resolving all conflicts, click the “Upload” button. QAT will provide a confirmation message.
7. **(For final)** Supply planners and supply plan reviewers will receive an email notification confirmation that their supply plan has been uploaded as final.
8. **(For final)** Supply planners, program admins and supply plan reviewers, realm admins, program users, data viewers and supply plan viewers will receive an email notification when their supply plan is rejected. They can also check the status of their supply plan review in the [Supply Plan Version and Review](06-managing-programs-and-versions.md#d-supply-plan-version-and-review-supply-plan-module-only) Report.

**Forecasting Module** – How to Upload a Program:

1. Ensure you are in the Forecasting Module

<ol style={{ listStyleType: 'lower-alpha', paddingLeft: '20px' }}>
<li>Go to “Program Management” > “Upload Version.”</li>
<li>Or, Click the <img src="/img/media/image102.png" alt="upload icon" style={{ verticalAlign: 'middle' }} /> or <img src="/img/media/image103.png" alt="upload icon alternative" style={{ verticalAlign: 'middle' }} /> icon in the top right bar in QAT</li>
</ol>

<div style={{ display: 'flex', flexDirection: 'row', gap: '2%', flexWrap: 'wrap' }}>

<div style={{ flex: '1 1 50%', minWidth: '300px' }}>

2. Use **Program** dropdown to select the appropriate program, if it is not already selected (only downloaded programs will be visible)
3. Select a **Version Type** using the dropdown:

<ol style={{ listStyleType: 'lower-alpha', paddingLeft: '20px' }}>
<li><b>Draft Version:</b> Indicates the forecast is a work in progress. Use this to share a forecast with others.</li>
<li><b>Final Version:</b> Indicates that the forecast has reached a final status and can be imported into the supply plan. Note that QAT will not allow the user to upload as final if no there are no changes between the latest server version and the version being uploaded.</li>
</ol>

</div>

<div style={{ flex: '1 1 45%', minWidth: '300px' }}>

<div style={{textAlign: 'center'}}>

![Upload Version](/img/media/image101.png)

_Forecasting - Upload Version_

</div>

| | DRAFT | FINAL |
| :--- | :---: | :---: |
| Must be online to upload local version to server | ✓ | ✓ |
| Forecasted consumption can be imported into the supply planning module | ✕ | ✓ |

<div style={{textAlign: 'center'}}>

_Uploading Forecast as Draft vs Final_

</div>

</div>

</div>

4. In **Notes**, type any overall notes about this version, such as summarizing the major changes made in the forecast and the reasoning behind those changes.
5. In the 5 tabs – Version Settings, Planning Unit, Consumption, Tree, Selected Forecast – QAT will display a detailed comparison of details between the "Local version" and the "Server version." Review each tab for any highlighted records. <span style={{backgroundColor: '#ffff00'}}>Yellow</span> records require your action before you can upload your version

<div style={{ marginLeft: '20px', marginTop: '10px' }}>
     <b>Legend Explanation:</b>

<ul style={{ marginTop: '5px', listStyleType: 'disc' }}>
<li><span style={{backgroundColor: '#c2e0c6'}}>Green</span>: represents changes that have been made in the local version; by uploading your program, these changes will save to the online server as a new version.</li>
<li><span style={{backgroundColor: '#cfe2f3'}}>Light blue</span>: represents changes made by another user that has already been uploaded to the live/online version - because this is a data point that you did not edit, the server version will persist for this/these records.</li>
<li><span style={{backgroundColor: '#ffff00'}}>Yellow</span>: represents a conflict in data between the local version and the server version for the same data cell. You must resolve all yellow conflicts before the Upload button appears. To resolve a conflict, right click on the relevant row, and select "Resolve Conflict." In the pop-up screen, choose whether to keep the <span style={{backgroundColor: '#c2e0c6'}}>local version of the data</span> or the <span style={{backgroundColor: '#cfe2f3'}}>server version of the data</span>.</li>
</ul>
</div>

<div style={{textAlign: 'center'}}>

![Resolving Conflict while uploading forecast](/img/media/image104.png)

_Resolving Conflict while uploading forecast_

</div>

6. After reviewing the table and confirming the selected forecasts, click the ‘Upload’ button. This will open up a separate pop-up window (“Forecast Validation”). The **Forecast Validation** screen provides users the ability to double check their work and anything they might have missed when creating and selecting the forecast(s). The user has the option to view the different validations for only the <u>selected</u> forecasts for each planning unit, or to view the validations for <u>all</u> forecasts in the program. To change this setting, check/uncheck the box in the top of the screen. For ease of access, the validations that are in <span style={{color: 'blue'}}>blue</span> font are linked to the page in QAT where the validation is being flagged. For example, if a forecast is not selected for one of the planning units, clicking on the planning unit in the validation page will direct you to the Compare and Select screen where you can select a forecast.

<ol style={{ listStyleType: 'lower-alpha', paddingLeft: '20px' }}>
<li><b>Section 1</b> flags any active planning units that do not have a selected forecast.</li>
<li><b>Section 2</b> looks at all active planning units that use consumption-based forecasting. 2a will flag if any of the consumption forecasts are missing actual consumption values (gap). 2b will flag any planning units that do not have at least 24 months of consumption data. If the checkbox at the top is selected, then only the planning units with a selected consumption forecast will be flagged. Planning units with a selected tree forecast will not be flagged in this section.</li>
<li><b>Section 3</b> looks at all active planning units that use tree forecasting. Planning units with a selected consumption forecast will not be flagged in this section. 3a flags any planning units that do not appear on any tree. 3b flags any tree branches that are missing a planning unit. 3c flags any tree nodes where the parent’s child nodes don’t add up to exactly 100%. In section 3c, clicking on the + icon will expand a table with details on which nodes and % are being flagged.</li>
<li><b>Section 4</b> compiles all of the notes across the different screens in the forecasting module. 4a will display notes from the Data Entry & Adjustment screen. 4b will display notes from the ‘Manage Tree’ screen. These notes include both tree specific notes and scenario specific notes. 4c will display notes from the ‘Manage Tree’ screen, specifically the notes in each node.</li>
</ol>

<div style={{textAlign: 'center'}}>

![Forecast Validation](/img/media/image105.png)

_Forecast Validation_

</div>

7. After reviewing all validations and resolving ay issues, click the "Okay" button to upload. QAT will provide a confirmation message.

