/* [1.4.1] #8 #28 barra de ação mais baixa; vistas (Aéreo/Médio/Perto), sala e troca de andar voltam para a barra,
   no espaço vazio à direita (antes ficavam escondidos no painel Explorar) */
(()=>{
 const CSS=`
html body #hc-integrated .hc-city-console{padding:4px 12px!important}
html body #hc-integrated .hc-city-console .hc-dashboard{padding:0!important;gap:7px!important;align-items:center!important;min-height:0!important}
html body #hc-integrated section.hc-city-console.hc-city-console :is(.hc-dashboard > .hc-padrao, .hc-action-dock > .hc-action){height:48px!important;min-height:48px!important;min-width:64px!important;width:auto!important;padding:2px 8px!important;font-size:12px!important;gap:1px!important}
html body #hc-integrated section.hc-city-console.hc-city-console :is(.hc-dashboard > .hc-padrao, .hc-action-dock > .hc-action) svg{width:18px!important;height:18px!important}
html body #hc-integrated .hc-city-console .hc-dashboard > .hc-nav-toggle.hc-padrao{display:none!important}
html body #hc-integrated .hc-city-console .hc-game-clock{display:grid!important;grid-template-columns:auto auto!important;column-gap:9px!important;row-gap:1px!important;align-items:center!important;align-content:center!important}
html body #hc-integrated .hc-city-console .hc-game-clock .hc-clock-line{grid-row:1 / 3!important;grid-column:1!important}
html body #hc-integrated .hc-city-console .hc-game-clock :is(.hc-clock-date,.hc-clock-shift){grid-column:2!important;font-size:11px!important;line-height:1.25!important;margin:0!important}
html body #hc-integrated .hc-city-console .hc-game-clock .hc-clock-progress{grid-column:1 / -1!important;margin-top:3px!important}
html body #hc-integrated .hc-city-console .hc-game-clock :is(.hc-clock-date,.hc-clock-shift){white-space:nowrap!important;overflow:visible!important}
html body #hc-integrated .hc-city-console .hc-dashboard > .hc-nav.hc-nav-barra{display:grid!important;grid-template-columns:auto auto!important;grid-template-rows:22px 22px!important;grid-template-areas:"zoom andar" "sala ir"!important;gap:4px 5px!important;align-items:stretch!important;flex:none!important;margin:0 4px 0 auto!important;padding:0!important;background:none!important;border:0!important;box-shadow:none!important;width:auto!important;height:auto!important;min-height:0!important;position:static!important;overflow:visible!important}
html body #hc-integrated .hc-city-console .hc-nav-barra :is(.hc-nav-heading,#hc-location,#hc-floor-name,.hc-destination>span){display:none!important}
html body #hc-integrated .hc-city-console .hc-nav-barra .hc-zoom{grid-area:zoom!important;display:flex!important;flex-direction:row!important;gap:3px!important;margin:0!important}
html body #hc-integrated .hc-city-console .hc-nav-barra .hc-destination{grid-area:sala!important;display:flex!important;margin:0!important}
html body #hc-integrated .hc-city-console .hc-nav-barra #hc-go-room{grid-area:ir!important}
html body #hc-integrated .hc-city-console .hc-nav-barra #hc-floor-controls{grid-area:andar!important;display:flex!important;margin:0!important}
html body #hc-integrated .hc-city-console .hc-nav-barra :is(button,select){height:22px!important;min-height:0!important;padding:0 9px!important;font-size:12px!important;line-height:1!important;border-radius:6px!important;margin:0!important;white-space:nowrap!important;box-shadow:none!important}
html body #hc-integrated .hc-city-console .hc-nav-barra .hc-zoom button{flex:1 1 0!important;width:auto!important}
html body #hc-integrated .hc-city-console .hc-nav-barra :is(.hc-destination select,#hc-go-room,#hc-floor){width:100%!important;max-width:none!important}
html body #hc-integrated .hc-city-console .hc-nav-barra select{padding:0 4px!important}
html body #hc-integrated .hc-city-console .hc-nav-barra #hc-floor{background:#f0c654!important;color:#3b2a05!important;font-weight:700!important;border:1px solid #c99a24!important}
html body #hc-integrated .hc-city-console .hc-dashboard > .hc-game-clock{width:auto!important;max-width:none!important;min-width:0!important;overflow:visible!important}
html body #hc-integrated section.hc-city-console{padding:6px 12px!important;min-height:0!important;height:auto!important}
/* [1.4.1] #9 Configurações: lista de sons em duas colunas */
.hc-sons-lista{display:grid;grid-template-columns:1fr 1fr;gap:2px 16px;margin:10px 0 8px}
.hc-sons-lista strong{grid-column:1 / -1;margin-bottom:2px}
.hc-sons-lista label{display:flex;align-items:center;gap:6px}
`;
 const st=document.createElement('style');st.id='hc-barra-141';st.textContent=CSS;document.head.append(st);
 const montar=()=>{const root=document.getElementById('hc-integrated'),dash=root?.querySelector('.hc-dashboard'),save=root?.querySelector('#hc-save-open'),
   nav=root?.querySelector('#hc-city-explore')||root?.querySelector('.hc-controls>.hc-nav');
  if(!dash||!save||!nav||!root.querySelector('.hc-campaign-launch'))return false;
  if(nav.parentElement!==dash){nav.classList.add('hc-nav-barra');dash.insertBefore(nav,save);root.classList.remove('hc-nav-open');}
  const go=nav.querySelector('#hc-go-room');if(go&&go.textContent!=='Ir')go.textContent='Ir';
  return true;};
 const t=setInterval(()=>{if(montar())clearInterval(t);},300);
})();
