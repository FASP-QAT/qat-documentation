import React from 'react';
import Layout from '@theme/Layout';
import Heading from '@theme/Heading';
import Link from '@docusaurus/Link';

export default function Resources() {
  const resources = [
    {
      title: 'QAT Overview (2-Pager)',
      description:
        'Learn how QAT enhances supply planning through its improved interface, advanced analytics, and automated data exchange.',
      link: 'https://www.ghsupplychain.org/sites/default/files/2023-02/QAT_Overview_External.pdf',
      buttonLabel: 'Download PDF',
      icon: 'fa-solid fa-file-pdf',
    },
    {
      title: 'Reports Reference Sheet',
      description:
        'Visual examples and brief descriptions of reports available in QAT, covering Stock Status, Consumption, Shipment, and Inventory.',
      link: 'https://www.ghsupplychain.org/sites/default/files/2023-11/Reports%20Reference%20Sheet.pdf',
      buttonLabel: 'Download PDF',
      icon: 'fa-solid fa-chart-column',
    },
    {
      title: 'Reports e-Learning Module',
      description:
        'Interactive eLearning training module covering QAT reports and data analysis workflows.',
      link: 'https://cloud.scorm.com/sc/InvitationConfirmEmail?publicInvitationId=ea8db62e-7ea9-4ba5-bafc-a81a2f427d70',
      buttonLabel: 'Open eLearning',
      icon: 'fa-solid fa-graduation-cap',
    },
  ];

  return (
    <Layout
      title="Resources"
      description="QAT Overviews, 2-pagers, reference sheets, and eLearning resources">
      <main className="container margin-vert--xl">
        <Heading as="h1" className="margin-bottom--lg">
          QAT Resources
        </Heading>
        <div className="row">
          {resources.map((item) => (
            <div key={item.title} className="col col--4 margin-bottom--lg">
              <div className="card shadow--md" style={{ height: '100%', display: 'flex', flexDirection: 'column' }}>
                <div className="card__header">
                  <Heading as="h3" style={{ display: 'flex', alignItems: 'center', gap: '0.6rem' }}>
                    <i className={item.icon} style={{ color: 'var(--ifm-color-primary)' }} aria-hidden="true" />
                    {item.title}
                  </Heading>
                </div>
                <div className="card__body" style={{ flex: 1 }}>
                  <p>{item.description}</p>
                </div>
                <div className="card__footer">
                  <Link
                    className="button button--primary button--block"
                    to={item.link}
                    target="_blank"
                    rel="noopener noreferrer">
                    {item.buttonLabel}
                  </Link>
                </div>
              </div>
            </div>
          ))}
        </div>
      </main>
    </Layout>
  );
}
