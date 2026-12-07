---
id: getting-started
title: "2. Getting Started"
sidebar_label: "2. Getting Started"
sidebar_position: 1
---

# 2. Getting Started

## A. System Requirements

The QAT is primarily expected to be accessed via laptops and desktops with standard operating systems such as MS Windows, Linux/Ubuntu, and iOS. The recommended web browser is Google Chrome, but Chromium, Edge, Mozilla Firefox or Safari may be utilized.

It is also suggested that each user of QAT have enough space on their C:drive to allow for storing browser cache data successfully. The amount of space needed depends on the size of the QAT program that is being downloaded and how many apps are currently running and utilizing browser data. Temporary storage is shared among all web apps running in the browser. This shared pool can be up to 1/3 of the of available disk space. Each app can then have up to 20% of the shared pool. For example, if the total available C:drive space is 60 GB, the shared pool is 20 GB; thus, QAT can potentially utilize up to 4 GB. This is calculated from 20% (up to 4 GB) of 1/3 (up to 20 GB) of the available C:drive space (60 GB).

## B. Levels of Hierarchy

The QAT system has **three levels of hierarchy** for conducting operations. The hierarchy levels are as follows:

<p align="center">
  <em>Application Masters → Realm-level Masters → Program-level Masters</em>
</p>

- **Application** Masters is the top-most data hierarchy level in QAT. Application master data applies to all the Realms and Programs within QAT. Most of it is only accessible to Application Admins, though a few of the Application functions are available to Realm Admins such as adding and updating users and assigning roles to users. Application Admins can select the specific application-wide master data they want to add or update.
- **Realm** Level Masters covers all the master data for that Realm which apply to its forecasting and supply planning programs. The Realm Admin will be able to view, create and edit this master data. Programs, Technical Areas, Planning Units, Procurement Agents, and Tree Templates are a few examples of realm master data that the Realm Admin can add and maintain. A lot of the realm level masters are accessible for viewing to Program Admins; however, they do not have the ability to add/update this data.
- **Program** Level Masters is the third level of hierarchy in QAT. While program admins cannot add programs, they can update the program information (e.g., lead times, freight costs, etc.) within their assigned program(s). Program Admin and Program Users can also add and update the program’s data, such as consumption adjustments, extrapolation, and managing trees (in forecasting); and consumption, inventory, shipments (in supply planning).

