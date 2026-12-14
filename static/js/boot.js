/* Runs before paint (loaded synchronously in <head>) so the theme is applied
   without a flash of the wrong mode. Kept external rather than inline so it
   survives a strict Content-Security-Policy that blocks inline script. */
(function () {
    var root = document.documentElement;
    root.classList.add('js');

    /* Light is the default on a first visit. Dark is applied only when the
       visitor has chosen it and that choice was saved. The operating-system
       preference is deliberately not consulted: this site designs its own
       light identity and should not silently override it. */
    try {
        var saved = localStorage.getItem('humi-theme');
        if (saved === 'dark') {
            root.classList.add('dark');
            root.style.colorScheme = 'dark';
        } else {
            root.style.colorScheme = 'light';
        }
    } catch (e) {}
})();

/* Google Consent Mode defaults: analytics denied until the visitor chooses.
   dataLayer and gtag are declared here so the consent default is queued even
   if the GTM snippet itself is blocked. */
window.dataLayer = window.dataLayer || [];
function gtag() { dataLayer.push(arguments); }

(function () {
    var stored = null;
    try { stored = localStorage.getItem('humi-consent'); } catch (e) {}
    var granted = stored === 'granted';
    gtag('consent', 'default', {
        ad_storage: 'denied',
        ad_user_data: 'denied',
        ad_personalization: 'denied',
        analytics_storage: granted ? 'granted' : 'denied',
        functionality_storage: 'granted',
        security_storage: 'granted'
    });
    gtag('set', 'ads_data_redaction', true);
    gtag('set', 'url_passthrough', true);
})();

/* Google Tag Manager */
(function (w, d, s, l, i) {
    w[l] = w[l] || [];
    w[l].push({ 'gtm.start': new Date().getTime(), event: 'gtm.js' });
    var f = d.getElementsByTagName(s)[0],
        j = d.createElement(s),
        dl = l != 'dataLayer' ? '&l=' + l : '';
    j.async = true;
    j.src = 'https://www.googletagmanager.com/gtm.js?id=' + i + dl;
    f.parentNode.insertBefore(j, f);
})(window, document, 'script', 'dataLayer', 'GTM-WJKSCNR3');
