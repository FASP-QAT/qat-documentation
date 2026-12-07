---
id: forecasting-module-forecasting
title: "4. Tree Forecasts"
sidebar_label: "4. Tree Forecasts"
sidebar_position: 4
---

# 4. Tree Forecasts


Users can conduct a tree-based forecast if the necessary data for a consumption-based forecast is not available or not helpful in predicting future consumption. Tree forecasts flexibly accommodate all other forecast methods, such as morbidity, services, and demographic methods. Users can specify changes over time in a tree, either by directly specifying the rate of change or extrapolating from past data.

## A. Manage Tree

  <div style={{ margin: '20px 0' }}>
  <img src={require('@site/static/img/media/image253.png').default} alt="Figure 169: Manage Tree – Tree List (Right click to access actions)" style={{ width: '100%' }} />
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 169: Manage Tree – Tree List (Right click to access actions)</p>
  </div>

**Purpose:** Enable users to:
1. View a list of their existing trees
2. Edit an existing tree by clicking any row
3. Right click on a row to
   - **Duplicate existing trees:** Users may also duplicate an existing tree to another program. Users must have access to both programs and have both downloaded to their local computer to duplicate across.
   - **Delete existing trees:** There will be a confirmation screen, but this action is thereafter irreversible. However, if you accidentally delete a tree, you can re-download a program if the deleted tree has been backed up to the server.
   - **Tree Table:** This allows user to edit the selected tree in the [Tree Table](#tree-table) screen
4. Add a new tree to a downloaded program by clicking on the 'Create or Select' dropdown in the top right corner of the screen. New trees can be built:
   - manually - select '+ Draw Your Own Tree'
   - from a tree template - select the name of the desired template. If a user would like to see a tree template added to QAT that does not exists and it would benefit the QAT community, they can submit a change request to the [QAT Ticketing Helpdesk System](05-getting-started.md#qat-helpdesk-and-tickets).

*Note: [Forecast Viewers](15-annex-3-user-role-matrix.md) can view any tree that has been uploaded to the server and they have access to; however, only Forecast Users/Admins will be able to create and edit/update trees.*

**Using this screen:**
- A forecast program must first be downloaded to build or edit a tree
- Before building and editing a tree, first add the forecast program’s planning units in the ‘Update Planning Units’ screen.
- **Building a tree similar to an existing tree?**
  - Same structure, different numbers: Build only one tree, and use the [scenario](#c-scenarios) feature.
  - Slightly different structure: Duplicate an existing tree by right clicking on a row and selecting “Duplicate Tree.” Note: If you want to duplicate an existing tree from another program, you must have both programs downloaded, then you can duplicate from one program to another program.
- **Want to start from a template instead?** See [Tree Template](#a-tree-templates) section
- Users can also delete trees by right clicking on a row and selecting “Delete Tree.”

### 1. Node Types & Functions

Building the Tree: The forecast tree is built from the top down, using different types of “nodes”. See the Node Types and Node Actions below. Each forecast tree must start with either an Aggregation node or a Number node, and include one or more Planning Unit nodes, which form the forecast output.

Node Actions:
- <img src={require('@site/static/img/media/image254.png').default} alt="Delete" style={{ width: '20px', height: '20px', verticalAlign: 'middle', marginRight: '4px' }} /> **Delete:** Deletes the selected node and all its children.
- <img src={require('@site/static/img/media/image255.png').default} alt="Copy/Move" style={{ width: '20px', height: '20px', verticalAlign: 'middle', marginRight: '4px' }} /> **Copy/Move:** Copies or moves the selected node and all children under the node. The user can select the destination.
- <img src={require('@site/static/img/media/image256.png').default} alt="Add Branch Template" style={{ width: '20px', height: '20px', verticalAlign: 'middle', marginRight: '4px' }} /> **Add Branch Template:** Adds a tree template as a branch below the chosen node.
- <img src={require('@site/static/img/media/image257.png').default} alt="Add" style={{ width: '20px', height: '20px', verticalAlign: 'middle', marginRight: '4px' }} /> **Add:** Adds a child to the selected node.
- <img src={require('@site/static/img/media/image258.png').default} alt="Collapse/Expand" style={{ width: '20px', height: '20px', verticalAlign: 'middle', marginRight: '4px' }} /> **Collapse/Expand:** Collapse/Expands the current node and all its children. Users can also hover over the dot to choose which node to expand and click once to expand that node and all it’s children. Additionally, there is a “Collapse Tree” checkbox at the top of the Build Trees screen that will collapse every node except for the top node.

  <div style={{ margin: '20px 0' }}>
  <img src={require('@site/static/img/media/image260.png').default} alt="Figure 170: Example of a Collapsed Forecasting Tree" style={{ width: '100%' }} />
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 170: Example of a Collapsed Forecasting Tree</p>
  </div>

Node Types:

<table style={{ width: '100%', borderCollapse: 'collapse', marginBottom: '10px' }}>
  <thead>
    <tr style={{ backgroundColor: '#f2f2f2' }}>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'left' }}><strong>Node Type</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'left' }}><strong>Value</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'left' }}><strong>Potential Children</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'left' }}><strong>Advanced Functionality</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Aggregation ∑</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>Sum of children nodes.</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>∑ or Number</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>-</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Number #</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>Defined at this node</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>% or <img src={require('@site/static/img/media/image279.png').default} alt="FU" style={{ width: '16px', verticalAlign: 'middle' }} /></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>⇅, <img src={require('@site/static/img/media/image262.png').default} alt="Transfer" style={{ width: '16px', verticalAlign: 'middle' }} />, <img src={require('@site/static/img/media/image264.png').default} alt="Extrapolation" style={{ width: '16px', verticalAlign: 'middle' }} />, <img src={require('@site/static/img/media/image270.png').default} alt="Seasonality" style={{ width: '16px', verticalAlign: 'middle' }} /></td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Percentage %</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>Percentage of the parent.</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>% or <img src={require('@site/static/img/media/image279.png').default} alt="FU" style={{ width: '16px', verticalAlign: 'middle' }} /></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>⇅, <img src={require('@site/static/img/media/image262.png').default} alt="Transfer" style={{ width: '16px', verticalAlign: 'middle' }} /></td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Funnel <img src={require('@site/static/img/media/image266.png').default} alt="Funnel" style={{ width: '16px', verticalAlign: 'middle' }} /></strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>Sum of linked source nodes (<img src={require('@site/static/img/media/image262.png').default} alt="Link" style={{ width: '16px', verticalAlign: 'middle' }} />)</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>% or <img src={require('@site/static/img/media/image279.png').default} alt="FU" style={{ width: '16px', verticalAlign: 'middle' }} /></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>-</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Forecasting Unit <img src={require('@site/static/img/media/image279.png').default} alt="FU" style={{ width: '16px', verticalAlign: 'middle' }} /></strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>
        Percentage of the parent and forecasting unit parameters. Can be two different use types:
        <ul style={{ listStyleType: 'circle', paddingLeft: '20px', margin: '4px 0' }}>
          <li><img src={require('@site/static/img/media/image268.png').default} alt="Continuous" style={{ width: '16px', verticalAlign: 'middle', marginRight: '4px' }} /><strong>Continuous</strong></li>
          <li><img src={require('@site/static/img/media/image269.png').default} alt="Discrete" style={{ width: '16px', verticalAlign: 'middle', marginRight: '4px' }} /><strong>Discrete</strong></li>
        </ul>
      </td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><img src={require('@site/static/img/media/image261.png').default} alt="PU" style={{ width: '16px', verticalAlign: 'middle' }} /></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>⇅, <img src={require('@site/static/img/media/image262.png').default} alt="Transfer" style={{ width: '16px', verticalAlign: 'middle' }} /></td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Planning Unit <img src={require('@site/static/img/media/image261.png').default} alt="PU" style={{ width: '16px', verticalAlign: 'middle' }} /></strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>Percentage of the parent and planning unit parameters.</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>-</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>⇅, <img src={require('@site/static/img/media/image262.png').default} alt="Transfer" style={{ width: '16px', verticalAlign: 'middle' }} /></td>
    </tr>
  </tbody>
</table>