For more on functionality for Application- and Realm-level administrators, please see [Annex 1: Application & Realm Administrator Manual.](13-annex-1-application-realm-administrator-manual.md#annex-1-application-realm-administrator-manual)

**Programs** are a combination of Country, Technical Area (1 or more), Organization and Region. For example, **FASPonia**–ARV-MOH-National, is a supply planning program under the Global Health Realm for the management and planning of **antiretrovirals** for the ministry of health of the fictional country FASPonia, and the consumption and inventory data is captured at a national level (region).

## C. User Roles

Users can be assigned one of many roles available in QAT that define what level of data users have access to and how they interact with that data, according to the following hierarchy:

<p align="center">
  <em>Application-level data → Realm-level data → Program-level data</em>
</p>

Users will have access to one or more levels of data as per the roles and permissions assigned to them. Roles are defined centrally at the Application or Realm Level. A role can have multiple permissions assigned to it. These permissions define what actions a user is entitled to. A user can be assigned multiple roles and can vary the role based on program access. For example, a user could be a supply plan program admin for program A and a supply plan reports viewer for program B. (NOTE: Roles can be assigned to only those users that are registered in QAT).

The vast majority of QAT users – in-country health program managers and officers - will interact with the application at the **program level**; thus, this manual will focus mainly on tasks and functions that apply to this group. The Program Admin and Program User roles are usually configured to have access to one or multiple program(s) within a geographic jurisdiction i.e., a Program Admin can only manage assigned program(s) in their country, but not a realm.

A **Realm** Admin manages master data and can have access to all programs within that realm.
At the **Application** level, there is an Application Administrator role. This role has exclusive access to create application-wide data structures, including adding languages, roles, creating realms, updating static and dynamic labels, among other business functions.

Please refer to [Annex 4: Business Functions](16-annex-4-business-functions.md#annex-4-business-functions) for a table with the full list of QAT business functions available per user role.

## D. Logging into QAT

### 1. Forgot Password

**How to log in to QAT for the first time (online)**
1. If you do not have a user profile, please contact the realm administrator to create a new user account and corresponding role on your behalf.
2. Once the account is created, the new user receives an email to “Reset Password”.
3. The “Reset Password” link will redirect the user to the QAT website to create the new password. Once complete, click “Submit”.
   a. Note: the “Reset Password” link will be valid for 24 hours and can be used only once. If needed, the user can generate the link again to reset the password by clicking “Forgot Password” on the login screen.
4. Afterwards, the user will be redirected to the sign in screen. Using the User ID email and the created password, log in to QAT.

**Note:** The password must: be at least six characters long, start with a letter, not be the same as your username or your last password, and must include at least one special character, one number, and one uppercase letter.

**Installing the QAT Progressive Web Application**

Progressive web applications (PWA) are standalone browsers that bring an app-like look and feel and are installed on the Desktop. Users can only install the QAT PWA through Google Chrome and Edge. The PWA can be used in online or offline mode.

1. Go to https://www.quantificationanalytics.org/
2. Click on the add button in the address bar.
3. Click “install” when the small pop-up appears.

![Installing QAT PWA](/img/media/image10.png)

_Installing the PWA_

4. An icon will appear on your Desktop as a standalone application. Users can directly open from the desktop or type **chrome://apps/** in the browser.

![QAT PWA Icons](/img/media/image11.png)

_QAT PWA Icons_

**Note**: Users can utilize the PWA and browser versions concurrently; however, when making changes in one, a refresh is needed in the other so changes are made effective (see [When and How to Conduct an Application Refresh](#1-application-refresh)).

**Steps to Install PWA When the Install Button is Not Available**
1. In your Chrome browser, navigate to https://www.quantificationanalytics.org/
2. Click on the three vertical dots on the top righthand corner of the browser
3. Select "Cast, Save, and Share"
4. Click on "Create Shortcut"
5. A QAT icon will be displayed on your desktop.
6. Click on the "QAT" icon to open PWA of QAT application.

![Install PWA alternate method](/img/media/image12.png)

_Install PWA Alternate Method_

**Existing Users**

**Login**
1. To log in, type the URL https://www.quantificationanalytics.org/ in the browser bar and press enter, or open the PWA from your desktop.
2. A login screen will be displayed.

![Log-in Screen](/img/media/image13.png)

_Log-in Screen_

   a. Type the username and password in the required fields.
   b. Click on the “Login” button.
      1. Note: A user can choose to login “online” or “offline” using the checkbox above the “Login” button. For more information on working in QAT offline, see Section F. [Working Offline](#working-offline).

2. When logging in using "online" mode – QAT will undergo master data sync. If you see a message about a "more recent server version" – see Figure 36 in Section 3.B for more information.

**Logging out**
1. Go to the top right corner of the screen.
2. Click on the logout button icon to the right of the profile icon.

![Logout Icon](/img/media/image14.png)

_Logout Icon_

3. A pop up will appear asking "Are you sure you want to log out?" – click "yes" to log out

**Change Password**
1. Within QAT, click the Profile icon on the top right corner of the screen.
2. Click "Change Password".

![Profile Icon](/img/media/image15.png)

_Profile Icon_

3. Once on the 'Change Password' screen, enter your old password followed by the desired new password.
4. The new password must meet the following criteria:
   <ul style={{ listStyleType: 'disc' }}>
     <li>Password must be at least 6 characters</li>
     <li>Password should not contain the word 'password'</li>
     <li>Password must contain at least 1 special character</li>
     <li>Password must contain at least 1 number</li>
     <li>Password must contain at least 1 uppercase letter</li>
     <li>Password must start with a letter</li>
     <li>New Password should not be the same as your username</li>
     <li>New password should not be the same as your last password</li>
   </ul>
5. Confirm the new password by typing it again.
6. Click "Submit".

**If user forgets their password**
1. A user that has forgotten their password, can click on the "Forgot Password?" link to reset it.
2. Type the email address the user is registered in QAT with and click "Submit".

![Forgot Password Screen](/img/media/image16.png)

_Forgot Password Screen_

3. The user will get a link via email to reset their password.

![Reset Password Email](/img/media/image17.png)

_Reset Password Email_

4. The "Reset Password" link will redirect you to QAT, where you will input your new password. Once complete, click "Submit".
5. After clicking "Submit" the user will be redirected to the login screen. Using the User ID email and the newly created password, log in to QAT.

**Note:** *A QAT user password will be valid for up to one year from the date it is created/updated.*

### 2. Working Offline

QAT is a hybrid tool and can be operated in both the online and offline mode. There are two ways to force the offline mode of QAT: on the login page before logging into QAT or under the profile settings after logging into QAT. It may be useful to switch to the offline mode of QAT when internet bandwidth is low.

| ![Offline Button on Profile Page](/img/media/image18.png) | ![Offline Button on Login Page](/img/media/image19.png) |
| :---: | :---: |
| *Offline Button on Profile Page* | *Offline Button on Login Page* |

The Profile icon on the top right corner shows a green-colored circle when working in online mode. When the user switches to offline mode the color changes to red, as shown on the screenshot below.

![Offline vs. Online Icons](/img/media/image20.png)

_Offline vs. Online Icon_

The below table details some of the key functionalities that can be done in QAT offline as well as some of the functionalities that must be done online:

| What can a user do Offline?* | What must a user do Online? |
| :--- | :--- |
| Import/Export supply plans/forecasts | Reset password |
| View master data | Sync master data |
| Build Trees/Scenarios | Update program info, planning units, version settings, or budgets |
| Enter/update supply plan transactional data, and manually enter/adjust consumption data | Import forecast data to/from the Supply Planning Module to/from the Forecasting Module |
| Extrapolate using moving averages or semi-averages | Extrapolate using linear regression, triple-exponential smoothing (TES), or ARIMA methods |
| Supply/Scenario plan | Create tickets |
| View QAT Problem List | Download/Upload supply plans/forecasts |
| View program reports & forecast outputs | View global reports |

*\*Note: Even when online, functions in the "offline" column require that that a program is downloaded- see Section 3 for more information*

**QAT Release Updates**

To maintain the QAT application, regular version releases are pushed automatically to the QAT application and all realm users. These version releases could occur due to the following:
- Regularly scheduled maintenance for bug fixes and application optimization
- Unplanned emergency maintenance for high priority/urgent bug fixes
- Periodic updates related to enhancements or new features

![QAT Version Releases](/img/media/image21.png)

_QAT Version Releases_

Most version releases will not require significant action from the user, except to refresh the QAT application prior to logging-in. QAT will prompt user that there is a new version of QAT on the login page:

![New QAT Version Released Prompt for Users](/img/media/image22.png)

_New QAT Version Released Prompt for Users_

If there is a major change to the structure of the QAT backend architecture, users may be required to upload their latest version to the server (see the [Upload](06-managing-programs-and-versions.md#upload) section for more information) to avoid losing data once the new version of QAT is released. The QAT Support Team (support@quantificationanalytics.org) will inform users well in advance if a program upload is required.

## E. Navigation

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

**Changing Language**
To ensure that QAT is adaptable to users around the world, the application displays text in four different languages: English, French, Portuguese, and Spanish. Users are encouraged to submit tickets if they would like to see a particular label translation improved. (*Note: Translations for application labels can be edited only by **application admins**. Instructions on how to do so can be found in the [translation section](13-annex-1-application-realm-administrator-manual.md#a-database-translation).*)

There are two ways to change the language displayed for the user:
1. Login Screen:
On the top right corner of the login screen, there is a drop-down menu from which users can select their
preferred language ahead of logging in. This will not only change the text once you are logged in to QAT but
it will also change the text displayed on the login screen.

![Login Screen Language Change](/img/media/image75.png)

_Login Screen Language Change_

**2. Within QAT:**
Once logged into QAT, the user may change the display language by clicking on the user profile icon on the top right corner of the screen, selecting the preferred language and then the tool will automatically update it's text/labels.

![In Tool Language Change](/img/media/image76.png)

_In Tool Language Change_

## F. Products in QAT

### 1. Forecasting Units

The smallest unit of measure used in QAT when forecasting demand (for example tablets, tests, or vials). Forecasting Units are always smaller than or equal to Planning Units.

### 2. Planning Units

A standardized product unit (such as a bottle of 30 tablets or a kit of 25 tests) used for supply planning, procurement, and inventory management in QAT.

### 3. Equivalency Units

A standardized unit that converts different product strengths or pack sizes into a common measure for comparison and aggregation in quantification.
