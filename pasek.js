// Mały pasek na górze każdej wersji: powrót do listy, przełącznik wersji i schematu kolorów.
(function(){
  var cz=location.pathname.split("/").filter(Boolean);
  var biezaca=cz[cz.length-1]; if(/\.html?$/.test(biezaca)) biezaca=cz[cz.length-2];

  // Schematy kolorów: p = główny, pd = główny ciemny, a = akcent (przyciski), t = jasne tło sekcji, bg = tło strony, ink = tekst
  var PALETY=[
    {id:"oryginalna",nazwa:"Oryginalne kolory"},
    {id:"szalwia",nazwa:"Szałwia (zieleń logo)",p:"#4f6b57",pd:"#3b5243",a:"#d9a05b",t:"#e8efe9",bg:"#f7f5ef",ink:"#23302a"},
    {id:"terakota",nazwa:"Terakota",p:"#9a4a2f",pd:"#763621",a:"#e9b872",t:"#f6e7dc",bg:"#fbf5ef",ink:"#2e211c"},
    {id:"ocean",nazwa:"Ocean",p:"#1f4e79",pd:"#153a5b",a:"#f2b544",t:"#e3edf6",bg:"#f6f9fc",ink:"#1a2633"},
    {id:"lawenda",nazwa:"Lawenda",p:"#5b4b8a",pd:"#45386b",a:"#e8a0bf",t:"#eeeaf7",bg:"#faf8fd",ink:"#26213a"},
    {id:"grafit",nazwa:"Grafit i złoto",p:"#2f2f33",pd:"#1d1d20",a:"#c9a96e",t:"#ececea",bg:"#f7f6f3",ink:"#1d1d20"},
    {id:"wariant-a",nazwa:"Wariant A: granat i żółty",p:"#2E4B5B",pd:"#223A48",a:"#DF9A7E",t:"#E4EDE7",bg:"#F9F6F0",ink:"#1E2A30",cta:"#E5B95C"},
    {id:"wariant-b",nazwa:"Wariant B: granat i drewno",p:"#2E4B5B",pd:"#223A48",a:"#CFA67B",t:"#E8EEE8",bg:"#FAF8F5",ink:"#1E2A30",cta:"#D98A6C"}
  ];
  function zastosuj(id){
    var r=document.documentElement.style;
    ["--morze","--morze-d","--brzoskw","--mieta","--krem","--ink","--terra","--terra-d","--oliwka","--akcent","--cta"].forEach(function(v){r.removeProperty(v);});
    var p=PALETY.filter(function(x){return x.id===id;})[0];
    if(!p||!p.p) return;
    var m={"--morze":p.p,"--morze-d":p.pd,"--brzoskw":p.a,"--mieta":p.t,"--krem":p.bg,"--ink":p.ink,
           "--terra":p.p,"--terra-d":p.pd,"--oliwka":p.pd,"--akcent":p.p,"--cta":p.cta||p.p};
    for(var k in m) r.setProperty(k,m[k]);
  }
  var zapisana="oryginalna"; try{zapisana=localStorage.getItem("upaya-kolory")||"oryginalna";}catch(e){}
  zastosuj(zapisana);

  var bar=document.createElement("div");
  bar.style.cssText="position:fixed;top:0;left:0;right:0;z-index:9999;height:38px;background:rgba(0,0,0,.8);color:#fff;font:13px system-ui,sans-serif;padding:0 10px;display:flex;gap:8px;align-items:center;justify-content:center";
  var a=document.createElement("a");a.href="../index.html";a.textContent="← lista";a.style.cssText="color:#fff;white-space:nowrap";
  var s=document.createElement("select");s.setAttribute("aria-label","Wersja strony");s.style.cssText="font-size:13px;padding:3px 6px;max-width:calc(100vw - 200px);min-width:0;flex:0 1 auto";
  WERSJE.forEach(function(w){var o=document.createElement("option");o.value="../"+w.folder+"/index.html";o.textContent=w.data+" · "+w.nazwa;if(w.folder===biezaca)o.selected=true;s.appendChild(o);});
  s.onchange=function(){location.href=s.value;};
  var k=document.createElement("select");k.setAttribute("aria-label","Schemat kolorów");k.title="Schemat kolorów";k.style.cssText="font-size:13px;padding:3px 6px;max-width:120px;flex:0 0 auto";
  PALETY.forEach(function(p){var o=document.createElement("option");o.value=p.id;o.textContent="🎨 "+p.nazwa;if(p.id===zapisana)o.selected=true;k.appendChild(o);});
  k.onchange=function(){zastosuj(k.value);try{localStorage.setItem("upaya-kolory",k.value);}catch(e){}};
  bar.appendChild(a);bar.appendChild(s);bar.appendChild(k);
  /* pasek wyłączony na stronie */
})();