Node Attributes:
- **∑ Aggregation node-specific attributes:** none – it is defined by the sum of its children. For example, if there are two children nodes below the Aggregation node equal to 50 and 100, QAT would automatically add these numbers to define the Aggregation node: 50 (child) + 100 (child) = 150 (Aggregation parent).
- **# Number node-specific attributes:**
  - **Node Unit:** dropdown consisting of either patient, client, customer, people, or unit
  - **Month:** choose the month/year this data was reported from. For example, if a user wants to define a number node as Country Population and the data is from January 2020, the node month should be Jan. 2020.
  - **Node Value:** Define the number value for this node. For example, if the Country Population in January 2020 is 500,000, the node value should be 500,000. If this value changes over time, users can utilize the [Modeling/Transfer](#d-modelingtransfers) tab to specify the change.
- **% Percentage node-specific attributes:**
  - **Node Unit:** dropdown consisting of either patient, client, customer, people, or unit
  - **Month:** choose the month/year this data was reported from. Typically, this will be the start month/year of the forecast.
  - **Percentage of Parent:** define the percentage of the parent node. For example, if half of the parent number node, Country Population, are female, the percentage of parent would be 50%.
  - **Parent Value for Month:** non-editable and provided only as a reference.
  - **Node Value:** auto-calculated by QAT based on the percentage defined by the user and the parent value. This field is non-editable.
- <img src={require('@site/static/img/media/image279.png').default} alt="FU" style={{ width: '18px', verticalAlign: 'middle', marginRight: '4px' }} /> **Forecasting Unit node-specific attributes:**
  - **Month:** choose the month/year this data was reported from. Typically, this will be the start month/year of the forecast.
  - **Percentage of Parent:** define the percentage of the parent node.
  - **Parent Value for Month:** non-editable and provided only as a reference.
  - **Percentage of Parent Value for Month:** non-editable and provided only as a reference.
  - **Tracer Category:** dropdown that can be used to help narrow-down forecasting units, but will be auto-filled once the forecasting unit is chosen.
  - **Copy from Template:** advanced functionality, in which a user can utilize a [Usage Template](#c-usage-templates) to assist with building a tree efficiently. This dropdown is not required.
  - **Forecasting Unit:** dropdown of all available forecasting unit in user program. If a forecasting unit is not available in the dropdown, user should first add it to the [Update Planning Units](10-forecasting-module-program-data.md#d-planning-units) screen.
  - **Planning Unit:** dropdown filtered based on forecasting unit chosen. If there is only one planning unit associated with the forecasting unit, this field will automatically be pre-filled.
  - **Type of Use:**
    - <img src={require('@site/static/img/media/image269.png').default} alt="Discrete" style={{ width: '16px', verticalAlign: 'middle', marginRight: '4px' }} /> **Discrete:** Every _______ [parent node unit] requires _________ [forecasting unit of measure] __________ times per [day/week/month/year] for _____________ [day/week/month/year]
      - **Calculate (All in the First Month/Month-by-Month):** If selected “All in First Month,” QAT will frontload the total forecasted quantity to the node's start month. If selected “Month-by-Month,” QAT will calculate the quantity discretely month-by-month (see [Advanced Techniques](#f-advanced-techniques) for more information).
      - **Single Use (Yes/No):** allows user to determine if this forecasting unit is used over a specific period of time. If “yes” is selected, the length of time for discrete calculations is not needed.
    - <img src={require('@site/static/img/media/image268.png').default} alt="Continuous" style={{ width: '16px', verticalAlign: 'middle', marginRight: '4px' }} /> **Continuous:** Every _______ [parent node unit] requires _________ [forecasting unit of measure] every _______ [day/week/month/year]
  - **Lag in months:** used to detail if a forecasting unit is delayed or has a phased-product usage. See [Advanced Techniques](#f-advanced-techniques) for more information.
- <img src={require('@site/static/img/media/image261.png').default} alt="PU" style={{ width: '18px', verticalAlign: 'middle', marginRight: '4px' }} /> **Planning Unit node-specific attributes:** node automatically created when the forecasting unit is added to a tree. Most attributes in the add/edit node screen are non-editable and only for reference; however, a few can be updated based on specific circumstances:
  - **Month:** choose the month/year this data was reported from. Typically, this will be the start month/year of the forecast.
  - **Calculation Override:** users can choose to use QAT's auto-calculation for number of Planning Units by clicking “Yes” or manually input a value by clicking “No.” See [Advanced Techniques](#f-advanced-techniques) for more information.

  - *Percentage of Parent:* define the percentage of the parent node.

  - *Parent Value for Month:* non-editable and provided only as a reference.

  - *Percentage of Parent Value for Month:* non-editable and provided only as a reference.

  - *Tracer Category:* dropdown that can be used to help narrow-down forecasting units, but will be auto-filled once the forecasting unit is chosen.

  - *Copy from Template:* advanced functionality, in which a user can utilize a Usage Template to assist with building a tree efficiently. This dropdown is not required.

  - *Forecasting Unit:* dropdown of all available forecasting unit in user program. If a forecasting unit is not available in the dropdown, user should first add it to the ‘Update Planning Unit’ screen.

  - *Planning Unit:* dropdown filtered based on forecasting unit chosen. If there is only one planning unit associated with the forecasting unit, this field will automatically be pre-filled.

  - *Type of Use:*

    - **Discrete:** Every _______ [parent node unit] requires _________ [forecasting unit of measure] __________ times per [day/week/month/year] for _____________ [day/week/month/year]

      - *Calculate (All in the First Month/Month-by-Month):* If selected “All in First Month,” QAT will frontload the total forecasted quantity to the node's start month. If selected “Month-by-Month,” QAT will calculate the quantity discretely month-by-month (see Advanced Techniques for more information).

      - *Single Use (Yes/No):* allows user to determine if this forecasting unit is used over a specific period of time. If “yes” is selected, the length of time for discrete calculations is not needed.

    - **Continuous:** Every _______ [parent node unit] requires _________ [forecasting unit of measure] every _______ [day/week/month/year]

      - *Lag in months:* used to detail if a forecasting unit is delayed or has a phased-product usage. See Advanced Techniques for more information.

- **Planning Unit node-specific attributes:** node automatically created when the forecasting unit is added to a tree. Most attributes in the add/edit node screen are non-editable and only for reference; however, a few can be updated based on specific circumstances:

  - *Month:* choose the month/year this data was reported from. Typically, this will be the start month/year of the forecast.

  - *Calculation Override:* users can choose to use QAT's auto-calculation for number of Planning Units by clicking “Yes” or manually input a value by clicking “No.” See Advanced Techniques for more information.


  - *Percentage of Parent:* define the percentage of the parent node.

  - *Parent Value for Month:* non-editable and provided only as a reference.

  - *Percentage of Parent Value for Month:* non-editable and provided only as a reference.

  - *Tracer Category:* dropdown that can be used to help narrow-down forecasting units, but will be auto-filled once the forecasting unit is chosen.

  - *Copy from Template:* advanced functionality, in which a user can utilize a Usage Template to assist with building a tree efficiently. This dropdown is not required.

  - *Forecasting Unit:* dropdown of all available forecasting unit in user program. If a forecasting unit is not available in the dropdown, user should first add it to the ‘Update Planning Unit’ screen.

  - *Planning Unit:* dropdown filtered based on forecasting unit chosen. If there is only one planning unit associated with the forecasting unit, this field will automatically be pre-filled.

  - *Type of Use:*

    - **Discrete:** Every _______ [parent node unit] requires _________ [forecasting unit of measure] __________ times per [day/week/month/year] for _____________ [day/week/month/year]

      - *Calculate (All in the First Month/Month-by-Month):* If selected “All in First Month,” QAT will frontload the total forecasted quantity to the node's start month. If selected “Month-by-Month,” QAT will calculate the quantity discretely month-by-month (see Advanced Techniques for more information).

      - *Single Use (Yes/No):* allows user to determine if this forecasting unit is used over a specific period of time. If “yes” is selected, the length of time for discrete calculations is not needed.

    - **Continuous:** Every _______ [parent node unit] requires _________ [forecasting unit of measure] every _______ [day/week/month/year]

      - *Lag in months:* used to detail if a forecasting unit is delayed or has a phased-product usage. See Advanced Techniques for more information.

- **Planning Unit node-specific attributes:** node automatically created when the forecasting unit is added to a tree. Most attributes in the add/edit node screen are non-editable and only for reference; however, a few can be updated based on specific circumstances:

  - *Month:* choose the month/year this data was reported from. Typically, this will be the start month/year of the forecast.

  - *Calculation Override:* users can choose to use QAT's auto-calculation for number of Planning Units by clicking “Yes” or manually input a value by clicking “No.” See Advanced Techniques for more information.

### 2. Building a Tree

  <div style={{ margin: '20px 0' }}>
  <img src={require('@site/static/img/media/image276.png').default} alt="Figure 171: Simple Forecasting Tree Example" style={{ width: '100%' }} />
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 171: Simple Forecasting Tree Example</p>
  </div>

#### a. Basics

Forecasting trees are built from the top-down using different types of [nodes](#a-node-types--functions). Each forecast tree must start with either an Aggregation node or a Number node, and include one or more Planning Unit nodes. Planning Unit nodes must be the child of a Forecasting Unit node. Thus, a user must have at least three levels of nodes (Aggregation/Number node, Forecasting Unit node, and Planning Unit node) to produce a forecast output.

****Steps for Building a Manual Tree:****
<ol style={{ listStyleType: 'decimal', paddingLeft: '20px' }}>
  <li style={{ marginBottom: '15px' }}>Download a program</li>
  <li style={{ marginBottom: '15px' }}>Navigate to the Forecasting Tree → Manage Tree screen</li>
  <li style={{ marginBottom: '15px' }}>In the top-right of the screen, click the blue ‘Create or Select’ dropdown and select ‘+ Draw your own tree’ from the dropdown</li>
  <li style={{ marginBottom: '15px' }}>
    Define the tree details, such as the forecasting method (demographic, morbidity, or services), tree name, and region.
    <ol type="a" style={{ paddingLeft: '20px', marginTop: '10px', listStyleType: 'lower-alpha' }}>
      <li style={{ marginBottom: '10px' }}>Once created, users can edit tree details by clicking on the <img src={require('@site/static/img/media/image277.png').default} alt="gear" style={{ width: '16px', verticalAlign: 'middle' }} /> icon next to the Tree dropdown.</li>
      <li>(optional) By clicking on the <img src={require('@site/static/img/media/image277.png').default} alt="gear" style={{ width: '16px', verticalAlign: 'middle' }} /> icon next to the Scenario dropdown, users can add, edit, and delete tree scenarios. For more information, see <a href="#c-scenarios">Scenarios</a> in the section below.</li>
    </ol>
  </li>
  <li style={{ marginBottom: '15px' }}>By default, QAT will begin with a number node with a value of zero on Level 0. Click on this default node to edit/update the node.</li>
  <li style={{ marginBottom: '15px' }}>
    Add a new node (child) below the parent node by clicking on <img src={require('@site/static/img/media/image257.png').default} alt="Add" style={{ width: '16px', verticalAlign: 'middle' }} /> and choosing the appropriate Node Type. Based on the parent, QAT will automatically filter which <a href="#a-node-types--functions">child node types</a> are available. QAT will add the new node under the same parent and to the right of any existing nodes. Continue to add nodes based on available data until ending with a Forecasting Unit node and its associated Planning Unit node.
    <ol type="a" style={{ paddingLeft: '20px', marginTop: '10px', listStyleType: 'lower-alpha' }}>
      <li style={{ marginBottom: '10px' }}>To delete a node, simply click the <img src={require('@site/static/img/media/image254.png').default} alt="delete" style={{ width: '16px', verticalAlign: 'middle' }} /> icon, but note that this will also delete the child nodes under the one being deleted.</li>
      <li style={{ marginBottom: '10px' }}>
        To copy or move a node, click on the <img src={require('@site/static/img/media/image255.png').default} alt="copy/move" style={{ width: '16px', verticalAlign: 'middle' }} /> icon. In the pop-up, review or select where you want the node to be copied or moved to – the tree, the level of the parent, and the parent.
        <ul style={{ listStyleType: 'circle', paddingLeft: '20px', marginTop: '10px' }}>
          <li style={{ marginBottom: '5px' }}>For copying, QAT will select the same location as the original node by default</li>
          <li style={{ marginBottom: '5px' }}>For moving, QAT will select the same tree as the original node by default</li>
          <li style={{ marginBottom: '5px' }}>The entire branch (including all child nodes) will be moved/copied.</li>
          <li>Use the checkbox to select if you want to include modeling or not. Note: Transfers are never copied/moved.</li>
        </ul>
      </li>
      <li style={{ marginBottom: '10px' }}>
        As a validation feature, QAT will flag a Planning Unit (PU) node with a red border under two circumstances: 1) if a user has added a Forecasting Unit (FU) and PU, and later changes the FU and mistakenly forgets to also change to the correct corresponding PU, or 2) if a user creates a tree from a tree template which has PUs, but the user does not have those PUs in their program.
        <div style={{ margin: '20px 0' }}>
          <img src={require('@site/static/img/media/image280.png').default} alt="Red Border Nodes" style={{ width: '100%' }} />
        </div>
        To correct this, users can click on the PU node and choose the appropriate PU from the dropdown list.
        <div style={{ margin: '20px 0' }}>
          <img src={require('@site/static/img/media/image281.png').default} alt="PU Dropdown Selection" style={{ width: '100%' }} />
        </div>
      </li>
      <li>Tip: users can “clean-up” their tree by clicking any of the checkboxes available (Hide Planning Unit, Hide Forecasting Unit and Planning Unit, or Hide Tree Validation) at the top of the tree.</li>
    </ol>
  </li>
  <li style={{ marginBottom: '15px' }}>(optional) Users can insert a tree template within the body of their tree by clicking the <img src={require('@site/static/img/media/image256.png').default} alt="branch template" style={{ width: '16px', verticalAlign: 'middle' }} /> icon to add a branch template. This branch will be added below the current node as a child. This improves the efficiency of adding multiple batches of nodes (a branch) that are the same or similar across an existing tree or a new tree by utilizing templates. For more information on branch templates, refer to <a href="#b-branch-templates">Branch Templates</a>.</li>
  <li style={{ marginBottom: '15px' }}>
    (optional) Click on the tree levels (dark blue rectangular boxes on the left of the tree) to:
    <ul style={{ listStyleType: 'disc', paddingLeft: '20px', marginTop: '10px' }}>
      <li style={{ marginBottom: '5px' }}>Name the levels of a tree. This will make a tree easier to read and will be used in the dropdowns and axis of the Modeling Validation screen.</li>
      <li>Reorder branches of your tree as desired by using the up and down arrows to indicate the left-to-right position of the branches. If the list is long, use the “see children of” dropdown to filter the nodes.</li>
    </ul>
    <div style={{ margin: '20px 0' }}>
      <img src={require('@site/static/img/media/image282.png').default} alt="Level Details" style={{ width: '100%' }} />
    </div>
  </li>
  <li style={{ marginBottom: '15px' }}>
    QAT trees are automatically saved to the local computer (for saving a tree to the server, please see [Upload Version](06-managing-programs-and-versions.md#c-upload)). The quantities that appear in the nodes are also automatically calculated as a tree changes; however, if QAT is running slow while editing the tree, users can uncheck the “Auto-Calculate” box to stop the backend auto-calculations. To manually see the updated calculations after each edit, users will need to click the <img src={require('@site/static/img/media/image283.png').default} alt="calculate" style={{ width: '16px', verticalAlign: 'middle' }} /> icon.
    <ol type="a" style={{ paddingLeft: '20px', marginTop: '10px', listStyleType: 'lower-alpha' }}>
      <li style={{ marginBottom: '10px' }}>Users can download their trees as PDFs to share with stakeholders by clicking on the <img src={require('@site/static/img/media/image284.png').default} alt="PDF" style={{ width: '16px', verticalAlign: 'middle' }} /> icon.</li>
      <li>Users can download an outline form of their tree to double check the Sum of Children validation, node values, and their nodes by clicking on the <img src={require('@site/static/img/media/image285.png').default} alt="outline" style={{ width: '16px', verticalAlign: 'middle' }} /> icon.</li>
    </ol>
  </li>
  <li style={{ marginBottom: '15px' }}>
    (optional) To batch edit values in a tree, user can use the Tree Table screen, which is accessible via a link at the top left of the Manage Tree – Build Trees screen.
    <ul style={{ listStyleType: 'disc', paddingLeft: '20px', marginTop: '10px' }}>
      <li style={{ marginBottom: '5px' }}>On the Tree Tables screen,</li>
      <li style={{ marginBottom: '5px' }}>The dropdowns at the top of the screen should be prepopulated with the same program, tree, scenario, and display date as previously selected, but users can update the dropdowns as needed before making edits.</li>
      <li style={{ marginBottom: '5px' }}>Nodes are grouped by node type on different tabs. Navigate to the node(s) you want to edit by using the tabs</li>
      <li style={{ marginBottom: '5px' }}>Made edits to any node values by editing the table cells.</li>
      <li style={{ marginBottom: '5px' }}>See the example and screenshot in Figure 172</li>
      <li style={{ marginBottom: '5px' }}>Note that while the Tree Tables screen is helpful for editing the values of multiple nodes efficiently, the Tree Tables screen does not allow for editing for the tree structure. Please use the Manage Tree – Build Trees screen to add, delete, copy or move nodes.</li>
      <li>Upon returning to the Build Tree screen, users may need to click the <img src={require('@site/static/img/media/image283.png').default} alt="calculate" style={{ width: '16px', verticalAlign: 'middle' }} /> icon to see updated values.</li>
    </ul>
  </li>
</ol>

  <div style={{ margin: '20px 0' }}>
  <img src={require('@site/static/img/media/image286.png').default} alt="Figure 172: Accessing and Using Tree Table Screen" style={{ width: '100%' }} />
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 172: Accessing and Using Tree Table Screen</p>
  </div>


While the tree structure stays constant throughout time, node percentages and values can change over time. Use the date dropdown to view the tree at any month. The three functionalities below are available in each node and allow the user to control how nodes change over time:

- **⇅ Modeling:** Allows user to specify the exact rate of change
- <img src={require('@site/static/img/media/image262.png').default} alt="Transfer" style={{ width: '16px', verticalAlign: 'middle', marginRight: '4px' }} /> **Transfer:** Allows users to link two nodes together – so the decrease from the source node is linked to the increase of the destination node. Useful for transitions.
- <img src={require('@site/static/img/media/image264.png').default} alt="Extrapolation" style={{ width: '16px', verticalAlign: 'middle', marginRight: '4px' }} /> **Extrapolation:** Allows users to use historical data to extrapolate future change.

For more information and specific examples of changes over time, see [Modeling/Transfers](#d-modelingtransfers).

#### b. Copy/Move/Reorder

#### c. Tree Table

#### d. Scenarios

**Using Scenarios:** Scenarios are used to model different values for the same tree. Scenarios are useful when users would like to analyze the outcome of different changes over time (ex: national target vs. status quo, different levels of seasonality, transitioning planning units at different rates, etc.), but would like to keep the same base structure. To create a tree with different structures (e.g. different regimens, different methodologies), it is recommended to create another tree (tip: utilize the duplicate tree function!). To add, edit, delete or inactivate a scenario, use the <img src={require('@site/static/img/media/image277.png').default} alt="gear" style={{ width: '16px', verticalAlign: 'middle' }} /> icon next to the scenario dropdown. Use the scenario dropdown to select which scenario to view and edit.

<table style={{ width: '100%', borderCollapse: 'collapse', marginBottom: '10px' }}>
  <thead>
    <tr style={{ backgroundColor: '#f2f2f2' }}>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'left' }}><strong>Fixed for All Scenarios</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'left' }}><strong>Unique to each Scenario</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>Tree structure</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>Node value</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>Node Title</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>Month</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>Node Type</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>Notes</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>Modeling/Transfer/Extrapolation</td>
    </tr>
  </tbody>
</table>

*Notes:*
- By default, only active scenarios are shown. To view inactive scenarios, click the <img src={require('@site/static/img/media/image277.png').default} alt="gear" style={{ width: '16px', verticalAlign: 'middle' }} /> icon next to the scenario dropdown, followed by “Show Inactive”
- Users can choose different tree-scenario combinations for each Planning Unit in the [Compare and Select](12-forecasting-module-reports-and-outputs.md#9a-compare-and-select) screen.

### 3. Changes Over Time

#### a. Modeling

**Purpose:** If a node changes over time, a user can utilize the Modeling/Transfer tab to model growth/loss within a single node or a transfer from one node to another. Note that this functionality is only available for Number (#) Nodes and Percentage (%) Nodes (including Forecasting Units and Planning Units). User can still use the tab to view monthly data for Aggregation and Funnel nodes.

**Using this tab:**
Users can manually enter any desired changes over time (growth/loss/transfer) in the top table, or they can utilize the Modeling Calculator for calculating the monthly rate of change (see ‘Modeling Calculator’ section below for more information). Each entry must be added as separate rows per change in the top table (ie. a node cannot grow and transfer in one data entry row – these must be two separate rows).

#### b. Transfers

- **Rules for Transfer Nodes:**
  - Number nodes can only transfer to other number nodes and must belong to the same level.
  - Percentage nodes can only transfer to other percentage nodes and must belong to the same parent.
  - Transfers are always negative from the source node and positive to the destination node.
  - Extrapolation is not allowed on a node that also has a transfer, whether that be to/from another node.

**Modeling Types:**

<table style={{ width: '100%', borderCollapse: 'collapse', marginBottom: '10px' }}>
  <thead>
    <tr style={{ backgroundColor: '#f2f2f2' }}>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'left' }}><strong>Modeling Type</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'left' }}><strong># Node Calculation</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'left' }}><strong>% Node Calculation</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Linear (#)</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>+/- a static number each month</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>N/A</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Linear (%)</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>+/- a static percentage each month, calculated based on the starting month</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>N/A</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Exponential (%)</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>+/- a percentage each month, calculated on the previous month as a rolling percentage</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>N/A</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Linear (% point)</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>N/A</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>+/- a static percentage each month (e.g. if the starting month is 30% and the change is +1% each month, next month is 31%, the next is 32%, and so on)</td>
    </tr>
  </tbody>
