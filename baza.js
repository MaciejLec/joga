// Wspólne zachowania wersji 4-7: menu, zakładki, quiz, filtr cennika, ruch przy przewijaniu.
(function(){
  var d=document,root=d.documentElement,ruch=!matchMedia("(prefers-reduced-motion: reduce)").matches;
  root.classList.add("js");

  // Teksty interfejsu. Domyślnie po polsku; wersje językowe (v8/en, v8/uk, v8/ko) podają własne w window.UPAYA_TXT przed tym plikiem.
  var TX=Object.assign({
    menu:"Menu",zamknij:"Zamknij",quizTytul:"Dobierz zajęcia dla siebie",dlaCiebie:"Dla Ciebie:",
    zapisz:"Zapisz się na te zajęcia",wstecz:"Wróć do poprzedniego pytania",zmien:"Zmień odpowiedzi",
    u_plecy:"Przed zajęciami powiedz nauczycielowi o dolegliwościach. Dobierze pozycje i pomoce.",
    u_rano:"W grafiku szukaj zajęć porannych.",u_wieczor:"W grafiku szukaj zajęć wieczornych.",u_weekend:"W grafiku szukaj zajęć w weekend.",
    P:[["Czy ćwiczysz już jogę?",[["nie","Nie, to mój pierwszy raz"],["troche","Trochę próbowałam, próbowałem"],["tak","Tak, regularnie"]]],
       ["Czego szukasz?",[["plecy","Zdrowych pleców"],["spokoj","Spokoju"],["sila","Siły"]]],
       ["Kiedy masz czas?",[["rano","Rano"],["wieczor","Wieczorem"],["weekend","W weekend"]]]],
    R:{kurs:["Kurs Podstawy Jogi","Stała grupa i 8 spotkań od zera.","360 zł za 8 spotkań"],
       joga0:["Joga 0","Otwarte zajęcia dla początkujących. Dołączasz w dowolnym tygodniu.","60 zł za wejście, karnety od 200 zł"],
       power:["Power Joga","Siła, mobilność i balans dla osób, które lubią wyzwania.","60 zł za wejście, karnety od 200 zł"],
       inne:["Joga I lub Joga II","Pogłębiona praktyka metodą Iyengara. Poziom dobierzesz z nauczycielem.","60 zł za wejście, karnety od 200 zł"]}
  },window.UPAYA_TXT||{});
  function all(s,e){return [].slice.call((e||d).querySelectorAll(s));}

  // Menu na telefonie
  var b=d.querySelector(".burger");
  function menu(on){d.body.classList.toggle("menu",on);b.setAttribute("aria-expanded",on);b.textContent=on?TX.zamknij:TX.menu;}
  if(b){b.onclick=function(){menu(!d.body.classList.contains("menu"));};
    all("header nav a").forEach(function(a){a.addEventListener("click",function(){menu(false);});});
    /* link z menu: przewiń tak, by pierwsza treść sekcji była tuż pod nagłówkiem */
    all("header nav a[href^='#']").forEach(function(a){a.addEventListener("click",function(e){
      var id=a.getAttribute("href"),t=d.querySelector(id);if(!t)return;e.preventDefault();
      var hd=d.querySelector("header"),dest=t.firstElementChild||t,
          y=dest.getBoundingClientRect().top+scrollY-(hd?hd.getBoundingClientRect().bottom:0)-40;
      scrollTo({top:Math.max(0,y),behavior:"smooth"});
      if(history.replaceState)history.replaceState(null,"",id);});});
    d.addEventListener("keydown",function(e){if(e.key==="Escape"&&d.body.classList.contains("menu")){menu(false);b.focus();}});}

  // Logotypy kart: jeśli pliku nie ma w img/, zostaje nazwa tekstem
  all(".karta-p[data-logo]").forEach(function(k){var i=new Image();i.alt=k.textContent;i.onload=function(){k.textContent="";k.appendChild(i);};i.src="../img/"+k.dataset.logo;});

  // Zakładki (poziomy, ścieżka, punkty na zdjęciu)
  all("[role=tablist]").forEach(function(l){
    var t=all("[role=tab]",l);
    function pokaz(x,f){t.forEach(function(q){var on=q===x;q.setAttribute("aria-selected",on);q.tabIndex=on?0:-1;d.getElementById(q.getAttribute("aria-controls")).hidden=!on;});if(f)x.focus();}
    t.forEach(function(x,i){x.onclick=function(){pokaz(x);};x.onkeydown=function(e){
      var k={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];if(k){e.preventDefault();pokaz(t[(i+k+t.length)%t.length],true);}};});
    pokaz(t[0]);
  });

  // Filtr cennika
  all("[data-filtr]").forEach(function(f){f.onclick=function(){
    all("[data-filtr]").forEach(function(x){x.setAttribute("aria-pressed",x===f);});
    all("tr[data-g]").forEach(function(r){r.hidden=f.dataset.filtr!=="all"&&r.dataset.g!==f.dataset.filtr;});};});

  // Quiz
  var P=TX.P;
  function wynik(o){
    var r;
    if(o[0]==="nie") r=TX.R.kurs;
    else if(o[0]==="troche") r=TX.R.joga0;
    else if(o[1]==="sila") r=TX.R.power;
    else r=TX.R.inne;
    var u=[];
    if(o[1]==="plecy") u.push(TX.u_plecy);
    u.push({rano:TX.u_rano,wieczor:TX.u_wieczor,weekend:TX.u_weekend}[o[2]]);
    return {n:r[0],d:r[1],c:r[2],u:u.join(" ")};
  }
  all("[data-quiz]").forEach(function(q){
    var o=[],i=0;
    function el(t,c,x){var e=d.createElement(t);if(c)e.className=c;if(x)e.textContent=x;return e;}
    function rys(fokus){
      q.textContent="";q.appendChild(el("h2","",TX.quizTytul));
      var tor=el("div","tor"),pas=el("i");tor.appendChild(pas);q.appendChild(tor);pas.style.width=(i/3*100)+"%";
      requestAnimationFrame(function(){pas.style.width=(Math.min(i+1,3)/3*100)+"%";});
      var h;
      if(i<3){h=el("h3","",P[i][0]);q.appendChild(h);
        P[i][1].forEach(function(a){var k=el("button","o",a[1]);k.type="button";k.onclick=function(){o[i]=a[0];i++;rys(true);};q.appendChild(k);});
      }else{var w=wynik(o);h=el("h3","",TX.dlaCiebie);q.appendChild(h);
        q.appendChild(el("p","nazwa",w.n));q.appendChild(el("p","",w.d));q.appendChild(el("p","",w.c));q.appendChild(el("p","cichy",w.u));
        var a=el("a","btn",TX.zapisz);a.href="https://wod.guru/grafik/jogaupaya";q.appendChild(a);q.appendChild(el("br"));}
      if(i>0){var z=el("button","wstecz",i<3?TX.wstecz:TX.zmien);z.type="button";z.onclick=function(){i=i<3?i-1:0;rys(true);};q.appendChild(z);}
      h.tabIndex=-1;if(fokus)h.focus({preventScroll:true});
    }
    rys(false);
  });

  // Ruch: nagłówek, powolne powiększenie zdjęcia, rysowana oś
  var g=d.querySelector("header"),zoom=all("[data-zoom]"),os=all("[data-os]"),ost=0,czeka=false;
  function krok(){czeka=false;var y=scrollY,H=innerHeight;
    if(g){g.classList.toggle("zjechal",y>20);
      if(g.hasAttribute("data-baner"))g.classList.toggle("baner",y>180);
      if(g.hasAttribute("data-baner")){var lg=g.querySelector(".logo"),li=lg&&lg.querySelector("img"),zw=g.classList.contains("baner");var wid=innerWidth>760;if(li)li.style.height=zw?(wid?"70px":"44px"):"";if(lg)lg.style.top=zw?(wid?"-10px":"-6px"):"";}
      if(g.hasAttribute("data-chowaj")){if(y<200||y<ost-4)g.classList.remove("schowany");else if(y>ost+4&&!d.body.classList.contains("menu")&&!g.contains(d.activeElement))g.classList.add("schowany");}}
    var dl=d.querySelector(".dol");if(dl){var kt=d.getElementById("kontakt"),ft=d.querySelector("footer"),kk=kt?kt.getBoundingClientRect().top:1e9,fk=ft?ft.getBoundingClientRect().top:1e9;dl.classList.toggle("skryty",kk<H*.6||fk<H);}
    ost=y;
    if(ruch)zoom.forEach(function(e){e.style.transform="scale("+(1+Math.min(1,y/H)*.03)+")";});
    os.forEach(function(e){var r=e.getBoundingClientRect();e.style.setProperty("--p",ruch?Math.max(0,Math.min(1,(H*.7-r.top)/r.height)):1);});}
  addEventListener("scroll",function(){if(!czeka){czeka=true;requestAnimationFrame(krok);}},{passive:true});
  addEventListener("resize",krok);krok();
  if(g)g.addEventListener("focusin",function(){g.classList.remove("schowany");});

  // Ruch kursora: warstwy przesuwają się o maks. 8 px
  if(ruch&&matchMedia("(hover: hover)").matches)all("[data-kursor]").forEach(function(s){
    var w=all("[data-gl]",s);
    var px=0,py=0,pq=false;s.addEventListener("pointermove",function(e){px=e.clientX/innerWidth*2-1;py=e.clientY/innerHeight*2-1;if(!pq){pq=true;requestAnimationFrame(function(){pq=false;w.forEach(function(k){k.style.translate=(px*k.dataset.gl)+"px "+(py*k.dataset.gl)+"px";});});}});
    s.addEventListener("pointerleave",function(){w.forEach(function(k){k.style.translate="0px 0px";});});});
})();
// Telefon: przycisk „Zobacz więcej” pokazuje ukryte pozycje w danej sekcji
document.querySelectorAll('[data-rozwin]').forEach(function(b){b.addEventListener('click',function(){var box=b.closest('.m-box');if(!box)return;var o=box.classList.toggle('m-open');b.textContent=o?b.dataset.zwin:b.dataset.wiecej;});});
