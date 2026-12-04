---
id: versions-download-delete
title: "3. Download/Delete"
sidebar_label: "3. Download/Delete"
sidebar_position: 3
---

# 3. Download/Delete

## A. Working with Program Data

|                      | Online   | Offline |
| :------------------- | :------- | :------ |
| Data from others | Download | Import  |
| Data from users  | Upload   | Export  |


![Left Menu Bar](/img/media/image87.png)

Program data can be downloaded, uploaded, imported, and exported in QAT.

- Note that forecasting programs are entirely different from supply planning programs. Ensure you are in the correct module before downloading, uploading, importing or exporting.
- Users must **Download** program data to begin supply planning or forecasting and need to **Upload** their data back to the server to share their work with others.
- Uploading can be as "draft" or as "final". Uploading a supply plan program as "final" initiates the supply plan review process. The status of supply plan versions can be viewed in the **Supply Plan Version & Review** screen — this is the only function described in this section that is available to report viewers. Uploading a forecast program as "final" allows users to import that forecast directly into the supply plan module. See [QAT Forecast Import](07-supply-planning-module-program-data.md#importing-forecasts-into-supply-plans) for further instructions on how to import a forecast into a supply plan.
- When no internet is available, the **Export** feature allows users to share their data with other users via external devices such as a pen drive/flash drive, who can then use the **Import** data function to open that file on their computer.
- These functions can be accessed from the left menu bar under **Program Management**.
- Additionally, Download & Upload can be accessed from the top menu bar.

<div style={{textAlign: 'center'}}>

![Top Menu Bar](/img/media/image88.png)

_Top Ribbon Menu Bar_

</div>

## B. Download/Delete

- <u>Who?</u> This function is available for **Realm/Program Admins, Program Users and Supply Plan Reviewers.** Not available or needed for **Report Viewers**
- <u>When?</u> The user must be online to download a program.
- <u>Why?</u> Users should download a program if they want to enter or update data, or actively forecast or supply plan (instead of just viewing reports). Users may download a program when they notice that their local version is not the latest (i.e. when download icon is red instead of the usual blue). Downloading programs enable the user to work offline. However, note that programs <u>must</u> be downloaded to complete the following functions, <u>even</u> if the user is online:
  - Supply Planning:
    - Enter/update data (consumption, inventory/adjustments, shipments). For example, if the user is working on "Consumption Details", he/she must select a program from the given list. The list will show data only for those "Programs" which have been downloaded in the local index database.
    - Supply/scenario plan
    - View QAT Problem List
    - In reports, viewing the data on the local computer (as opposed to on the server)
  - Forecasting:
    - Enter/update data (enter/import actual consumption, add/edit forecast trees, extrapolate, etc)
    - In validation or forecast analysis reports, viewing the data on the local computer (as opposed to on the server)

- <u>What happens when a user downloads a program?</u> When the user downloads a Program, it gets stored in the local index database in the JSON format.

- <u>How to download a Program:</u>
  1. Determine whether you would like to download from the forecasting or the supply planning module, and navigate to the correct module (See <u>Section 2.J Navigation and Menu Bar</u>). If you only have access to one module, you can ignore this step.
  2. Go to “Program Management” > “Download/Delete Program.” (Alternatively, access this screen by clicking the ![download icon](/img/media/image89.png) icon in the top right bar in QAT). The screen will display the Program Data as shown in the below figure.
     - <span style={{color: 'red'}}>Red text</span> indicates that the program downloaded is not the latest version. <span style={{color: 'green'}}>Green text</span> indicates that the program downloaded is the latest version. Black text indicates the program is not downloaded.

<div style={{textAlign: 'center'}}>

![Load Program Screen](/img/media/image91.png)

_Load Program Screen_

</div>

3. To Download
   a. Select the checkbox next to the program you want to download. By default, QAT will download the latest version of the selected program.
   b. *(optional)* Click on the triangle button ![triangle button](/img/media/image90.png) next to the program to see all version of the program. The five latest versions will be displayed. Click “see more” to view older versions. Use the checkbox to select which specific version(s) you would like to download.

<div style={{textAlign: 'center'}}>

![Version Tree – how to expand](/img/media/image92.png)

_Version Tree – how to expand_

</div>

   c. Click on the **Download** button to download the program to your system.

4. To Delete or Clean up:
   a. Click on the triangle button next to the program to see all version of the program.
   b. Select the trashcan icon ![trashcan icon](/img/media/image93.png) next to the version of the program you want to delete. If you have multiple versions, you also have the option of clicking the clean-up icon ![clean-up icon](/img/media/image94.png) to delete all versions except the latest local version.

<div style={{textAlign: 'center'}}>

![Download Screen Version Tree – clean up and delete icons](/img/media/image95.png)

_Download Screen Version Tree – clean up and delete icons_

</div>

5. *(optional)* In the supply planning module, users can download subset of their supply plans as their programs start to have more historical data.
   - To do this, the user clicks on “Download specific range of supply plan data” and selects the starting month/year for the data they will download.
   - If “Download specific range of supply plan data” is checked, the version of the program selected will only show data starting from the desired date (minimum 18 months in the past).

<div style={{textAlign: 'center'}}>

![Download specific range of data](/img/media/image96.png)

_Download specific range of data_

</div>

   - The date range selection would apply to ALL programs selected for download. If the user wants to download one full program (program A) and one truncated program (program B), the user must complete the download process twice – one for the full program and another for the truncated program.
   - Older data not downloaded always exists on the server and cannot be deleted or overwritten.
   - When user downloads truncated program (v1), updates it, and uploads a new version (v2), the server version will include the entirety of the data, while the new local version will remain truncated with previously selected start date. User may delete that version and download the full v2 from the server, or v2 with a different range of data, as needed

**Note**: If you download an older version, or if another user uploads a later version on the server after you download, you will see a message like the below in Figure 36 any time master data sync happens (upon logging in, upon downloading new program, or if manually requested by user).
- If you select “OK”, the latest server version will be downloaded and your local version will be permanently deleted. Please only select “OK” if you are okay with discarding your changes or if you have not made any changes.
- If you select “cancel”, no action will be taken and you will remain with your local version.

<div style={{textAlign: 'center'}}>

![More recent server warning](/img/media/image97.png)

_“More recent server” warning on user login_

</div>

