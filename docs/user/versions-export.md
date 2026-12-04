---
id: versions-export
title: "2. Export"
sidebar_label: "2. Export"
sidebar_position: 2
---

# 2. Export


- <u>Who?</u> This function is available for **Application/Realm/Program Admins, Program Users and Supply Plan Reviewers.** This function is not available or needed for **Report Viewers.**
- <u>Why?</u> The “Export Program” function is used when the user wants to export the program to his/her local machine. By using the Export function, Program data can be shared with others offline. For example, user A can export a program and save that file on a USB drive to share with user B, who is offline.
- <u>What?</u> The program data file will be exported in the zip format. The zip file contains all the data for that version of the program. Users can choose to export in encrypted or unencrypted format. This file can subsequently be shared with others to import into QAT, or, if unencrypted, analyzed outside of QAT.
  - **Note:** if the user downloaded a version with a selected range of data, the export will also be for that selected range of data)

<div style={{textAlign: 'center'}}>

![Export Program Screen](/img/media/image110.png)

_Export Program Screen_

</div>

- <u>How to export a program:</u>
<ol style={{ paddingLeft: '20px' }}>
<li>Determine whether you would like to export from the forecasting or the supply planning module, and navigate to the correct module (See [Section 2.J Navigation and Menu Bar](05-getting-started.md#j-navigation-and-menu-bar)). If you only have access to one module, you can ignore this step.</li>
<li>Go to “Program Management” > “Export Program”</li>
<li>
Select the program to be exported using the dropdown. Programs must be first downloaded before exporting is available. (See [Section 3.B Download/Delete Program](06-managing-programs-and-versions.md#b-downloaddelete-program)).
<ul style={{ listStyleType: 'circle', paddingLeft: '20px' }}>
<li>If the program was downloaded with a subset of data, the export will also be limited to that same subset.</li>
</ul>
</li>
<li>
Determine whether or not you need an unencrypted version.
<ul style={{ listStyleType: 'circle', paddingLeft: '20px' }}>
<li>For importing back into QAT, leave the “Do you want to encrypt” checkbox checked</li>
<li>For analyzing data outside of QAT, uncheck the “Do you want to encrypt” checkbox</li>
</ul>
</li>
<li>Click on the “Submit” button to save the changes.</li>
<li>A browse window will pop up. Select the folder you want to save the exported file in. Then click “Save.”</li>
<li>The .zip file will now be saved in the selected folder.</li>
<li>Share the .zip file with others as needed.</li>
</ol>

