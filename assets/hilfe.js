/* condooOS Hilfe: Hell/Dunkel-Umschalter (merkt sich die Wahl im Browser) und Knopf „Zurück zur Übersicht“ */
(function(){
  var r=document.documentElement, k='condoo-hilfe-theme';
  try{var s=localStorage.getItem(k); if(s) r.setAttribute('data-theme',s);}catch(e){}
  function dark(){var t=r.getAttribute('data-theme'); return t?t==='dark':matchMedia('(prefers-color-scheme: dark)').matches;}
  document.addEventListener('click',function(e){
    var b=e.target.closest('.mode'); if(!b) return;
    var n=dark()?'light':'dark'; r.setAttribute('data-theme',n);
    try{localStorage.setItem(k,n);}catch(e){}
  });
  // Kam man direkt von der Übersicht (Kategorie, Suche …), geht es genau dorthin zurück. Sonst gilt der Link zur Kategorie.
  document.addEventListener('click',function(e){
    var b=e.target.closest('.zurueck'); if(!b||e.metaKey||e.ctrlKey||e.shiftKey||e.button) return;
    var start=new URL('../',location.href), von=document.referrer.split('#')[0].split('?')[0];
    if(history.length>1&&!location.hash&&(von===start.href||von===start.href+'index.html')){e.preventDefault();history.back();}
  });
})();
