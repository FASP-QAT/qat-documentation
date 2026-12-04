import React from 'react';
import FullManualContentBase from './FullManualContentBase';
import Part02 from '../../docs/user/02-version-history.md';
import Part04 from '../../docs/user/04-overview.md';
import Part05 from '../../docs/user/05-getting-started.md';
import PartSupport from '../../docs/user/support.md';
import PartImport from '../../docs/user/versions-import.md';
import PartExport from '../../docs/user/versions-export.md';
import PartDownload from '../../docs/user/versions-download-delete.md';
import PartUpload from '../../docs/user/versions-upload.md';
import PartSpDash from '../../docs/user/sp-dashboard.md';
import Part07 from '../../docs/user/07-supply-planning-module-program-data.md';
import PartSpData from '../../docs/user/sp-data.md';
import Part08 from '../../docs/user/08-supply-planning-module-supply-planning.md';
import Part09 from '../../docs/user/09-supply-planning-module-reports.md';
import PartFcDash from '../../docs/user/fc-dashboard.md';
import Part10 from '../../docs/user/10-forecasting-module-program-data.md';
import PartFcCons from '../../docs/user/fc-consumption.md';
import Part11 from '../../docs/user/11-forecasting-module-forecasting.md';
import Part12 from '../../docs/user/12-forecasting-module-reports-and-outputs.md';
import Part13 from '../../docs/user/13-annex-1-application-realm-administrator-manual.md';
import Part14 from '../../docs/user/14-annex-2-business-rules.md';
import Part15 from '../../docs/user/15-annex-3-user-role-matrix.md';
import Part16 from '../../docs/user/16-annex-4-business-functions.md';
import Part17 from '../../docs/user/17-annex-5-pipeline-program-import.md';
import Part18 from '../../docs/user/18-acronyms.md';

const parts = [
  Part18, Part04, Part05, PartSupport,
  PartImport, PartExport, PartDownload, PartUpload,
  PartSpDash, Part07, PartSpData, Part08, Part09,
  PartFcDash, Part10, PartFcCons, Part11, Part12,
  Part13, Part14, Part15, Part16, Part17, Part02
];

export default function FullManualContentEn() {
  return <FullManualContentBase parts={parts} />;
}
