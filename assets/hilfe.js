/* condooOS Hilfe: Hell/Dunkel-Umschalter (merkt sich die Wahl im Browser) */
(function(){
  var r=document.documentElement, k='condoo-hilfe-theme';
  try{var s=localStorage.getItem(k); if(s) r.setAttribute('data-theme',s);}catch(e){}
  function dark(){var t=r.getAttribute('data-theme'); return t?t==='dark':matchMedia('(prefers-color-scheme: dark)').matches;}
  document.addEventListener('click',function(e){
    var b=e.target.closest('.mode'); if(!b) return;
    var n=dark()?'light':'dark'; r.setAttribute('data-theme',n);
    try{localStorage.setItem(k,n);}catch(e){}
  });
})();
