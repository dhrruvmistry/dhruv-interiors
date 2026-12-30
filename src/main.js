import '@fontsource-variable/big-shoulders/index.css';
import '@fontsource-variable/archivo/index.css';
import './style.css';
import './theme.js';
import { projects } from './data/projects.js';
import { site } from './data/site.js';
import { fallbackPage } from './ui/fallback.js';

const loader = document.querySelector('#loader'); loader.querySelector('p').textContent = site.name;
const plain = () => { loader.remove(); document.querySelector('#stage').remove(); fallbackPage(document.querySelector('#ui'), projects, site); };
// ?plain shows the simple version, which is also used if anything goes wrong
if (/[?&]plain/.test(location.search)) plain();
else import('./experience.js').then(m => m.start()).catch(e => { console.error(e); plain(); });
