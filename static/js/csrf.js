/* Read by page scripts that POST with fetch; CSRFProtect requires the token on
   every unsafe method, not just on regular form submits. External so it is not
   lost to a CSP that forbids inline script. */
var csrfToken = (document.querySelector('meta[name="csrf-token"]') || {}).content || '';
