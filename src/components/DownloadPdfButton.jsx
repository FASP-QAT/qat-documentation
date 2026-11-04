import React, { useState, useRef, useEffect } from 'react';
import useBaseUrl from '@docusaurus/useBaseUrl';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import { useAlternatePageUtils } from '@docusaurus/theme-common/internal';
import { useDoc } from '@docusaurus/plugin-content-docs/client';
import { useLocation } from '@docusaurus/router';
import IconLanguage from '@theme/Icon/Language';

export default function DownloadPdfButton({ label, showEverywhere = false, className }) {
  const { siteConfig, i18n } = useDocusaurusContext();
  const { search, hash } = useLocation();
  const { baseUrl } = siteConfig;
  const { currentLocale, defaultLocale, locales, localeConfigs } = i18n;
  const alternatePageUtils = useAlternatePageUtils();
  const [isGenerating, setIsGenerating] = useState(false);
  const [dropdownOpen, setDropdownOpen] = useState(false);
  const dropdownRef = useRef(null);

  useEffect(() => {
    const handleClickOutside = (event) => {
      if (dropdownRef.current && !dropdownRef.current.contains(event.target)) {
        setDropdownOpen(false);
      }
    };
    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);
  
  // Detection logic
  let isUserModule = showEverywhere;
  if (!isUserModule) {
    try {
      const { metadata } = useDoc();
      isUserModule = 
          metadata.source.toLowerCase().includes('user') || 
          metadata.permalink.toLowerCase().includes('docs/user');
    } catch (e) {
      // Fallback
    }
  }
  
  if (!isUserModule) {
    return null;
  }

  // Use the same URL generation logic as the topbar LocaleDropdownNavbarItem
  const getLocalePath = (targetLocale) => {
    const alternateUrl = alternatePageUtils.createUrl({
      locale: targetLocale,
      fullyQualified: false,
    });

    // Calculate the global base URL by stripping the current locale if necessary
    const globalBaseUrl = currentLocale === defaultLocale
      ? baseUrl
      : baseUrl.endsWith(`/${currentLocale}/`)
        ? baseUrl.slice(0, -currentLocale.length - 1)
        : baseUrl;

    const targetBaseUrl = targetLocale === defaultLocale
      ? globalBaseUrl
      : `${globalBaseUrl}${targetLocale}/`;

    const rawSuffix = alternateUrl.startsWith('pathname://')
      ? alternateUrl.substring('pathname://'.length).replace(targetBaseUrl, '')
      : alternateUrl.replace(targetBaseUrl, '');
    const pathSuffix = rawSuffix.replace(/^\/+/, '');

    // Only user module docs and the homepage are translated;
    // other pages redirect to the overview page.
    const isUserModuleOnTarget = pathSuffix.startsWith('docs/user') || pathSuffix.startsWith('full-manual');
    const isHomePage = pathSuffix === '';

    let finalUrl;
    if (isUserModuleOnTarget || isHomePage) {
      finalUrl = alternateUrl;
    } else {
      finalUrl = `pathname://${targetBaseUrl}docs/user/overview`;
    }

    // Append search and hash from the current URL
    if (search || hash) {
      const hasPrefix = finalUrl.startsWith('pathname://');
      const rawUrl = hasPrefix ? finalUrl.substring('pathname://'.length) : finalUrl;
      finalUrl = `${hasPrefix ? 'pathname://' : ''}${rawUrl}${search}${hash}`;
    }

    // Strip pathname:// prefix for use as plain href
    return finalUrl.startsWith('pathname://')
      ? finalUrl.substring('pathname://'.length)
      : finalUrl;
  };

  const printUrl = useBaseUrl('/full-manual');

  const labels = {
    en: { idle: label || 'Download User Manual', busy: 'Generating...' },
    fr: { idle: label || 'Télécharger le Manuel Utilisateur', busy: 'Génération...' },
    es: { idle: label || 'Descargar Manual de Usuario', busy: 'Generando...' },
    pt: { idle: label || 'Baixar Manual do Usuário', busy: 'Gerando...' }
  };

  const currentLabels = labels[currentLocale] || labels.en;

  const handleDownload = (e) => {
    if (e) {
      e.preventDefault();
      e.stopPropagation();
    }
    
    setIsGenerating(true);
    
    // Create a hidden iframe
    const iframeId = 'pdf-generation-iframe';
    let iframe = document.getElementById(iframeId);
    
    if (iframe) {
        document.body.removeChild(iframe);
    }
    
    iframe = document.createElement('iframe');
    iframe.id = iframeId;
    iframe.style.position = 'fixed';
    iframe.style.width = '0';
    iframe.style.height = '0';
    iframe.style.border = 'none';
    iframe.style.visibility = 'hidden';
    iframe.src = printUrl;
    
    iframe.onload = () => {
        setTimeout(() => {
            try {
                if (iframe.contentDocument) {
                    iframe.contentDocument.title = "User Manual";
                }
                
                // Temporarily change the main window's title so the browser 
                // uses it as the default PDF filename
                const originalTitle = document.title;
                document.title = "User Manual";
                
                iframe.contentWindow.focus();
                iframe.contentWindow.print();
                
                // Restore the original title (runs after print dialog closes)
                setTimeout(() => {
                    document.title = originalTitle;
                }, 1000);
                
            } catch (err) {
                console.error('Failed to trigger print on iframe:', err);
                window.open(printUrl + '?print=true', '_blank');
            }
            setIsGenerating(false);
        }, 1500);
    };
    
    document.body.appendChild(iframe);
  };

  // If used as a custom component on landing page, it might just be the button
  return (
    <div className={!className ? "no-print" : ""} style={!className ? { 
      display: 'flex', 
      justifyContent: 'flex-end', 
      alignItems: 'center',
      gap: '10px',
      padding: '5px 0',
      marginBottom: '10px',
      borderBottom: '1px solid var(--ifm-color-emphasis-300)'
    } : {
      display: 'flex',
      flexDirection: 'column',
      alignItems: 'center',
      gap: '10px'
    }}>
      {(
        <span style={{ fontSize: '0.75rem', color: 'var(--ifm-color-emphasis-700)', lineHeight: '1.1', textAlign: 'center', paddingRight: '10px' }}>
          La version française est traduite automatiquement de l'anglais. // La versión en español se traduce automáticamente del inglés. // A versão em português é traduzida automaticamente do inglês.
        </span>
      )}
      <div 
        ref={dropdownRef} 
        className={`dropdown dropdown--hoverable no-print ${dropdownOpen ? 'dropdown--show' : ''}`}
      >
        <button 
          type="button"
          onClick={() => setDropdownOpen((prev) => !prev)}
          className="button button--sm button--outline button--primary"
          style={{
            display: 'inline-flex',
            alignItems: 'center',
            gap: '8px',
            borderRadius: '50px',
            padding: '6px 16px',
            textTransform: 'none',
            fontWeight: '700',
            cursor: 'pointer'
          }}
        >
          <IconLanguage style={{ width: '16px', height: '16px' }} />
          {localeConfigs[currentLocale].label}
        </button>
        <ul className="dropdown__menu dropdown__menu--right">
          {locales.map((l) => (
            <li key={l}>
              <a 
                className={`dropdown__link ${l === currentLocale ? 'dropdown__link--active' : ''}`}
                href={getLocalePath(l)}
                onClick={() => setDropdownOpen(false)}
                style={{ cursor: 'pointer' }}
              >
                {localeConfigs[l].label}
              </a>
            </li>))}
        </ul>
      </div>

      <button
        onClick={handleDownload}
        disabled={isGenerating}
        className={className || "button button--outline button--primary button--sm"}
        style={!className ? {
          display: 'inline-flex',
          alignItems: 'center',
          gap: '10px',
          borderRadius: '50px',
          fontWeight: '700',
          fontSize: '0.85rem',
          textTransform: 'none',
          padding: '6px 16px',
          opacity: isGenerating ? 0.7 : 1,
          cursor: isGenerating ? 'wait' : 'pointer'
        } : {
          cursor: isGenerating ? 'wait' : 'pointer'
        }}
      >
        {isGenerating ? (
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round">
            <circle cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="3" fill="none" strokeDasharray="31.4" strokeDashoffset="10">
              <animateTransform attributeName="transform" type="rotate" from="0 12 12" to="360 12 12" dur="1s" repeatCount="indefinite" />
            </circle>
          </svg>
        ) : (
          <svg width="16" height="16" viewBox="0 0 512 512" fill={className ? "white" : "#e74c3c"}>
            <path d="M0 64C0 28.7 28.7 0 64 0L224 0l0 128c0 17.7 14.3 32 32 32l128 0 0 288c0 35.3-28.7 64-64 64L64 512c-35.3 0-64-28.7-64-64L0 64zm384 64l-128 0L256 0 384 128zM176 352l32 0c30.9 0 56-25.1 56-56s-25.1-56-56-56l-32 0c-8.8 0-16 7.2-16 16l0 80 0 48c0 8.8 7.2 16 16 16s16-7.2 16-16l0-32zm32-80c13.3 0 24 10.7 24 24s-10.7 24-24 24l-32 0 0-48 32 0zM128 240c0-8.8-7.2-16-16-16s-16 7.2-16 16l0 160c0 8.8 7.2 16 16 16s16-7.2 16-16l0-160zm320 16c0-8.8-7.2-16-16-16l-48 0c-8.8 0-16 7.2-16 16l0 16c0 8.8 7.2 16 16 16l32 0 0 32-32 0c-8.8 0-16 7.2-16 16s7.2 16 16 16l32 0 0 48c0 8.8 7.2 16 16 16s16-7.2 16-16l0-48 0-16 0-32 0-16 0-16zm-176 8c0-8.8-7.2-16-16-16l-16 0c-8.8 0-16 7.2-16 16l0 144c0 8.8 7.2 16 16 16l16 0c44.2 0 80-35.8 80-80s-35.8-80-80-80zM304 368c0 26.5-21.5 48-48 48l0-96c26.5 0 48 21.5 48 48z" />
          </svg>
        )}
        <span style={className ? {marginLeft: '10px'} : {}}>{isGenerating ? currentLabels.busy : currentLabels.idle}</span>
      </button>
    </div>
  );
}
