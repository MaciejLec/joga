// Mały pasek na górze każdej wersji: powrót do listy, przełącznik wersji i schematu kolorów.
(function(){
  var cz=location.pathname.split("/").filter(Boolean);
  var biezaca=cz[cz.length-1]; if(/\.html?$/.test(biezaca)) biezaca=cz[cz.length-2];

  // Schematy kolorów: p = główny, pd = główny ciemny, a = akcent (przyciski), t = jasne tło sekcji, bg = tło strony, ink = tekst
  var PALETY=[
    {id:"oryginalna",nazwa:"Oryginalne kolory"},
    {id:"wariant-a",nazwa:"Wariant A: granat i żółty",p:"#2E4B5B",pd:"#223A48",a:"#DF9A7E",t:"#E4EDE7",bg:"#F9F6F0",ink:"#1E2A30",cta:"#E5B95C",ctaInk:"#1E2A30"},
    {id:"wariant-b",nazwa:"Wariant B: granat i drewno",p:"#2E4B5B",pd:"#223A48",a:"#CFA67B",t:"#E8EEE8",bg:"#FAF8F5",ink:"#1E2A30",cta:"#D98A6C",ctaInk:"#1E2A30"},
    {id:"boho",nazwa:"Boho: teal i rdza (mandala)",p:"#204C55",pd:"#173840",a:"#A55033",t:"#E4ECEA",bg:"#F7F1E8",ink:"#1E2A2C",cta:"#A55033",ctaInk:"#FFFFFF"},
    {id:"amanecer",nazwa:"Amanecer: wschód (mandala)",p:"#5E5840",pd:"#433E2E",a:"#DFA18C",t:"#F3E6E0",bg:"#FBF5F2",ink:"#2E2A22",cta:"#C98A72",ctaInk:"#1E1A14"},
    {id:"oliwka",nazwa:"Oliwka i popiół (premium)",p:"#3A4A31",pd:"#2B3824",a:"#94724C",t:"#E6E0D2",bg:"#F6F2EA",ink:"#262A22",cta:"#707751",ctaInk:"#FFFFFF"},
    {id:"szalwia-kamien",nazwa:"Szałwia i kamień (premium)",p:"#52514A",pd:"#3C3B36",a:"#A5957B",t:"#E3E7DC",bg:"#F7F5EE",ink:"#2A2A26",cta:"#76775A",ctaInk:"#FFFFFF"},
    {id:"spokojne",nazwa:"Spokojne zmysły (premium)",p:"#4A4F4B",pd:"#363A37",a:"#ADC1B6",t:"#E9EEE9",bg:"#F8F4EC",ink:"#2A2D2B",cta:"#ADC1B6",ctaInk:"#1E2A30"}
  ];
  function zastosuj(id){
    var r=document.documentElement.style;
    ["--morze","--morze-d","--brzoskw","--mieta","--krem","--ink","--terra","--terra-d","--oliwka","--akcent","--cta","--cta-ink"].forEach(function(v){r.removeProperty(v);});
    var p=PALETY.filter(function(x){return x.id===id;})[0];
    if(!p||!p.p) return;
    var m={"--morze":p.p,"--morze-d":p.pd,"--brzoskw":p.a,"--mieta":p.t,"--krem":p.bg,"--ink":p.ink,
           "--terra":p.p,"--terra-d":p.pd,"--oliwka":p.pd,"--akcent":p.p,"--cta":p.cta||p.p,"--cta-ink":p.ctaInk||p.ink||"#1E2A30"};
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