</table>

**Seasonality & Manual Changes:**

Click on **“Show Monthly Data”** to show a table & graph with the node value across time

  - This feature is helpful to see how modelling and transfer inputs affect the monthly data in both a graphical and tabular form.
  - In the tabular data, users may add a manual change for a specific month or input a seasonality index percentage (only available for # and % nodes), as needed.
  - Enter a positive % for an increased value in this month or a negative value for a decreased value. For example, 20% indicates that this month's value is 20% over the non-seasonal value (or 120%), whereas -20% indicates that it is 20% under the non-seasonal value (or 80%).
  - For percentage nodes, QAT first calculates the seasonalized value of the percentage before then calculating the value of the node by multiplying the seasonalized percentage and the parent value. In Figure 174, the example show how the unseasonalized percentage of 50% becomes 60% after it’s seasonalized.

  <div style={{ margin: '20px 0' }}>
  <img src={require('@site/static/img/media/image288.png').default} alt="Figure 173: Seasonality in a number node" style={{ width: '100%' }} />
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 173: Seasonality in a number node</p>
  </div>

  <div style={{ margin: '20px 0' }}>
  <img src={require('@site/static/img/media/image289.png').default} alt="Figure 174: Seasonality in a percentage node" style={{ width: '100%' }} />
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 174: Seasonality in a percentage node</p>
  </div>

  - If a user checks “Manual Change affects future month,” the manual amount added to the end of the month will carry over to the beginning of the next month.
  - If neither of these fields are relevant, users can uncheck “Show manual change” or “Show seasonality & manual change” to hide these columns.

**Modeling Examples:**

<ul style={{ listStyleType: 'disc', paddingLeft: '20px' }}>
  <li style={{ marginBottom: '15px' }}>
    <strong>Simple Growth</strong> (linear #) - the example below shows a population growth each month by 500/month from January 2022 to December 2024.
    <div style={{ margin: '20px 0' }}>
      <img src={require('@site/static/img/media/image290.png').default} alt="Simple Growth (linear #)" style={{ width: '100%' }} />
    </div>
  </li>
  <li style={{ marginBottom: '15px' }}>
    <strong>Simple Loss</strong> (linear #) - the example below shows attrition each month by 100/month from January 2022 to December 2024. QAT utilizes a negative number to denote a decrease or loss.
    <div style={{ margin: '20px 0' }}>
      <img src={require('@site/static/img/media/image291.png').default} alt="Simple Loss (linear #)" style={{ width: '100%' }} />
    </div>
  </li>
  <li style={{ marginBottom: '15px' }}>
    <strong>Simple Growth</strong> (linear %) - the example below shows a steady population growth each month by 2% from January 2022 to December 2024. QAT has calculated this change to be increasing the population by 108.64 each month.
    <div style={{ margin: '20px 0' }}>
      <img src={require('@site/static/img/media/image292.png').default} alt="Simple Growth (linear %)" style={{ width: '100%' }} />
    </div>
  </li>
  <li style={{ marginBottom: '15px' }}>
    <strong>Simple Growth</strong> (exponential %) - the example below shows a population growth each month by 1% from January 2022 to December 2024. Because the growth is exponential, the change differs each month.
    <div style={{ margin: '20px 0' }}>
      <img src={require('@site/static/img/media/image293.png').default} alt="Simple Growth (exponential %)" style={{ width: '100%' }} />
    </div>
    <ul style={{ listStyleType: 'circle', paddingLeft: '20px', marginTop: '10px' }}>
      <li style={{ marginBottom: '5px' }}>QAT calculates this change to be 54.32 in Jan-22 month,</li>
      <li style={{ marginBottom: '5px' }}>QAT calculates this change to be 54.86 in Feb-22 month, and</li>
      <li>QAT calculates this change to be 55.41 in Mar-22</li>
    </ul>
  </li>
  <li style={{ marginBottom: '15px' }}>
    <strong>Multi-year Loss</strong> - the example below shows a different rate of attrition (loss) each year. Year 1 (January 2022 to December 2022) decreases the population by 1% or 54.32 each month, Year 2 (January 2023 to December 2023) decreases the population by 2% or 95.6 each month, etc. QAT utilizes a negative number to denote a decrease or loss.
    <div style={{ margin: '20px 0' }}>
      <img src={require('@site/static/img/media/image294.png').default} alt="Multi-year Loss" style={{ width: '100%' }} />
    </div>
  </li>
  <li style={{ marginBottom: '15px' }}>
    <strong>Transfer</strong> - the example below shows a transfer of 250 patients each month for one year, January 2022 to December 2022, from the current node (Adults 1st Line) to another node (Adults 2nd Line). This transfer will also appear on the other node (Adults 2nd Line) greyed-out to signify a non-editable change.
    <div style={{ margin: '20px 0' }}>
      <img src={require('@site/static/img/media/image295.png').default} alt="Transfer" style={{ width: '100%' }} />
    </div>
  </li>
</ul>

**<img src={require('@site/static/img/media/image287.png').default} alt="calculator" style={{ width: '16px', verticalAlign: 'middle', marginRight: '8px' }} /> Modeling Calculator:**

Click on the modeling calculator <img src={require('@site/static/img/media/image287.png').default} alt="calculator" style={{ width: '16px', verticalAlign: 'middle' }} /> if you need assistance to calculate the monthly rate of change. The modeling calculator **Ending Value/Change** is available for all nodes except **Aggregation Nodes**, and the modeling calculator **Annual Target** is only available for **Number Nodes**. Begin by select a **Modeling Type** (Linear #, Linear %, or Exponential %), and then a **Target Type** (Ending Value/Change or Annual Target):

<ul style={{ listStyleType: 'disc', paddingLeft: '20px' }}>
  <li style={{ marginBottom: '15px' }}>
    <strong>Ending Value/Change</strong>: Use this if you have target value (non-cumulative) or total desired change over a specific period, rather than a known monthly rate of change.
    <ol style={{ paddingLeft: '20px', marginTop: '10px' }}>
      <li style={{ marginBottom: '10px' }}>The <strong>Start Date</strong> and <strong>Target Date</strong> will be filled in based on the original inputs for Start date and End date in the modeling table, which are by default, based on the forecast period. The user can change these if desired. These two dates will flow back into the modeling table.</li>
      <li style={{ marginBottom: '10px' }}>The <strong>Start Value</strong> is the node value at beginning of the month for the <strong>Start Date</strong>, as calculated by QAT. In other words, the <strong>Start Value</strong> is the node value before any modeling changes occur. This field is calculated and cannot be directly changed by the user. If the <strong>Start Date</strong> is the month after the “Month” on the <strong>Node Data</strong> tab, then the <strong>Start Value</strong> is equal to the "Node Value” provided by the user on the <strong>Node Data</strong> tab.</li>
      <li style={{ marginBottom: '10px' }}><strong>Period</strong> is calculated as <strong>Target Date</strong> - <strong>Start Date</strong> (in months). This value is not displayed in the front-end of QAT, but is used in the formulas below.</li>
      <li style={{ marginBottom: '10px' }}>Based on the available data or assumptions, enter data in **one** of the following fields: <strong>Target Ending Value</strong>, <strong>Target Change (%)</strong> or <strong>Target Change (#)</strong></li>
      <li style={{ marginBottom: '10px' }}>After an input is developed, the other fields will be automatically populated, as well the final <strong>'Calculated Month-on-Month Change'</strong>.</li>
      <li>When user clicks 'Accept', the <strong>Monthly Change (% or #)</strong> will be populated back in the main modeling table, based on the formulas below. All negative changes will be displayed as “decrease” and positive changes displayed as “increase”, with the number shown in absolute value.</li>
    </ol>
  </li>
</ul>

If user enters **Target Ending Value:**

<table style={{ width: '100%', borderCollapse: 'collapse', marginBottom: '15px' }}>
  <thead>
    <tr style={{ backgroundColor: '#f2f2f2' }}>
      <th style={{ border: '1px solid #ddd', padding: '8px' }}></th>
      <th style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Linear (%)</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Linear (#)</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Exponential (%)</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Target Change (%)</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>(Target Ending Value - Start Value) / Start Value</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>-</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>-</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Target Change (#)</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>-</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>Target Ending Value - Start Value</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>-</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Calculated Month-on-Month Change</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>(Target Ending Value - Start Value) / Period</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>-</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>-</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Monthly Change (%)</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>(((Target Ending Value - Start Value) / Period) / Start Value) * 100</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>-</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>((Target Ending Value / Start Value) ^ (1 / Period) - 1) * 100</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Monthly Change (#)</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>-</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>Change (#) / Period</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>-</td>
    </tr>
  </tbody>
</table>

If user enters **Target Change (%):**

<table style={{ width: '100%', borderCollapse: 'collapse', marginBottom: '15px' }}>
  <thead>
    <tr style={{ backgroundColor: '#f2f2f2' }}>
      <th style={{ border: '1px solid #ddd', padding: '8px' }}></th>
      <th style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Linear (%)</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Linear (#)</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Exponential (%)</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Target Ending Value</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>Start Value + (Start Value * Target Change (%)/100)/100</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>-</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>-</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Target Change (#)</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>-</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>Target Ending Value - Start Value</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>-</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Calculated Month-on-Month Change</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>(Start value * Target Change (%)) / 100 / Period</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>-</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>-</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Monthly Change (%)</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>(((Target Ending Value - Start Value) / Period) / Start Value) * 100</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>-</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>((Target Ending Value / Start Value) ^ (1 / Period) - 1) * 100</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Monthly Change (#)</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>-</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>Target Change (#) / Period</td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>-</td>
    </tr>
  </tbody>
</table>

If user enters **Target Change (#):**

<table style={{ width: '100%', borderCollapse: 'collapse', marginBottom: '15px' }}>
  <thead>
    <tr style={{ backgroundColor: '#f2f2f2' }}>
      <th style={{ border: '1px solid #ddd', padding: '8px' }}></th>
      <th style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Linear (#)</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Target Ending Value</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>Start Value + Target Change (#)</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Change (%)</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>(Target Ending Value - Start Value) / (Start Value * 100)</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Calculated Month-on-Month Change</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>Target Change (#)/ Period</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Monthly Change (#)</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>Target Change (#) / Period</td>
    </tr>
  </tbody>
</table>

- **Annual Target:** Use this if you have target values (cumulative over a year). Instead of simply dividing annual targets by 12, which creates a stairstep pattern that is, the calculator will help provide a smooth forecast.

  <div style={{ margin: '20px 0' }}>
    <img src={require('@site/static/img/media/image297.png').default} alt="Annual Target Graph" style={{ width: '100%' }} />
  </div>

  <ol style={{ listStyleType: 'decimal', paddingLeft: '20px' }}>
    <li style={{ marginBottom: '10px' }}>
      Select the first month of your target and the number of years of targets available.
      <ul style={{ listStyleType: 'square', paddingLeft: '20px', marginTop: '5px' }}>
        <li>QAT will autofill in the yearly rows in the table based on the chosen first month of target, assuming targets are for 12-month periods.</li>
      </ul>
    </li>
    <li style={{ marginBottom: '10px' }}>In the table, enter figures for the year before the target (the actual) and each target year.</li>
    <li style={{ marginBottom: '10px' }}>After data entry, click “Calculate” (see below for calculation approach and formulas).</li>
    <li style={{ marginBottom: '10px' }}>Review the differences between the desired targets and the QAT calculated numbers. If differences are large, consider if the rate of change follows a linear or exponential pattern and change the **Modeling Type** (Linear #, Linear %, or Exponential %) and re-calculate if needed.</li>
    <li>
      When user clicks “Accept,” QAT populates the calculated values in two places:
      <ul style={{ listStyleType: 'square', paddingLeft: '20px', marginTop: '5px' }}>
        <li style={{ marginBottom: '5px' }}>Node Value tab - Starting Month and Starting Value</li>
        <li>Modeling/Transfer tab – one row is created per 12-month period after the Starting Value. Note that these are not the same periods as the Target Years (see below).</li>
      </ul>
    </li>
  </ol>

**Annual Target Calculation Approach:** QAT assumes that 1/12th of the annual actual value was achieved in the midpoint of the actual year, and 1/12th of the annual targets will be reached by the midpoint each target year. QAT then effectively interpolates between those midpoints by calculating a linear or exponential monthly rate of change. This monthly rate of change is then applied to both years - the second half of the first year and the first half of the second year. To achieve this, QAT calculates the following fields:

<table style={{ width: '100%', borderCollapse: 'collapse', marginBottom: '10px' }}>
  <thead>
    <tr style={{ backgroundColor: '#f2f2f2' }}>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'left' }}><strong>Field</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'left' }}><strong>Explanation / Formula</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Annual Change (%)</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>
        Change from previous year. Calculated for each year after the first year.<br/>
        = (Current Year Value - Previous Year Value) / (Previous Year Value)
      </td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Monthly Change (%) / Monthly Change (#)*</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>
        Exponential Rate = (Year 2 Value/Year 1 Value)^ (1/12) -1<br/>
        Linear Rate = Annual Change / 12
      </td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Node Month**</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>= n-7, where n is the first month of the target.</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Node Value**</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>
        Assumed to be the first value (the actual value) provided by the user divided by 12, since this is assumed to be the midpoint of the year.<br/>
        = Year Value/12
      </td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Calculated Total</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>Beginning with the Node Month and Node Value, and applying the Monthly Change (% or #), QAT calculates each monthly value, then provides sums the values across 12-month periods.</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Difference (Target vs Calculated, #)</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>
        Calculated for each year after the first Actual year. This difference will be large if the annual change varies significantly between years.<br/>
        = Calculated Total – Target
      </td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Difference (Target vs Calculated, %)</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}>
        Calculated for each year after the first Actual year. This difference will be large if the annual change varies significantly between years.<br/>
        = (Calculated Total - Target) / Target.
      </td>
    </tr>
  </tbody>
</table>

<p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '5px' }}>
  * These values don’t appear in the ‘Modeling Calculator’ section, but populate in the top modeling/transfer node table after user clicks “accept.”<br/>
  ** These values don’t appear in the ‘Modeling Calculator’ section, but populate into the main node fields after use clicks “accept.”
</p>

#### c. Extrapolation

**Purpose:** The extrapolation tab allows users to forecast future node values by extrapolating from past values. This functionality is only available for number nodes, and is similar to the ‘Extrapolation’ screen, but is conducted in a tree node instead. For a given node, users must choose between modeling/transfers or extrapolation, but cannot use both at the same time. More details on extrapolation methods can be found under [Extrapolation](#extrapolation).

**Using this tab:**

1. First, select the checkbox next to ‘Extrapolate’ in the Add/Edit Node.
2. Select ‘Show Data’.
3. In the table, enter any actual values and reporting rates for your past data. From this input, QAT will calculate adjusted historical values. If you need to change the period for data, change the start and end month at the top of the node under ‘Start Month for Historical Data’.
4. If there is missing data, use the green Interpolate button to fill in missing data. Interpolate can only be used if there is data on both sides of the month missing data.
5. (optional) Select which forecast method(s) you wish to display and update the extrapolation parameters.
6. Click “Extrapolate.” All selected forecasts will display in the main table and the graphs.

**NOTE:** The minimum values needed to get correct graphs and reports for the various features are below:

* TES, Holt-Winters: Needs at least 24 months of actual consumption data
* ARIMA: Needs at least 14 months of actual consumption data
* Moving Average, Semi-Averages, and Linear Regression: Needs at least 3 months of actual consumption data

7. (optional) In the table, add any manual changes (+/-). These changes are added or subtracted on top of the extrapolated values.
8. After reviewing the main table, the error table, and the graphs, select the desired forecast method at the bottom of the screen and click “Save.”
9. Note: If you change any inputs, you will be required to extrapolate again to update calculations, before selecting a new method.

### 4. Advanced Techniques

**Tips for specific use cases:**

- **Delayed or phased product usage?** Sometimes, the product consumption is delayed in relation to the other higher levels of the tree. In the relevant Forecasting Unit node, use the Lag field to indicate this delay.

  - For example, if the product usage will begin 2 months after the parent node dates, enter “2” in this field.
  - This field can also be used where the product switches over time – for example, if forecasting units A, B, and C are used in secession for two months at a time, you can set up your tree with Forecasting Unit A (discrete for 2 months, lag=0), Forecasting Unit B (discrete for 2 months, lag=2), Forecasting Unit C (discrete for 2 months, lag = 4).

#### a. Discrete Product Usage

- **Discrete product usage over a longer period of time? (first month forecasting vs. forecasting month-by-month):** QAT has the option to calculate discrete product usage in forecasting unit nodes in two ways:

  - by frontloading the discrete quantity consumed per patient in month 1 (choose "Calculate" = "All in the First Month") or
  - by disaggregating the discrete quantity consumed per patient by month (choose "Calculate" = "Month-by-Month").
  - By default, QAT will assume "All in the First Month" (frontloading); however, users have the option to select "Month-by-Month" for the alternative method. This alternative calculation could be useful for Planning Units (PUs) that have low consumption patterns over a period of time or if applying to a newly initiated patient group. For example, if a pregnant woman is required to take a nutritional supplement once/month for the duration of the pregnancy (nine months), by default QAT would calculate nine supplements in month 1 (frontloading). Without frontloading, QAT would calculate one supplement in month 1, one supplement in month 2, one supplement in month 3, and so forth.

Example calculation (All in the First Month vs. Month-by-Month) – no modeling applied:

o **All in the First Month:** There are 10 patients that require 1 bottle for treatment over the course of 6 months; thus, the # of Planning Units per patient = 6. When calculating “All in the First Month,” QAT will frontload the forecasted quantity and assume that all 60 bottles (10 patients * 6 bottles per patient) are forecasted each month.

<table style={{ width: '100%', borderCollapse: 'collapse', marginBottom: '10px' }}>
  <thead>
    <tr style={{ backgroundColor: '#f2f2f2' }}>
      <th style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Month</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Jan</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Feb</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Mar</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Apr</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>May</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Jun</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Jul</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Aug</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Sep</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Oct</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Nov</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Dec</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong># of Patients</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>10</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>10</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>10</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>10</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>10</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>10</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Total Forecasted</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>60</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>60</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>60</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>60</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>60</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>60</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
    </tr>
  </tbody>
</table>

<p style={{ fontStyle: 'italic', marginTop: '5px' }}>Total Forecasted in 6-month Period = 360 Bottles</p>

o **Month-by-Month:** There are 10 patients that require 1 bottle for treatment over the course of 6 months; thus, the # of Planning Units per patient = 6. With “Month-by-Month,” QAT will evenly distribute the forecasted quantity across the time period. Thus, QAT will assume that 10 bottles are forecasted in month 1 (10 patients * 1 bottle). In month 2, those same 10 patients will each return for another bottle, while a new patient group of 10 will also each need 1 bottle [(10 patients * 1 bottle) + (10 patients * 1 bottle)] for a total of 20 bottles forecasted in month 2, and so forth.

<table style={{ width: '100%', borderCollapse: 'collapse', marginBottom: '10px' }}>
  <thead>
    <tr style={{ backgroundColor: '#f2f2f2' }}>
      <th style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Month</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Jan</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Feb</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Mar</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Apr</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>May</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Jun</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Jul</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Aug</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Sep</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Oct</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Nov</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Dec</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong># of Patients</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>10</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>10</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>10</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>10</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>10</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>10</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Total Forecasted</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>10</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>20</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>30</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>40</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>50</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>60</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>50</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>40</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>30</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>20</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>10</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
    </tr>
  </tbody>
</table>

<p style={{ fontStyle: 'italic', marginTop: '5px' }}>
  Total Forecasted in 6-month Period = 160 Bottles<br/>
  Total Forecasted in 12-month Period = 360 Bottles
</p>

Example calculation (All in the First Month vs. Month-by-Month) – modeling applied:
o There are 10 patients that require 1 bottle for treatment over the course of 6 months; thus, the # of Planning Units per patient = 6. There is also an expected increase of 5 new patients per month. Using the logic above for calculating “All in the First Month” and “Month-by-Month,” QAT will calculate the following number of bottles to be dispensed over a 12-month period:

<table style={{ width: '100%', borderCollapse: 'collapse', marginBottom: '10px' }}>
  <thead>
    <tr style={{ backgroundColor: '#f2f2f2' }}>
      <th style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Month</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Jan</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Feb</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Mar</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Apr</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>May</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Jun</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Jul</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Aug</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Sep</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Oct</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Nov</strong></th>
      <th style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}><strong>Dec</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong># of Patients</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>10</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>15</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>20</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>25</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>30</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>35</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>All in the First Month</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>60</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>90</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>120</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>150</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>180</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>210</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
    </tr>
    <tr>
      <td style={{ border: '1px solid #ddd', padding: '8px' }}><strong>Month-by-Month</strong></td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>10</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>25</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>45</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>70</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>100</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>135</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>125</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>110</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>90</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>65</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>35</td>
      <td style={{ border: '1px solid #ddd', padding: '8px', textAlign: 'center' }}>0</td>
    </tr>
  </tbody>
</table>

<p style={{ fontStyle: 'italic', marginTop: '5px' }}>
  Total Forecasted (All in the First Month) = 810 Bottles<br/>
  Total Forecasted (Month-by-Month) = 810 Bottles
</p>

#### b. Target Calculator

- **Desire a specific value for number of Planning Units per patient?** A user can specify a specific value for number of Planning Units per unit* (discrete) or per unit* per month (continuous) by choosing “No” for “Use QAT's Autocalculation for # of Planning Units?” Unless overridden by a user, QAT will utilize the auto-calculation by default. (* In this case, unit could be patient, test, client, etc)

  - **Discrete Example:** If every 1 vial of bupivacaine is supposed to be used every 5 procedures, then the number of forecasting units / procedures is 0.2 vials. With a planning unit of 5 vials, QAT calculates that 0.2/5 = 0.04 planning units are used per procedure. However, a user can toggle the radio button to “No” and choose to override this with knowledge of actual usage rates and enter 0.05 planning units. Always add a note when you override QAT’s calculation.

    <div style={{ margin: '20px 0' }}>
    <img src={require('@site/static/img/media/image298.png').default} alt="Discrete Example Override" style={{ width: '100%' }} />
    </div>

  - **Continuous Example:** If a patient requires 1 tablet per day indefinitely of TLD 30-tablet bottle, QAT will calculate this as 30.4167/month or 1.0139/day to account for months that have 30 days, 31 days, 28 days, etc. However, a user may choose to toggle the radio button to “No” and choose to override this to 1 planning unit/month. provide the override value of 1. Always add a note when you override QAT’s calculation.

    <div style={{ margin: '20px 0' }}>
    <img src={require('@site/static/img/media/image299.png').default} alt="Continuous Example Override" style={{ width: '100%' }} />
    </div>

- **Repeating Forecasting usages?** If multiple Forecasting Unit nodes share the same settings, consider using the [Usage Template screen](#c-usage-templates) to save your common usages, and then using the “Copy from Template” field to populate the fields in the forecasting unit nodes.
#### c. Funnel Nodes

- **Aggregate node values for further calculation? (Funnel Nodes):** In some cases, users may want to link the value of one node to another node, or aggregate multiple nodes into one node before adding additional nodes below. ¶¶Please note this feature is different than linking nodes via modeling/transfer, which is for linking changes in one node to changes in another node, rather than aggregation. This is also different from using aggregation nodes, which aggregate only upwards, and don't allow further calculation¶¶

**Use cases:**

  - **Viral Load tests** are used by various populations, but all populations will use the same mix of instruments. Start with a demographic tree which ends in multiple populations. The different populations need to be summed and the various instrument branches sit under the sum.
  - **Malaria Patients** enter the health system through different channels (community health workers vs public health facilities), which have different testing algorithms, but once a patient tests positive, they receive the same “mix” of treatments. The different populations testing positive need to summed and the various treatment regimens sit under the sum
  - Various **Contraceptive Methods** differ in how they are calculated, but they all derive from the same country population, which needs to be updated each quantification, and may have modeling over time. One tree can be built for implants and injectables, and another built for condoms, but the two trees are linked together at the country population node so their values remain consistent

**How to link values**

1. Indicate (on # or % nodes) that they are "source nodes"

  <div style={{ margin: '20px 0' }}>
  <img src={require('@site/static/img/media/image300.png').default} alt="Figure 175 Indicating source nodes" style={{ width: '100%' }} />
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 175 Indicating source nodes</p>
  </div>

2. Create new "funnel nodes" and select which source nodes to aggregate from. Note: Funnel nodes can “sit” anywhere on the tree – that is, you can make the first node of a tree a funnel node, or build funnel nodes under any aggregation, number of percentage node. This is because the value of funnel nodes does not derive from their parent, but from the sources they are linked to.

  <div style={{ margin: '20px 0' }}>
  <img src={require('@site/static/img/media/image301.png').default} alt="Figure 176 Adding funnel nodes" style={{ width: '100%' }} />
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 176 Adding funnel nodes</p>
  </div>

3. Add any "child" nodes under the funnel nodes - these will likely be the product nodes. Funnel nodes allow for lots of flexibility as they may be used within one tree or multiple trees, can be used on any level, and

   1. User can either link **internally within one tree**

      <div style={{ margin: '20px 0' }}>
      <img src={require('@site/static/img/media/image302.png').default} alt="Link internally within one tree" style={{ width: '100%' }} />
      </div>

   2. Users can link **externally between trees** (source nodes on one tree, funnel nodes on a different tree)

      <div style={{ margin: '20px 0' }}>
      <img src={require('@site/static/img/media/image303.png').default} alt="Link externally between trees" style={{ width: '100%' }} />
      </div>

## B. Templates

### 1. Tree Templates

**Purpose:** To enable users to begin designing their forecast tree from a pre-established template. Note: tree templates are managed at the realm (global) level.

**Using tree templates:**
User can add tree templates in two different locations: ‘Manage Tree’ screen or ‘Tree Templates’ screen. Note: a program must be downloaded in order to create a tree template.

**Method 1:**

1. Navigate to ‘Tree Forecast’ → ‘Manage Trees’.
2. In the top-right of the screen, click the blue ‘Create or Select’ dropdown and select the desired tree template.
3. In the “Tree Details” Pop-up:

   a. Confirm or update the Program, Forecast Method, Tree Name, Regions, and Notes sections.

   b. If there are any planning units that are in the template but are missing from the program, QAT will flag them in a bottom section of this pop-up (see Figure 150), wherein a table displays any missing planning units.

      i. If there are planning units that are missing in the program (including those inactive or unchecked for Tree Forecast) and are recommended for utilizing the chosen tree template, users can click the “Add/update selected planning units” button and QAT will automatically add the planning units to the user’s program.

      ii. If the user would like to create the tree without the recommended planning units, users can click the “Create tree without adding planning units” button and the planning units will not be added to the user’s program. This could be useful when a user would like to utilize a tree structure but have different planning units they would like to forecast.

  <div style={{ margin: '20px 0' }}>
  <img src={require('@site/static/img/media/image309.png').default} alt="Figure 181: Tree Details Pop-up with 'Missing Planning Units'" style={{ width: '100%' }} />
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 181 Tree Details Pop-up with 'Missing Planning Units'</p>
  </div>

         c. Note that all of the tree details can be updated at a later stage by clicking the gear icon <img src={require('@site/static/img/media/image310.png').default} alt="gear icon" style={{ height: '1.2em', verticalAlign: 'middle' }} /> next to the tree dropdown and planning units can be added by navigating to the ‘Update Planning Units’ screen.

4. QAT will automatically create the tree template for the user’s program and navigate to the ‘Build Tree’ screen.

**Method 2:**

1. Navigate to ‘Tree Forecast’ → ‘Tree Templates.’

  <div style={{ margin: '20px 0' }}>
  <img src={require('@site/static/img/media/image311.png').default} alt="Figure 182: Tree Templates Screen" style={{ width: '100%' }} />
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 182: Tree Templates Screen</p>
  </div>

2. Review the different tree template options, paying special attention to the Forecast Method & the Start Node type. Users can click on any row to review the tree template, its structure, and various nodes.

   a. Note: those nodes that start with a Percentage node are used specifically for Branch Templates and cannot be used as a tree template. Users must first create a starting node (Number or Aggregation), before adding a Branch Template (for more information, please see [Branch Templates](#b-branch-templates)).

3. Once a user has reviewed the tree template, they can click “Use this template” in the top right corner of the screen.
4. Continue to follow steps 3-4 from Method 1 to finalize the tree template creation.

**General Recommendations on Tree Templates:**

- In general, tree templates contain values of “0” and “0%” at all levels except the forecasting and planning unit nodes. User can then customize the tree based on their requirements – for example:

  - Click each node to edit the values to actual values.
  - Rename any node titles.
  - Replace any products by either:

    - editing the forecasting unit node – but be sure to also open the child planning unit node and select the correct planning unit.
    - deleting the forecasting & planning unit nodes and adding new ones.

  - Copy any nodes or branches (user can copy multiple nodes by copying the top of a branch of nodes).
  - Delete any nodes or branches.
  - Add notes to explain any information sources.

- If there is a Tree Template that would benefit the QAT community, users can request it via the [QAT Ticketing Helpdesk System](05-getting-started.md#qat-helpdesk-and-tickets).

### 2. Branch Templates

**Purpose:** Branch templates enable users to add a tree template, including the structure and all the various child nodes as a branch within a pre-existing tree. Note: branch/tree templates are managed at the realm (global) level. If there is a Tree/Branch Template that would benefit the QAT community, users can request it via the [QAT Ticketing Helpdesk System](05-getting-started.md#qat-helpdesk-and-tickets).

**Using Branch Templates:**

1. Users should first review the different tree/branch template options, paying special attention to the Forecast Method & the Start Node type in the ‘Tree Forecast’ → ‘Tree Template’ screen.
2. Navigate to ‘Tree Forecasts’ → ‘Manage Trees,’ and select the desired tree.
3. Click on the <img src={require('@site/static/img/media/image312.png').default} alt="branch template icon" style={{ height: '1.2em', verticalAlign: 'middle' }} /> symbol. This will add the branch template as a child to the selected node.

   a. Based on the parent node chosen, QAT will only display branch templates that are allowed to be added as potential children based on the Start Node in the ‘Tree Template’ screen (see [Node Types & Functions](#a-node-types--functions) for the potential children options for each node type).

  <div style={{ margin: '20px 0' }}>
  <img src={require('@site/static/img/media/image313.png').default} alt="Figure 183: Adding a Branch Template" style={{ width: '100%' }} />
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 183: Adding a Branch Template</p>
  </div>

4. Once a branch template is chosen, click “Add Branch.”
5. If there are any planning units that are in the branch template, but are missing from the program, QAT will flag them in a bottom section of this pop-up (see Figure 153), wherein a table displays any missing planning units.

   a. If there are planning units that are missing in the program (including those inactive or unchecked for Tree Forecast) and are recommended for utilizing the chosen branch template, users can click the “Add/update selected planning units” button and QAT will automatically add the planning units to the user’s program.

   b. If the user would like to add the branch without the recommended planning units, users can click the “Add branch without adding planning units” button and the planning units will not be added to the user’s program. This could be useful when a user would like to utilize a branch structure but have different planning units they would like to forecast.

  <div style={{ margin: '20px 0' }}>
  <img src={require('@site/static/img/media/image314.png').default} alt="Figure 184: Adding PUs from a Branch Template to a Program" style={{ width: '100%' }} />
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 184: Adding PUs from a Branch Template to a Program</p>
  </div>

<a id="c-usage-templates"></a>

### 3. Usage Templates

**Purpose:** Usage templates allow the user to fill in the details for a forecasting unit node all at once. Usage templates can be global or program specific. Note that program-specific templates are managed by forecast program admins. User must be online to manage templates, but can be offline to use them.

**To use usage templates:**

  <div style={{ display: 'flex', gap: '10px', justifyContent: 'center', alignItems: 'center', margin: '20px 0', flexWrap: 'wrap' }}>
    <div style={{ flex: '1', minWidth: '150px', maxWidth: '35%' }}>
      <img src={require('@site/static/img/media/image315.png').default} alt="Using a Usage Template in a forecasting unit node - dropdown" style={{ width: '100%' }} />
    </div>
    <div style={{ flex: '2', minWidth: '250px', maxWidth: '63%' }}>
      <img src={require('@site/static/img/media/image316.png').default} alt="Using a Usage Template in a forecasting unit node - fields" style={{ width: '100%' }} />
    </div>
  </div>
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 185: Using a Usage Template in a forecasting unit node</p>

1. Ensure the program has the planning unit related to the usage template. Remember, usage templates are based on the forecasting unit, but each planning unit is related to a specific forecasting unit. For example, if the program has the planning unit “Lopinavir/Ritonavir 200/50 mg Tablet, 120 Tablets”, all usage templates with the associated forecasting unit “Lopinavir/Ritonavir 200/50 mg Tablet” will be available when designing the tree.
2. In the Build Tree screen, create or edit an existing forecasting unit node (See [Section B1](#building-a-tree) for more). If creating a new node, be sure to first select the node type as “forecasting unit”, and double check that the ‘month’ and ‘percentage of parent’ fields are correct.
3. (optional) Select a Tracer category to filter the available usage templates
4. Using the “Copy from Template” dropdown, select the desired usage templates
5. All subsequent fields will be populated
6. Click “Update” to save changes.

**To manage usage templates (forecast program admins only):**

  <div style={{ margin: '20px 0' }}>
  <img src={require('@site/static/img/media/image317.png').default} alt="Figure 186: Managing Usage Templates" style={{ width: '100%' }} />
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 186: Managing Usage Templates</p>
  </div>

1. Ensure QAT is in online mode and navigate to Tree Templates > Usage Templates. Global templates will be greyed out and not editable.
2. To create a new usage template, click “add row.” To edit an existing usage template, skip to the next step.
3. Populate or edit the row for the usage template as desired

   - The “usage name” column is what will appear in the dropdown.
   - Use the horizontal scroll bar to access all the fields in the table.
   - Use the tooltips (hover mouse over “i" icons) to guide you
   - Use the second to last column “Usage in words” to verify that everything is entered correctly.
   - For products used more than once, there is a calculator to help you convert interval to frequency. Right click on the row you are editing to open the “Calculate Usage Frequency” screen. Enter the interval and desired frequency unit (day, month, week or year) and the calculated frequency number and unit will be populated in the table.

  <div style={{ margin: '20px 0' }}>
  <img src={require('@site/static/img/media/image318.png').default} alt="Figure 187: 'Calculate Usage Frequency' screen" style={{ width: '100%' }} />
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 187: "Calculate Usage Frequency" screen</p>
  </div>

4. Click “Submit” when finished.


## D. Modeling Validations

**Purpose:** Once a tree has been built, users can use the Modeling Validation screen to view the change over time. This is useful if the forecast has applied modeling/transfers in one or mode nodes.

**Using this screen:**
* Go to 'Tree Forecast' and select 'Modeling Validations'.
* Select the screen filters using the dropdowns.
  * Program: You must be online to view program versions on the server. When offline, only downloaded local programs can be selected.
  * Level:
    * When creating a tree, it is useful to re-name the levels. The 'level' dropdown in this screen will show the different level names that you have chosen. This makes it easier to identify what the data is showing, rather than using level 0,1,2,3, etc.
    * The level dropdown will automatically group Planning Unit and Forecasting Unit into it’s own levels in case these nodes are on separate levels of your tree. Therefore, if you also have a level called 'Forecasting Unit', selecting the 'FU' level and 'Forecasting Unit' level will populate the same results. However, if you have a forecasting unit on level 4 and another one on level 5, the 'FU' level will show both of those.
  * **X-Axis Display:** The data can be shown by months (default) or aggregated by calendar year or fiscal year. (See Figure 154)
    * When aggregating by year, it is helpful to use the 'Show Data' feature to confirm which months are included in the aggregated chart, and to confirm if there is data for all the months that are expected
    * When aggregating by fiscal years - you must select the which month your fiscal year starts in. For example, if your Fiscal Year 2023 is from October 2022 to September 2023 – you can select the option that . QAT will always show the examples using the current calendar year.
  * **Y-Axis Display:** The data can be shown by number of units, as well as by percentage. (See Figure 149 versus Figure 147)
* To view the tabular data, select the 'Show Data' blue button in the bottom right of the screen.
* When viewing the graph, the user can hide elements by clicking on the legend. To unhide, re-click on that part of the legend.
* This screen can be exported in both CSV and PDF format by selecting the icon(s) in the top right corner.

  <div style={{ margin: '20px 0' }}>
  <img src={require('@site/static/img/media/image304.png').default} alt="Figure 177: Modeling Validation Screen (by number and month)" style={{ width: '100%' }} />
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 177: Modeling Validation Screen (by number and month)</p>
  </div>

  <div style={{ margin: '20px 0' }}>
  <img src={require('@site/static/img/media/image305.png').default} alt="Figure 178: Modeling Validation Screen (by percentage and month)" style={{ width: '100%' }} />
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 178: Modeling Validation Screen (by percentage and month)</p>
  </div>

  <div style={{ margin: '20px 0' }}>
  <img src={require('@site/static/img/media/image307.png').default} alt="Figure 179: Modeling Validation Screen (by Calendar Year vs by Fiscal Year)" style={{ width: '100%' }} />
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 179: Modeling Validation Screen (by Calendar Year vs by Fiscal Year)</p>
  </div>

## E. Product Validations

**Purpose:** Once a tree has been built, users can use the Product Validations screen to check the usage for the products in the forecast tree. This is useful for seeing multiple products at a time.

**Using this screen:**
* Go to 'Tree Forecast' and select 'Product Validations'.
* Select the screen filters using the dropdowns.
  * Only downloaded local programs can be selected in this screen.
* This screen can be exported in both CSV and PDF format by selecting the icon(s) in the top right corner.

  <div style={{ margin: '20px 0' }}>
  <img src={require('@site/static/img/media/image308.png').default} alt="Figure 180: Product Validations" style={{ width: '100%' }} />
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 180: Product Validations</p>
  </div>

