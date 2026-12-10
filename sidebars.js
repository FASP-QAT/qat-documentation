const apiVersions = require("./docs/generated/api/versions.json");
const { versionSelector, versionCrumb } = require("docusaurus-plugin-openapi-docs/lib/sidebars/utils");

// @ts-check

// This runs in Node.js - Don't use client-side code here (browser APIs, JSX...)

/**
 * Creating a sidebar enables you to:
 - create an ordered group of docs
 - render a sidebar for each doc of that group
 - provide next/previous navigation

 The sidebars can be generated from the filesystem, or explicitly defined here.

 Create as many sidebars as you want.

 @type {import('@docusaurus/plugin-content-docs').SidebarsConfig}
 */
const sidebars = {
  userSidebar: [
    {
      type: 'category',
      label: 'I. Introduction',
      collapsible: true,
      collapsed: false,
      items: [
        { type: 'doc', id: 'user/welcome', label: '1. Welcome' },
        { type: 'doc', id: 'user/acronyms', label: '2. Acronyms & Terms' },
        {
          type: 'category',
          label: '3. Getting Started',
          collapsible: true,
          collapsed: true,
          link: { type: 'doc', id: 'user/getting-started' },
          items: [
            { type: 'link', label: 'A. System Requirements', href: '/docs/user/getting-started#a-system-requirements' },
            { type: 'link', label: 'B. Levels of Hierarchy', href: '/docs/user/getting-started#b-levels-of-hierarchy' },
            { type: 'link', label: 'C. User Roles', href: '/docs/user/getting-started#c-user-roles' },
            { type: 'link', label: 'D. Logging into QAT', href: '/docs/user/getting-started#d-logging-into-qat' },
            { type: 'link', label: 'E. Navigation', href: '/docs/user/getting-started#e-navigation' },
            { type: 'link', label: 'F. Products in QAT', href: '/docs/user/getting-started#f-products-in-qat' },
          ],
        },
        {
          type: 'category',
          label: '4. Support',
          collapsible: true,
          collapsed: true,
          link: { type: 'doc', id: 'user/support' },
          items: [
            { type: 'link', label: 'A. Helpdesk', href: '/docs/user/support#a-helpdesk' },
            { type: 'link', label: 'B. Troubleshooting', href: '/docs/user/support#b-troubleshooting' },
          ],
        },
      ],
    },
    {
      type: 'category',
      label: 'II. Managing Versions',
      collapsible: true,
      collapsed: true,
      items: [
        { type: 'doc', id: 'user/versions-import', label: '1. Import' },
        { type: 'doc', id: 'user/versions-export', label: '2. Export' },
        { type: 'doc', id: 'user/versions-download-delete', label: '3. Download/Delete' },
        { type: 'doc', id: 'user/versions-upload', label: '4. Upload' },
      ],
    },
    {
      type: 'category',
      label: 'III. Supply Planning Module',
      collapsible: true,
      collapsed: true,
      items: [
        { type: 'doc', id: 'user/sp-dashboard', label: '1. Dashboard', key: 'sp-dashboard' },
        {
          type: 'category',
          label: '2. Program Management',
          key: 'sp-program-management',
          collapsible: true,
          collapsed: true,
          link: { type: 'doc', id: 'user/supply-planning-module-program-data' },
          items: [
            { type: 'link', label: 'A. Alternate Reporting Units', href: '/docs/user/supply-planning-module-program-data#a-alternate-reporting-units' },
            { type: 'link', label: 'B. Program Settings', key: 'sp-program-settings', href: '/docs/user/supply-planning-module-program-data#b-program-settings' },
            { type: 'link', label: 'C. Planning Unit Settings', key: 'sp-pu-settings', href: '/docs/user/supply-planning-module-program-data#c-planning-unit-settings' },
            { type: 'link', label: 'D. Program/Procurement Agent Settings', href: '/docs/user/supply-planning-module-program-data#d-programprocurement-agent-settings' },
            { type: 'link', label: 'E. Lead Times', href: '/docs/user/supply-planning-module-program-data#e-lead-times' },
            { type: 'link', label: 'F. Budget', href: '/docs/user/supply-planning-module-program-data#f-budget' },
            { type: 'link', label: 'G. Supply Plan Version & Review', href: '/docs/user/supply-planning-module-program-data#g-supply-plan-version--review' },
          ],
        },
        {
          type: 'category',
          label: '3. Supply Plan Data',
          collapsible: true,
          collapsed: true,
          link: { type: 'doc', id: 'user/sp-data' },
          items: [
            { type: 'link', label: 'A. Consumption Data', href: '/docs/user/sp-data#a-consumption-data' },
            { type: 'link', label: 'B. Shipment Data', href: '/docs/user/sp-data#b-shipment-data' },
            { type: 'link', label: 'C. Inventory Data', href: '/docs/user/sp-data#c-inventory-data' },
          ],
        },
        {
          type: 'category',
          label: '4. Supply Planning',
          collapsible: true,
          collapsed: true,
          link: { type: 'doc', id: 'user/supply-planning-module-supply-planning' },
          items: [
            { type: 'link', label: 'A. Supply Planning', href: '/docs/user/supply-planning-module-supply-planning#a-supply-planning' },
            { type: 'link', label: 'B. Scenario Planning', href: '/docs/user/supply-planning-module-supply-planning#b-scenario-planning' },
            { type: 'link', label: 'C. QAT Problem List', href: '/docs/user/supply-planning-module-supply-planning#c-qat-problem-list' },
          ],
        },
        {
          type: 'category',
          label: '5. Reports',
          collapsible: true,
          collapsed: true,
          link: { type: 'doc', id: 'user/supply-planning-module-reports' },
          items: [
            { type: 'link', label: 'A. Supply Plan Report', href: '/docs/user/supply-planning-module-reports#a-supply-plan-report' },
            { type: 'link', label: 'B. Supply Plan Scorecard', href: '/docs/user/supply-planning-module-reports#b-supply-plan-scorecard' },
            { type: 'link', label: 'C. Stock Status Reports', href: '/docs/user/supply-planning-module-reports#c-stock-status-reports' },
            { type: 'link', label: 'D. Consumption Reports', href: '/docs/user/supply-planning-module-reports#d-consumption-reports' },
            { type: 'link', label: 'E. Shipment Reports', href: '/docs/user/supply-planning-module-reports#e-shipment-reports' },
            { type: 'link', label: 'F. Inventory Reports', href: '/docs/user/supply-planning-module-reports#f-inventory-reports' },
          ],
        },
      ],
    },
    {
      type: 'category',
      label: 'IV. Forecasting Module',
      collapsible: true,
      collapsed: true,
      items: [
        { type: 'doc', id: 'user/fc-dashboard', label: '1. Dashboard', key: 'fc-dashboard' },
        {
          type: 'category',
          label: '2. Program Management',
          key: 'fc-program-management',
          collapsible: true,
          collapsed: true,
          link: { type: 'doc', id: 'user/forecasting-module-program-data' },
          items: [
            { type: 'link', label: 'A. Program Settings', key: 'fc-program-settings', href: '/docs/user/forecasting-module-program-data#a-program-settings' },
            { type: 'link', label: 'B. Version Settings', href: '/docs/user/forecasting-module-program-data#b-version-settings' },
            { type: 'link', label: 'C. Planning Unit Settings', key: 'fc-pu-settings', href: '/docs/user/forecasting-module-program-data#c-planning-unit-settings' },
          ],
        },
        {
          type: 'category',
          label: '3. Consumption-Based Forecast',
          collapsible: true,
          collapsed: true,
          link: { type: 'doc', id: 'user/fc-consumption' },
          items: [
            { type: 'link', label: 'A. Import from QAT Supply Plan', href: '/docs/user/fc-consumption#a-import-from-qat-supply-plan' },
            { type: 'link', label: 'B. Data Entry & Adjustment', href: '/docs/user/fc-consumption#b-data-entry--adjustment' },
            { type: 'link', label: 'C. Extrapolation', href: '/docs/user/fc-consumption#c-extrapolation' },
          ],
        },
        {
          type: 'category',
          label: '4. Tree Forecasts',
          collapsible: true,
          collapsed: true,
          link: { type: 'doc', id: 'user/forecasting-module-forecasting' },
          items: [
            { type: 'link', label: 'A. Manage Tree', href: '/docs/user/forecasting-module-forecasting#a-manage-tree' },
            { type: 'link', label: 'B. Tree Templates', href: '/docs/user/forecasting-module-forecasting#1-tree-templates' },
            { type: 'link', label: 'C. Usage Templates', href: '/docs/user/forecasting-module-forecasting#c-usage-templates' },
            { type: 'link', label: 'D. Modeling Validations', href: '/docs/user/forecasting-module-forecasting#d-modeling-validations' },
            { type: 'link', label: 'E. Product Validations', href: '/docs/user/forecasting-module-forecasting#e-product-validations' },
          ],
        },
        {
          type: 'category',
          label: '5. Forecast Analysis Output',
          collapsible: true,
          collapsed: true,
          link: { type: 'doc', id: 'user/forecasting-module-reports-and-outputs' },
          items: [
            { type: 'link', label: 'A. Compare and Select', href: '/docs/user/forecasting-module-reports-and-outputs#a-compare-and-select' },
            { type: 'link', label: 'B. Monthly Forecast', href: '/docs/user/forecasting-module-reports-and-outputs#b-monthly-forecast' },
            { type: 'link', label: 'C. Forecast Summary', href: '/docs/user/forecasting-module-reports-and-outputs#c-forecast-summary' },
            { type: 'link', label: 'D. Version Comparison', href: '/docs/user/forecasting-module-reports-and-outputs#d-version-comparison' },
          ],
        },
      ],
    },
    {
      type: 'category',
      label: 'V. Annexes',
      collapsible: true,
      collapsed: true,
      items: [
        { type: 'doc', id: 'user/annex-1-application-realm-administrator-manual', label: '1. Admin Manual' },
        { type: 'doc', id: 'user/annex-2-business-rules', label: '2. Business Rules' },
        { type: 'doc', id: 'user/annex-3-user-role-matrix', label: '3. User Role Matrix' },
        { type: 'doc', id: 'user/annex-4-business-functions', label: '4. Business Functions' },
        { type: 'doc', id: 'user/annex-5-pipeline-program-import', label: '5. PipeLine Program Import' },
      ],
    },
    {
      type: 'doc',
      id: 'user/version-history',
      label: 'VI. Version History',
    },
  ],
  
  developerSidebar: [
    {
      type: 'category',
      label: 'Developer',
      items: [
        {
          type: 'autogenerated',
          dirName: 'developer'
        }
      ]
    },
    {
      type: 'category',
      label: 'Community',
      items: [
        {
          type: 'autogenerated',
          dirName: 'community'
        }
      ]
    },
    {
      type: "html",
      defaultStyle: true,
      value: versionSelector(apiVersions),
      className: "version-button",
    },
    {
      type: "html",
      defaultStyle: true,
      value: versionCrumb("v2.97"),
    },
    {
      type: "category",
      label: "API",
      link: {
        type: "generated-index",
        title: "QAT API (2.97)",
        slug: "api"
      },
      items: require("./docs/generated/api/sidebar.ts").default,
    },
  ],

  productSidebar: [
    {
      type: 'category',
      label: 'I. Introduction',
      collapsible: true,
      collapsed: false,
      items: [
        { type: 'doc', id: 'product/what-is-qat', label: '1. What is QAT?' },
        { type: 'doc', id: 'product/who-should-use-qat', label: '2. Who Should Use QAT?' },
        { type: 'doc', id: 'product/how-does-qat-compare', label: '3. How Does QAT Compare?' },
        { type: 'doc', id: 'product/history-of-qat', label: '4. History of QAT' },
        { type: 'doc', id: 'product/qat-adoption', label: '5. QAT Adoption' },
      ],
    },
    {
      type: 'category',
      label: 'II. FAQs',
      collapsible: true,
      collapsed: true,
      items: [
        { type: 'doc', id: 'product/faqs-general', label: '1. General', key: 'product-faqs-general' },
        { type: 'doc', id: 'product/faqs-accessing-qat', label: '2. Accessing QAT' },
        { type: 'doc', id: 'product/faqs-data-security', label: '3. Data Security' },
        { type: 'doc', id: 'product/faqs-standalone-instances', label: '4. Standalone Instances' },
        { type: 'doc', id: 'product/faqs-integrations', label: '5. Integrations' },
      ],
    },
    {
      type: 'category',
      label: 'III. Governance',
      collapsible: true,
      collapsed: true,
      items: [
        { type: 'doc', id: 'product/governance-overview', label: '1. Overview' },
        { type: 'doc', id: 'product/governance-council', label: '2. QAT Governance Council' },
        { type: 'doc', id: 'product/governance-management-team', label: '3. QAT Management Team' },
        { type: 'doc', id: 'product/governance-country-users', label: '4. Country Users' },
      ],
    },
    {
      type: 'category',
      label: 'IV. User Communications',
      collapsible: true,
      collapsed: true,
      items: [
        { type: 'doc', id: 'product/comms-general', label: '1. General', key: 'product-comms-general' },
        { type: 'doc', id: 'product/comms-announcements', label: '2. Announcements' },
        { type: 'doc', id: 'product/comms-change-requests', label: '3. Change Requests' },
      ],
    },
    {
      type: 'category',
      label: 'V. Terms of Use (TOU)',
      collapsible: true,
      collapsed: true,
      items: [
        { type: 'doc', id: 'product/tou-eula', label: '1. End User License Agreement (EULA)' },
        { type: 'doc', id: 'product/tou-dpa', label: '2. Data Protection Agreement (DPA)' },
        { type: 'doc', id: 'product/tou-privacy-notice', label: '3. Privacy Notice' },
      ],
    },
  ],

  resourcesSidebar: [
    { type: 'doc', id: 'resources/qat-user-group', label: 'I. QAT User Group' },
    { type: 'doc', id: 'resources/office-hours', label: 'II. Office Hours' },
    { type: 'doc', id: 'resources/e-learning', label: 'III. e-Learning (Supply Planning)' },
    { type: 'doc', id: 'resources/user-manual', label: 'IV. User Manual' },
  ],

  // Previous API version sidebar
  "api-2.12": [
    {
      type: "html",
      defaultStyle: true,
      value: versionSelector(apiVersions),
      className: "version-button",
    },
    {
      type: "html",
      defaultStyle: true,
      value: versionCrumb("v2.12"),
    },
    {
      type: "category",
      label: "API",
      link: {
        type: "generated-index",
        title: "QAT API (2.12)",
        slug: "api-2.12"
      },
      items: require("./docs/generated/api/v2.12/sidebar.ts").default,
    },
  ]
};

export default sidebars;
