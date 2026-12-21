# How a page tells a load of its own from a move inside the site, shared by the homepage (splash.py) and About
# (build.py). A move inside the site (one of its links, scrolling between the homepage and About, Back or Forward)
# leaves the next page a one-shot mark; a first visit, a reload, the address typed, a bookmark, a link from
# elsewhere or a new tab has none, and the page plays its opening. The mark is read once and expires after 10 s,
# so a link opened in a new tab or a move that never happened can't silence a later load. The referrer is only a
# fallback for when session storage is unavailable: some hosts and browsers leave it empty.
INSIDE_JS = ("(function(){var k='tl-inside',n=((performance.getEntriesByType&&performance.getEntriesByType('navigation')[0])||{}).type,"
  "i=n==='back_forward';try{var t=+sessionStorage.getItem(k);sessionStorage.removeItem(k);if(t&&n!=='reload'&&Date.now()-t<1e4)i=true}"
  "catch(e){try{i=i||(n==='navigate'&&new URL(document.referrer).origin===location.origin)}catch(e2){}}"
  "window.tlInside=i;window.tlLeave=function(){try{sessionStorage.setItem(k,String(Date.now()))}catch(e){}};"
  "document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');"
  "if(!a||e.defaultPrevented||e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||a.target||a.hasAttribute('download')"
  "||a.origin!==location.origin||(a.pathname===location.pathname&&a.hash))return;window.tlLeave()})})();")
