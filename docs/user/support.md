---
id: support
title: "4. Support"
sidebar_label: "4. Support"
sidebar_position: 3
---

# 4. Support

## A. Helpdesk

### 1. Add/Update User

### 2. Add/Update Master Data
When a user needs to either add or update a user or master data for any reason, they may do so by taking out a helpdesk ticket. Before requesting any additions or changes to the master data in QAT, the user should first check the realm-level master data (Realm Level Masters >> Product) and the Program Catalog Report to make sure the information does not already exist. For more information on how to access and use master data, please see [Program Management](06-managing-programs-and-versions.md#working-with-program-data) and [Realm Masters](13-annex-1-application-realm-administrator-manual.md#realm-masters). For information on how to access the Program Catalog, please see [Program Catalog](13-annex-1-application-realm-administrator-manual.md#product). To access the QAT Helpdesk:

1. Users can access the QAT Helpdesk from two different locations in QAT:
   a. On the login page, and
   b. from the top right ribbon in QAT

![QAT Login Screen Helpdesk](/img/media/image27.png)

_QAT Login Screen Helpdesk_

![QAT Top Ribbon Helpdesk](/img/media/image28.png)

_QAT Top Ribbon Helpdesk_

2. Four options will appear for taking out a ticket: Add/Update User, Add/Update Master Data, Change Request, and Report a Bug. See below sections on [Change Requests](#requesting-a-change) and [Report a Bug](#reporting-a-bug).

![QAT Helpdesk Menu](/img/media/image29.png)

_QAT Helpdesk Menu_

3. Choose to Add/Update User or Add/Update Master data. Either option will take you to different screens for more information.
4. Enter the information required in the form and click "Submit."

![Add/Update User Screen](/img/media/image30.png)

_Add/Update User Screen_

| ![Add Master Data Screen](/img/media/image31.png) | ![Add Procurement Agent Master Data Screen](/img/media/image32.png) |
| :---: | :---: |
| *Add Master Data Screen* | *Add Procurement Agent Master Data Screen* |

After submitting a ticket, the user will be assigned a Ticket Code number (ex: QAT-570). The user will also receive an email notification and the number of "Open Tickets" on the top ribbon in red will increase. This ticket number corresponds to the ticket number stored in the JIRA software management tool. For more information on managing tickets and the JIRA software management tool, please see [Managing Tickets](#managing-tickets).

### 3. Request a Change
When a user has an idea for a new feature, functionality, or design element that would make QAT a better application for all users, such as a new report, removing an unnecessary column, etc., they may request a change through the QAT Helpdesk. All change request tickets will require a detailed description and screenshots. Once the technical team receives a user's change request ticket, it will be reviewed for feasibility and usefulness to all QAT users. If the change request is accepted, it will not be made available in QAT immediately, but will placed in a queue based on realm business priority, criticality, and LOE requirements. To request a change in QAT:

1. Click on the QAT Helpdesk icon.

![QAT Helpdesk Icon](/img/media/image28.png)

_QAT Helpdesk Icon_

2. Click on "Request a Change" from the QAT Helpdesk menu options.
3. Complete the form by filling out the required information and click "Submit,"

![Change Request Ticket](/img/media/image33.png)

_Change Request Ticket_

4. After submitting a ticket, the user will be assigned a Ticket Code number (ex: QAT-570). The user will also receive an email notification and the number of "Open Tickets" on the top ribbon in red will increase. This ticket number corresponds to the ticket number stored in the JIRA software management tool. For more information on managing tickets and the JIRA software management tool, please see [Managing Tickets](#managing-tickets).

### 4. Report a Bug
When a user comes across a potential system issue with QAT, they should attempt to troubleshoot it through an [application refresh](#h1-when-and-how-to-conduct-an-application-refresh) and/or [clearing site data](#h3-when-and-how-to-clear-site-data). If neither of these steps resolve the issue, the user should submit a helpdesk ticket to report the bug.

The bug ticket will be addressed by the development team per the business priority, criticality and available 'capacity' via the incremental releases. The steps to raise a ticket in QAT is shown below:
1. Open the QAT Helpdesk screen and click on "Report a bug".
2. Enter a summary of the bug as well as a description of the bug. Please be descriptive and provide as much detail as possible (e.g., what program/version/functionality you were working on, steps you took to obtain the bug, etc).
3. Upload a screenshot of the bug by clicking the "Browse" button and pulling a saved screenshot file from your computer.
   a. It is also helpful to provide the program export, if possible (see [Program Exports](06-managing-programs-and-versions.md#export) on how to export a local program)
   b. **Note:** If you want to upload multiple files, place the multiple screenshots in a folder on your computer and zip it before browsing in QAT. Then, upload the zipped folder.
4. Choose a priority (Highest, High, Medium, or Low) for the bug based on the urgency and how it affects daily work in QAT
   a. Response and resolution times for bugs will be based on priority level
5. Click on the "Submit" button to raise the ticket.

![Report a Bug](/img/media/image34.png)

_Report a Bug_

### 5. Managing Tickets
For enhanced visibility, QAT will give users the option to manage and check the status of their tickets, whether they are adding/editing a user or master data, requesting a change, or reporting a bug. When a user submits a ticket, they will be assigned a Ticket Code number (ex: QAT-570). The user will also receive an email notification and the number of "Open Tickets" on the top ribbon in red will increase. This ticket number corresponds to the ticket number stored in the JIRA software management tool.

| ![Helpdesk Ticket Code Number](/img/media/image35.png) | ![Number of Tickets on Top Ribbon](/img/media/image28.png) |
| :---: | :---: |
| *Helpdesk Ticket Code Number* | *Number of Tickets on Top Ribbon* |

From the email notification, users may click on “View Requests” to see the status of their ticket. Users may also add additional comments and screenshots to their request, if desired. **Users will always receive an email notification once the ticket has been completed.**

**Note**: In order to fully access the ticket via the JIRA software management tool, users must create an account with a username and password in JIRA. Creating an account in JIRA is **optional**. JIRA is an outside software management tool that can be accessed through the link provided in the email, **by clicking on the HelpDesk icon and then choosing “Manage my tickets” in the top right corner of the pop-up**, or directly through [https://qathelpdesk.atlassian.net/servicedesk/customer/portals](https://qathelpdesk.atlassian.net/servicedesk/customer/portals).

![Email Notification for QAT Ticket](/img/media/image36.png)

_Email Notification for QAT Ticket_

![Option to Navigate to JIRA](/img/media/image37.png)

_Option to Navigate to JIRA_

![JIRA Ticket Management](/img/media/image38.png)

_JIRA Ticket Management_


## B. Troubleshooting

When a user comes across a potential system issue with QAT, they should attempt to troubleshoot the issue by trying the solutions outlined in this section, in the order they are described (i.e. try H1 first, and if that does not work, then attempt H2, and then H3). If none of these steps resolve the issue, the user should submit a helpdesk ticket to report the bug (see section on ‘[Reporting a Bug](#reporting-a-bug)’).

### 1. Application Refresh

The QAT development team deploys incremental software releases to address the bugs and changes needed for the application. QAT prompt users to do so on the log-in screen after each release (see Figure 12). To conduct an application refresh, users should press "Ctrl" + "Shift" + "R" at the same time on their keyboard.

<div style={{ display: 'flex', justifyContent: 'center', gap: '20px', flexWrap: 'wrap', textAlign: 'center', marginBottom: '10px' }}>
  <img src={require('@site/static/img/media/image22.png').default} alt="New QAT Version Released Prompt for Users" style={{ maxWidth: '48%' }} />
  <img src={require('@site/static/img/media/image23.png').default} alt="Hold Ctrl + Shift + R (all 3 keys) to conduct an Application Refresh" style={{ maxWidth: '48%' }} />
</div>

<p align="center"><em>Hold Ctrl + Shift + R (all 3 keys) to conduct an Application Refresh</em></p>

The application refresh can also be used to help troubleshoot any issues experienced while using QAT. After holding all 3 keys, the software should reload automatically. Note that the application refresh is different than simply refreshing the browser ("Ctrl" + "R").

### 2. Full Master Data Sync

If an application refresh ("Ctrl" + "Shift" + "R") does not solve your software issue, you can try conducting a "Full Master Data Sync." To do so, please ensure you have a stable internet connection, and then click on the "Full Master Data Sync" link at the bottom of the application (see Figure 13). This solution is likely to work if you are experiencing master data issues that may be the result of unstable internet that disturbed the regular Master Data Sync (MDS) described in Section 2.J Navigation and Menu Bar.
- In a regular MDS, only incremental changes are synced between the server and your local computer based on the last time a MDS was completed.
- In a full MDS, the entire master data is loaded irrespective of the last time QAT was synced, as if this is the first time you are loading master data. Therefore, this will take longer than a normal MDS.

![Click "Full Master Data Sync"](/img/media/image24.png)

_Full Master Data Sync_

### 3. Clear Site Data

If refreshing QAT (Ctrl + Shift + R) and a Full Master Data Sync do not resolve the issue, the user should attempt to clear site data in order to troubleshoot the issue. Follow the below steps in order to clear site data on your QAT:

***Warning:*** *Clearing site data on QAT clears all local data on the PWA and Web Browser, including any changes that you have made since you last uploaded. Ensure you have uploaded any unsaved programs <u>before</u> clearing site data.*

1. Click on "Ctrl"+"Shift"+"I" keys at the same time on your keyboard.

![Ctrl + Shift + I](/img/media/image25.png)

_Ctrl + Shift + I_

2. Go to "Application".
3. On the left-hand side of the screen, click where it says "Storage".
4. Once on the "Storage" screen, select "Clear site data." This will clear any data that was not uploaded.
5. Log in again to QAT and re-download any programs you need. (Clearing site data erases all programs from your local machine so you will need to re-download those programs.)

![Clear Site Data](/img/media/image26.png)

_Clear Site Data_

### 4. Network Errors
Users may see the following error message when logging in or while using QAT:

> "Network error. Please check your internet connection or contact your organizational IT department to ensure [api.quantificationanalytics.org/#](https://api.quantificationanalytics.org/#) and [www.quantificationanalytics.org/#](https://www.quantificationanalytics.org/#) are whitelisted for firewall access."

This message appears for two reasons: 1) Unstable internet, or 2) Restricted internet.

**Unstable Internet:** Use another internet with a stable or faster connection, or try again later.

**Restricted Internet:** QAT can be accessed by most private internet connections, but sometimes organizational IT systems have stricter security control, and thus they are flagging QAT as a potential threat. In this case, users have two options:
1. Use another internet connection without restrictions, or
2. Enable firewall access by whitelisting the below two site URLs. User may need to contact their organizational IT staff for assistance
   - [api.quantificationanalytics.org/#](https://api.quantificationanalytics.org/#)
   - [www.quantificationanalytics.org/#](https://www.quantificationanalytics.org/#)

## G. Navigation

**Basic Navigation**

Once logged into QAT, the below screen will appear:

![Supply Planning Module Home Screen](/img/media/image39.png)

_Supply Planning Module Home Screen_

![Forecasting Module Home Screen](/img/media/image40.png)

_Forecasting Module Home Screen_

In the main area of the home page will be an application dashboard. The Supply Planning Module has an enhanced dashboard with visualizations and analytics regarding downloaded and server-based programs a user has access to. For specific information on the Supply Planning Module dashboard, see [QAT Dashboard](#l-qat-dashboard). 

For the Forecasting Module, the number of tiles, and types of tiles will depend on the access according to the role assigned to the user. Users will see one tile for program they've downloaded (i.e. When in the forecasting module, users will see one tile for every forecasting program they've loaded). By clicking on the down arrow on the Forecasting program tile, a user can 1) Delete the program from your local computer, 2) Proceed to the Version Settings for the program, 3) Proceed to the list of Forecasting Trees, or 4) Proceed to the Consumption Data Entry & Adjustment screen.

![Forecasting Module Program Tile](/img/media/image41.png)

_Forecasting Module Program Tile_

In addition to the application dashboard, the screen consists of the top ribbon and a menu sidebar on the left-hand side. All the functions available in the ribbon and sidebar will be accessible to the user throughout the tool no matter which screen they are viewing.

To return to the Dashboard screen, the user can either click the home icon in the top ribbon or the QAT logo in the top left corner of the screen.

![Home icon](/img/media/image42.png) Or ![QAT logo](/img/media/image43.png)

### 1. Top Ribbon

**Top Ribbon for Supply Planning Module**
![Top Ribbon for Supply Planning Module](/img/media/image44.png)

**Top Ribbon for Forecasting Module**
![Top Ribbon for Forecasting Module](/img/media/image45.png)

| Screenshot | Function |
| :---: | :--- |
| ![Logout](/img/media/image46.png) | Logs user out of QAT. |
| ![Profile](/img/media/image47.png) | The profile icon is green when working online and red while working offline. When the user click on the icon, they are able to:<ul><li>View the username and associated role(s) assigned to them</li><li>Change their preferred language</li><li>Change their password</li><li>Go offline/online</li><li>Change to dark/light theme mode</li><li>Show decimals in the Supply Planning screens</li></ul> |
| ![Home](/img/media/image42.png) | Returns user to the dashboard/home screen. |
| ![Download Manual](/img/media/image48.png) | Downloads the QAT user manual to the user's computer. The file can be found in the **Downloads** folder on the user's computer. |
| ![Refresh](/img/media/image49.png) | Refreshes the current page a user is working on. |
| ![Upload Alert](/img/media/image50.png) | Informs the user when a program stored on the local server has non-uploaded changes and should upload that program to the server. If the icon is blue, there are no programs non-uploaded. If the icon is red, there are program(s) that should be uploaded to the server. The number in the red box indicates the number of programs that should be uploaded. |
| ![Version Alert](/img/media/image51.png) | Informs the user when there is a newer version on the server for of one of their locally downloaded programs. If the icon is blue, the user has the most up to date version of all downloaded programs. If the icon is red, there are program(s) that are outdated compared to the server. The number in the red box indicates the number of programs that have outdated versions. |
| ![Helpdesk](/img/media/image52.png) | Opens up the QAT Helpdesk where users can create tickets to add/update master data, propose change requests and report a bug. The number in the red box indicates thet number of open tickets a user has. For more information on the helpdesk, refer to QAT Helpdesk and Tickets. |
| ![ERP Notification](/img/media/image53.png) | Directs the user to the ERP Shipment Notification page. This page will inform users if there are any important updates that need to be reviewed for a linked ERP shipment. For more information on these notifications and which will be flagged, refer to ERP Shipment Linking. Note: this icon is only available in the QAT Supply Planning Module. |
| ![Guidance](/img/media/image54.png) | Opens a Show Guidance webpage on an Introduction to QAT Forecasting. This document provides a high-level overview on the QAT forecasting process flow. Note: This icon is only available in the QAT Forecasting Module. |

### 2. Sidebar Menu

The sidebar menu is where the user can navigate to the different screens within QAT. The options available in the sidebar will vary based on the access according to the role assigned to the user. Within the sidebar there are menu items. Clicking into one of those items will expand to show a list of sub menu items. As the user selects different items from the menu, the respective data will be displayed in QAT.

Within the sidebar menu, you will find the following menu items:

- **Supply Planning Module**
  - **Master Data Sync** - Clicking on this button will sync the updated master data to your local version. This function is done automatically when logging into QAT, but this button provides the user to do so without logging out and logging back in.
  - **Application Masters** (only available to Application and Realm Admins) – view/add/edit application-level data.
  - **Realm Level Masters** – view/add/edit realm level data.
  - **Program Management** – view/add/edit program level data. Download/Upload/Delete/Import/Export programs. Conduct supply plan reviews.
  - **Supply Plan Data** – Add/Edit supply plan data.
  - **Supply Planning** – View/edit supply plan. Scenario Plan.
  - **Reports** – View Reports. Edit QAT Problem List.
- **Forecasting Module**
  - **Master Data Sync** - Clicking on this button will sync the updated master data to your local version. This function is done automatically when logging into QAT, but this button provides the user to do so without logging out and logging back in.
  - **Application Masters** (only available to Application and Realm Admins) – view/add/edit application-level data.
  - **Realm Level Masters** – view/add/edit realm level data.
  - **Program Management** – view/add/edit program level data. Download/Upload/Delete/Import/Export programs.
  - **Consumption-Based Forecasts** – Import/add/adjust and extrapolate consumption data.
  - **Tree Forecasts** – Build and manage forecast tree. View modeling and product validations.
  - **Forecast Analysis Outputs** – Compare & select final forecasts. View other output reports.

| Screenshot | Function |
| :---: | :--- |
| ![Hamburger icon](/img/media/image58.png) | Completely collapses the sidebar menu to create more space on the screen. Clicking the icon once will make the menu disappear. Clicking it again will make it re-appear. |
| ![Left arrow icon](/img/media/image59.png) | Minimizes the sidebar menu while not making it completely disappear. Creates some more space on the screen. |
| ![Right arrow icon](/img/media/image60.png) | Shown when sidebar menu is minimized. Click to expand and show the full sidebar menu. Also used to expand and show sub menu items under menu items. |
| ![Down arrow icon](/img/media/image61.png) | Shown when sub menu items are displayed. Click to collapse sub menu items. |
| ![Module toggle buttons](/img/media/image62.png) | Buttons that allow users to toggle between the Forecasting and Supply Planning Module in QAT, if their user access allows. |

**Buttons Found Throughout QAT**

The following buttons are frequently found on the different QAT screens:

| Buttons | Action |
| :---: | :--- |
### 3. Common Buttons

| ![Submit button](/img/media/image63.png) | Submits and makes changes. |
| ![Cancel button](/img/media/image64.png) | Cancels the unsubmitted changes. |
| ![Reset button](/img/media/image65.png) | Reverts unsubmitted data back to previous format. |
| ![Plus icon button](/img/media/image66.png) | Adds a new record to the database. |
| ![Update](/img/media/image67.png) | Updates records. |
| ![Search](/img/media/image68.png) | Helps users to search the desired information. Searches all fields in the table displayed. |
| ![Clear](/img/media/image69.png) | Allows a user to clear search fields. |
| ![Red asterisk](/img/media/image70.png) | Indicates mandatory data entry fields. |
| ![Show Formulae](/img/media/image71.png) | Displays explanations/definitions and formulas on commonly used terms in the specified window/report. |
| ![Show Guidance](/img/media/image72.png) | Provides high-level guidance on how to best use the current page. |
| ![PDF, CSV, Word](/img/media/image73.png) | Exports report PDF, CSV or Word (options depend on the screen). |
