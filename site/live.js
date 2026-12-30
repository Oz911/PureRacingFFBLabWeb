/* Fenêtre « Live Discord » de la page d'accueil (Pat, 28/12/2026, maquette « Pit Box · Live Discord du 9/1 »).
   Elle s'ouvre à l'arrivée, se ferme (croix, « Plus tard », Échap, clic à côté) et ne revient plus pour ce visiteur.
   Elle disparaît d'elle-même après la fin du live. Pour la prochaine annonce : changer LIVE ci-dessous (nouvel id). */
(function () {
  var LIVE = {
    id: 'live-2027-01-09',
    fin: new Date('2027-01-09T23:00:00+01:00'),   // plus affichée après cette heure
    jour: 'SAMEDI 9 JANVIER', heure: '21 H',
    video: 'video/live-9-janvier.mp4', affiche: 'video/live-9-janvier.jpg',
    programme: ['PRÉSENTATION', 'PRISE EN MAIN', 'QUESTIONS', 'TES IDÉES'],
  };
  if (new Date() > LIVE.fin) return;
  try { if (localStorage.getItem('prfx-' + LIVE.id) === 'vu') return; } catch (e) {}
  var discord = (window.PRFX && window.PRFX.discord) || 'https://discord.gg/JkhnyX8kEB';

  var css = '@font-face{font-family:"Orbitron PB";src:url(fonts/Orbitron-Black.ttf) format("truetype");font-weight:900;font-display:swap}'
    + '.lv-fond{position:fixed;inset:0;z-index:9999;background:rgba(5,6,9,.74);display:flex;align-items:center;justify-content:center;padding:16px;animation:lvIn .25s ease-out}'
    + '.lv,.lv *{box-sizing:border-box}.lv{position:relative;display:flex;width:860px;max-width:100%;max-height:calc(100vh - 32px);overflow:auto;background:#0E1015;border:1px solid rgba(255,255,255,.14);border-radius:18px;box-shadow:0 40px 120px rgba(0,0,0,.7);color:#fff;font-family:"Barlow Condensed","Bahnschrift SemiBold Condensed","Arial Narrow",sans-serif}'
    + '.lv-vid{position:relative;width:290px;flex:none;background:#000}'
    + '.lv-vbtn{position:absolute;inset:0;width:100%;border:0;padding:0;background:none;cursor:pointer;color:#fff}'
    + '.lv-vid img,.lv-vid video{width:100%;height:100%;min-height:516px;object-fit:cover;display:block}.lv-vid video{position:absolute;inset:0}'
    + '.lv-play{position:absolute;left:50%;top:50%;width:76px;height:76px;margin:-38px 0 0 -38px;border-radius:50%;background:rgba(210,35,46,.92);display:flex;align-items:center;justify-content:center}'
    + '.lv-voir{position:absolute;left:0;right:0;bottom:18px;text-align:center;font-weight:700;font-size:18px;letter-spacing:.06em}'
    + '.lv-vid.on .lv-vbtn{display:none}'
    + '.lv-txt{flex:1;min-width:0;padding:30px 34px 28px 36px;display:flex;flex-direction:column;gap:18px}'
    + '.lv-x{position:absolute;z-index:2;right:14px;top:14px;width:44px;height:44px;border-radius:22px;border:1px solid rgba(255,255,255,.18);background:rgba(255,255,255,.06);color:#fff;font-size:22px;cursor:pointer}'
    + '.lv-x:hover{background:rgba(255,255,255,.14)}'
    + '.lv-haut{display:flex;align-items:center;gap:14px;flex-wrap:wrap}'
    + '.lv-plaque{background:#D2232E;transform:skewX(-14deg);padding:9px 20px;margin-left:4px}'
    + '.lv-plaque span{display:block;transform:skewX(14deg);font-family:"Orbitron PB",sans-serif;font-weight:900;font-size:16px;letter-spacing:.08em;white-space:nowrap}'
    + '.lv-avec{font-weight:700;font-size:17px;letter-spacing:.06em;color:#C9CED6}'
    + '.lv h2{margin:4px 0 0;font-family:"Orbitron PB",sans-serif;font-weight:900;font-style:oblique 12deg;line-height:1.02}'
    + '.lv-sil{background:linear-gradient(180deg,#fff 0%,#C9CED6 55%,#8E949E 100%);-webkit-background-clip:text;background-clip:text;color:transparent}'
    + '.lv-jour{display:block;font-size:34px}.lv-h{display:block;font-size:76px;color:#E8222E;margin-top:6px}'
    + '.lv-places{align-self:flex-start;padding:6px 14px;border:1px solid #45BCEB;border-radius:6px;color:#45BCEB;font-weight:700;font-size:18px;letter-spacing:.08em}'
    + '.lv-prog{display:flex;flex-direction:column;gap:6px;margin:0;padding:0;list-style:none}'
    + '.lv-prog li{display:flex;height:46px;background:rgba(18,21,28,.92);border:1px solid rgba(255,255,255,.1)}'
    + '.lv-prog b{width:58px;background:#fff;color:#07080B;display:flex;align-items:center;justify-content:center;font-family:"Orbitron PB",sans-serif;font-size:20px}'
    + '.lv-prog span{flex:1;display:flex;align-items:center;padding-left:16px;font-family:"Orbitron PB",sans-serif;font-weight:900;font-style:oblique 12deg;font-size:20px}'
    + '.lv-prog li.hot{background:#D2232E}.lv-prog li.hot b{background:#07080B;color:#fff}'
    + '.lv-btns{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-top:4px}'
    + '.lv-go{display:inline-flex;align-items:center;min-height:52px;padding:0 26px;background:#D2232E;color:#fff!important;text-decoration:none;font-weight:700;font-size:21px;letter-spacing:.05em;border-radius:6px}'
    + '.lv-go:hover{background:#B81D27}'
    + '.lv-tard{min-height:52px;padding:0 22px;background:transparent;border:1px solid rgba(255,255,255,.25);color:#fff;font-family:inherit;font-weight:700;font-size:19px;letter-spacing:.05em;border-radius:6px;cursor:pointer}'
    + '.lv-tard:hover{border-color:#fff}'
    + '.lv a:focus-visible,.lv button:focus-visible{outline:2px solid #45BCEB;outline-offset:3px}'
    + '@keyframes lvIn{from{opacity:0}}'
    + '@media (max-width:760px){.lv-fond{padding:10px}.lv{flex-direction:column}.lv-vid{width:100%;height:240px}.lv-vid img{min-height:0;height:240px;object-position:center 30%}.lv-vid.on{height:auto}.lv-vid.on video{position:static;min-height:0;height:auto;max-height:70vh;object-fit:contain}.lv-x{background:rgba(0,0,0,.55)}.lv-jour{font-size:24px}.lv-h{font-size:54px}.lv-txt{padding:20px 16px;gap:14px}.lv-prog li{height:40px}.lv-prog b{width:48px;font-size:16px}.lv-prog span{font-size:16px;padding-left:12px}.lv-go{font-size:18px;padding:0 18px}.lv-tard{font-size:17px;padding:0 16px}}'
    + '.lv-fond.cadre{position:absolute;inset:auto;top:0;left:0;right:0;display:block;padding:0}.lv-fond.cadre .lv{position:absolute;left:0;right:0;margin:0 auto;max-width:calc(100% - 32px)}'
    + '@media (prefers-reduced-motion:reduce){.lv-fond{animation:none}}';

  function ouvrir() {
    var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
    var fond = document.createElement('div'); fond.className = 'lv-fond';
    var prog = LIVE.programme.map(function (p, i) {
      var t = i === LIVE.programme.length - 1 ? '<span>' + p + '</span>' : '<span class="lv-sil">' + p + '</span>';
      return '<li' + (i === LIVE.programme.length - 1 ? ' class="hot"' : '') + '><b>P' + (i + 1) + '</b>' + t + '</li>';
    }).join('');
    fond.innerHTML = '<div class="lv" role="dialog" aria-modal="true" aria-labelledby="lv-titre">'
      + '<div class="lv-vid"><img src="' + LIVE.affiche + '" alt="">'
      + '<button class="lv-vbtn" type="button" aria-label="Voir la vidéo de l\'annonce">'
      + '<span class="lv-play" aria-hidden="true"><svg width="30" height="30" viewBox="0 0 24 24"><path d="M8 5 L19 12 L8 19 Z" fill="#fff"/></svg></span>'
      + '<span class="lv-voir">VOIR LA VIDÉO</span></button></div>'
      + '<div class="lv-txt">'
      + '<button class="lv-x" type="button" aria-label="Fermer">✕</button>'
      + '<div class="lv-haut"><div class="lv-plaque"><span>LIVE DISCORD</span></div><div class="lv-avec">EN DIRECT AVEC ØZ</div></div>'
      + '<h2 id="lv-titre"><span class="lv-jour lv-sil">' + LIVE.jour + '</span><span class="lv-h">' + LIVE.heure + '</span></h2>'
      + '<div class="lv-places">PLACES LIMITÉES</div>'
      + '<ol class="lv-prog" aria-label="Programme">' + prog + '</ol>'
      + '<div class="lv-btns"><a class="lv-go" href="' + discord + '" target="_blank" rel="noopener">REJOINDRE LE DISCORD</a>'
      + '<button class="lv-tard" type="button">PLUS TARD</button></div>'
      + '</div></div>';
    document.body.appendChild(fond);
    // Dans Odoo, la page est un cadre aussi haut qu'elle : « fixed » centrerait la fenêtre au milieu de
    // toute la page. On la place au milieu de la zone visible, mesurée avec IntersectionObserver
    // (même méthode que l'invitation Discord de site.js).
    var io = null;
    if (window.self !== window.top) {
      fond.classList.add('cadre');
      fond.style.height = Math.max(document.documentElement.scrollHeight, document.body.scrollHeight) + 'px';
      var boite = fond.firstChild;
      var placer = function (haut, h, mesure) {
        if (mesure) boite.style.maxHeight = Math.max(420, h - 32) + 'px';
        var max = fond.offsetHeight - boite.offsetHeight - 16;
        boite.style.top = Math.max(16, Math.min(max, haut + (h - boite.offsetHeight) / 2)) + 'px';
      };
      placer(window.scrollY, Math.min(window.innerHeight, (screen.availHeight || 900) * .9));
      if ('IntersectionObserver' in window) {
        io = new IntersectionObserver(function (en) {
          var v = en[0].intersectionRect;
          if (v.height > 40) { placer(v.top + window.scrollY, v.height, true); io.disconnect(); }
        });
        io.observe(fond);
      }
    }
    var avant = document.activeElement;
    function fermer() {
      try { localStorage.setItem('prfx-' + LIVE.id, 'vu'); } catch (e) {}
      var v = fond.querySelector('video'); if (v) v.pause();
      if (io) io.disconnect();
      fond.remove(); document.removeEventListener('keydown', clavier);
      if (avant && avant.focus) avant.focus({ preventScroll: true });
    }
    function clavier(e) {
      if (e.key === 'Escape') { fermer(); return; }
      if (e.key !== 'Tab') return;   // garder le focus dans la fenêtre
      var f = [].filter.call(fond.querySelectorAll('button,a,video'), function (x) { return x.offsetParent !== null; }); var a = f[0], z = f[f.length - 1];
      if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); }
      else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
    }
    document.addEventListener('keydown', clavier);
    fond.addEventListener('click', function (e) { if (e.target === fond) fermer(); });
    fond.querySelector('.lv-x').addEventListener('click', fermer);
    fond.querySelector('.lv-tard').addEventListener('click', fermer);
    fond.querySelector('.lv-go').addEventListener('click', function () { try { localStorage.setItem('prfx-' + LIVE.id, 'vu'); } catch (e) {} });
    var vid = fond.querySelector('.lv-vid');
    fond.querySelector('.lv-vbtn').addEventListener('click', function () {
      vid.classList.add('on');
      var v = document.createElement('video'); v.src = LIVE.video; v.controls = true; v.playsInline = true; v.poster = LIVE.affiche;
      vid.appendChild(v); v.focus(); var p = v.play(); if (p && p.catch) p.catch(function () { v.muted = true; v.play(); });
    });
    fond.querySelector('.lv-go').focus({ preventScroll: true });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { setTimeout(ouvrir, 600); });
  else setTimeout(ouvrir, 600);
})();
