const STORAGE_KEY = 'qat_login_env';

const LOGIN_URLS = {
  prod: 'https://www.quantificationanalytics.org/#/login',
  demo: 'https://demo.quantificationanalytics.org/#/login',
  uat: 'https://uat.quantificationanalytics.org/#/login',
};

function resolveEnvFromReferrer() {
  try {
    if (!document.referrer) {
      return null;
    }
    const hostname = new URL(document.referrer).hostname.toLowerCase();
    if (hostname === 'demo.quantificationanalytics.org') {
      return 'demo';
    }
    if (hostname === 'uat.quantificationanalytics.org') {
      return 'uat';
    }
    if (hostname === 'www.quantificationanalytics.org') {
      return 'prod';
    }
  } catch (e) {
    // Ignore malformed referrer
  }
  return null;
}

function getTargetEnv() {
  const params = new URLSearchParams(window.location.search);
  const queryEnv = params.get('env');
  if (queryEnv && LOGIN_URLS[queryEnv]) {
    try {
      sessionStorage.setItem(STORAGE_KEY, queryEnv);
    } catch (e) {
      // Ignore storage access errors in restricted contexts
    }
    return queryEnv;
  }

  try {
    const storedEnv = sessionStorage.getItem(STORAGE_KEY);
    if (storedEnv && LOGIN_URLS[storedEnv]) {
      return storedEnv;
    }
  } catch (e) {
    // Ignore storage access errors
  }

  const referrerEnv = resolveEnvFromReferrer();
  if (referrerEnv && LOGIN_URLS[referrerEnv]) {
    try {
      sessionStorage.setItem(STORAGE_KEY, referrerEnv);
    } catch (e) {
      // Ignore storage access errors
    }
    return referrerEnv;
  }

  return 'prod';
}

function updateLoginLinks() {
  if (typeof window === 'undefined' || typeof document === 'undefined') {
    return;
  }

  const env = getTargetEnv();
  const targetUrl = LOGIN_URLS[env];
  const isInIframe = window.self !== window.top;

  const loginLinks = document.querySelectorAll('a[href*="quantificationanalytics.org"]');
  loginLinks.forEach((link) => {
    link.setAttribute('href', targetUrl);
    if (isInIframe) {
      link.setAttribute('target', '_top');
      link.setAttribute('rel', 'noopener noreferrer');
    }
  });
}

if (typeof window !== 'undefined') {
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', updateLoginLinks);
  } else {
    updateLoginLinks();
  }
}

export function onRouteDidUpdate() {
  updateLoginLinks();
}
