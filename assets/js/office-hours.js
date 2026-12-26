(() => {
  const byId = id => document.getElementById(id);
  const widget = byId('next-oh');
  const calendar = byId('oh');
  const booking = 'https://calendar.app.google/dnYT3aAczHhPdeuVA';
  const zoom = 'https://umich.zoom.us/j/92715921873';
  const kinds = {all:'All events',campus:'In person',remote:'Zoom drop-in',book:'By appointment',class:'Lectures & labs',hw:'Homework'};
  const date = (week, i) => {
    const d = new Date(week.monday+'T12:00:00');
    d.setDate(d.getDate()+i);
    return d;
  };
  const fmt = (d, options) => d.toLocaleDateString('en-US',options);
  const time = h => (Math.floor(h)%12 || 12)+(h%1 ? ':'+String(Math.round(h%1*60)).padStart(2,'0'):'');
  const times = (a,b) => time(a)+(a<12 && b>=12?' AM':'')+'-'+time(b)+(b<12?' AM':' PM');
  const eastern = () => new Date().toLocaleString('sv-SE',{timeZone:'America/Detroit'});
  let weeks, index=0, filter='all', loading=false;
  if(widget){
    // The clock shows current Ann Arbor time, including daylight saving.
    const syncClock=()=>{
      const [h,m,s]=eastern().split(' ')[1].split(':').map(Number);
      widget.querySelector('.hour').setAttribute('transform','rotate('+(h*30+m/2)+' 20 20)');
      widget.querySelector('.minute').setAttribute('transform','rotate('+(m*6+s/10)+' 20 20)');
      widget.querySelector('.second').style.animationDelay='-'+s+'s';
    };
    syncClock();
    setInterval(syncClock,60000);
    document.addEventListener('visibilitychange',()=>{if(!document.hidden) syncClock()});
  }
  function showNext() {
    const now = Date.parse(eastern().replace(' ','T')+'Z');
    const link = widget.querySelector('a');
    for (const w of weeks) {
      for (const [i,events] of w.days.entries()) {
        const d = date(w,i);
        for (const [a,b,k,name,place] of events) {
          if (!['campus','remote'].includes(k)) continue;
          const midnight = Date.UTC(d.getFullYear(),d.getMonth(),d.getDate());
          if (now>=midnight+b*3600000) continue;
          widget.querySelector('strong').textContent = now>=midnight+a*3600000?'Office hours now':'Next office hours';
          widget.querySelector(".oh-details").textContent = fmt(d,{weekday:'short',month:'short',day:'numeric'})+'\n'+times(a,b)+' ET\n'+name+' · '+place;
          link.href = '/calendar/?week='+w.monday;
          return;
        }
      }
    }
    widget.querySelector('strong').textContent='Office hours';
    link.href='/calendar/';
    widget.querySelector('.oh-details').textContent='View the full schedule';
  }
  // Read the same Jekyll modules used by the course homepage.
  const schedule=new Map();
  if(calendar) for(const module of JSON.parse(byId('course-dates').textContent)){
    for(const day of module.days || []){
      for(const event of day.events || []){
        if(!['lecture','hw'].includes(event.type)) continue;
        const item=schedule.get(day.date) || {};
        const text=new DOMParser().parseFromString(event.title,'text/html').body.textContent;
        item[event.type]={name:event.name,title:text,link:'/#'+module.week};
        schedule.set(day.date,item);
      }
    }
  }
  const feedBase=calendar?.dataset.feedBase || widget?.dataset.feedBase;
  const feedUrl=(name,force)=>feedBase ? feedBase+'/'+name+'.json' : '/api/'+name+(force?'?refresh=1':'');
  let available, checking=false, expires, staleTimer, current;
  const cacheKey='eecs245-wn27-schedule:'+(feedBase || 'preview');
  const maxAge=15*60*1000;
  function validSchedule(data){
    return Number.isFinite(Date.parse(data?.checked)) && Date.parse(data.checked)<=Date.now()+60000 &&
      Array.isArray(data.weeks) && data.weeks.length>0 &&
      data.weeks.every(w=>/^2027-\d\d-\d\d$/.test(w.monday) && Array.isArray(w.days) &&
        w.days.length===7 && w.days.every(day=>Array.isArray(day) && day.every(e=>Array.isArray(e) && e.length>=5)));
  }
  function readSaved(){
    try{
      const saved=JSON.parse(localStorage.getItem(cacheKey));
      if(validSchedule(saved)) return saved;
    }catch{} // Storage is optional.
  }
  function showStatus(){
    clearTimeout(staleTimer);
    const stamp=Date.parse(current?.checked);
    const remaining=stamp+maxAge-Date.now();
    const fresh=remaining>0;
    if(fresh) staleTimer=setTimeout(showStatus,remaining+1);
    if(widget){
      if(fresh) showNext();
      else {
        widget.querySelector('strong').textContent='Office hours';
        widget.querySelector('a').href='/calendar/';
        widget.querySelector('.oh-details').textContent='Check Google Calendar for updates';
      }
    }
    if(!calendar) return;
    const status=byId('checked');
    if(!current){
      status.textContent='Schedule unavailable. See the course Google Calendar below.';
      return;
    }
    const when=new Date(stamp).toLocaleString('en-US',{month:'short',day:'numeric',hour:'numeric',minute:'2-digit',timeZone:'America/Detroit'});
    status.textContent=fresh ? 'Updated '+when+' ET · Every 5 min' :
      'Schedule may be out of date. Last updated '+when+' ET. Check Google Calendar below.';
  }
  function render(){
    const w=weeks[index], first=date(w,0), last=date(w,6);
    byId('range').textContent=fmt(first,{month:'long',day:'numeric'})+'-'+(first.getMonth()===last.getMonth()?last.getDate():fmt(last,{month:'short',day:'numeric'}))+', '+last.getFullYear();
    byId('prev').disabled=index===0;
    byId('next').disabled=index===weeks.length-1;
    const days=byId('days');
    days.replaceChildren();
    const details=w.days.map((_,i)=>schedule.get(date(w,i).toLocaleDateString('sv-SE')) || {});
    const due=['all','hw'].includes(filter);
    const note=byId('booking-note');
    note.hidden=!!available;
    note.textContent=checking?'Checking Zoom times…':'';
    if(!available && !checking){
      const link=document.createElement('a');
      Object.assign(link,{href:booking,target:'_blank',rel:'noopener',textContent:'Check Zoom times on Google Calendar ↗'});
      note.append(link);
    }
    const weekDays=w.days.map((events,i)=>{
      const day=date(w,i).toLocaleDateString('sv-SE');
      const list=events.filter(e=>!(e[2]==='book' && e[3]==='Suraj'));
      for(const [key,t] of available || []){
        if(key!==day || key+' '+String(Math.floor(t)).padStart(2,'0')+':'+String(t*60%60).padStart(2,'0')<=eastern().slice(0,16)) continue;
        const prev=list.at(-1);
        if(prev?.[5] && prev[1]===t) prev[1]+=0.25;
        else list.push([t,t+0.25,'book','Suraj','Zoom',true]);
      }
      return list;
    });
    const eventsOfWeek=weekDays.flat();
    const start=Math.floor(Math.min(11,...eventsOfWeek.map(e=>e[0])));
    const end=Math.ceil(Math.max(15,...eventsOfWeek.map(e=>e[1])));
    // Keep a common minute scale across the week. Fold only entirely empty hours.
    const bands=[];
    const row=new Map();
    let line=3; // Date header and top margin occupy the first two rows.
    for(let h=start;h<end;h++){
      if((h<11 || h>=15) && !eventsOfWeek.some(([a,b])=>a<h+1 && b>h)){
        if(bands.at(-1)?.gap) bands.at(-1).end=h+1;
        else bands.push({gap:true,h,end:h+1,line:line++});
      }else{
        bands.push({h,line});
        row.set(h,line);
        line+=60;
      }
    }
    days.style.gridTemplateColumns='43px '+weekDays.map((events,i)=>{
      if(events.some(e=>e[2]==='class')) return 'minmax(118px,1.65fr)';
      if(events.length) return 'minmax(96px,1.3fr)';
      return details[i].hw?'minmax(83px,1fr)':'minmax(59px,.8fr)';
    }).join(' ');
    const tracks=bands.map(b=>b.gap?'20px':'repeat(60,minmax(0,1fr))');
    days.style.setProperty('--tracks',['51px','12px',...tracks,'12px'].join(' '));
    days.classList.toggle('dense',bands.filter(b=>!b.gap).length>4);
    function addRules(parent,axis=false){
      for(const band of bands){
        const rule=document.createElement('div');
        rule.className=band.gap?'oh-gap':'oh-rule';
        rule.style.gridRow=band.line+' / span '+(band.gap?1:60);
        if(axis) rule.textContent=band.gap?'⋯':time(band.h)+(band.h<12?' AM':' PM');
        else if(band.gap && parent.dataset.day==='3') rule.textContent=times(band.h,band.end);
        parent.append(rule);
      }
    }
    const axis=document.createElement('div');
    axis.className='oh-axis';
    axis.innerHTML='<div class="oh-date">ET</div>';
    addRules(axis,true);
    days.append(axis);
    weekDays.forEach((events,i)=>{
      const column=document.createElement('div'), d=date(w,i);
      column.className='oh-column';
      column.dataset.day=i;
      column.innerHTML='<div class="oh-date">'+fmt(d,{weekday:'short'})+'<b>'+d.getDate()+'</b></div>';
      const {lecture,hw}=details[i];
      if(hw && due){
        const deadline=document.createElement('a');
        deadline.className='deadline';
        deadline.href=hw.link;
        deadline.title=hw.title;
        deadline.textContent=hw.name+' due';
        deadline.setAttribute('aria-label',hw.name+' '+hw.title);
        column.firstChild.append(deadline);
      }
      addRules(column);
      for(const [a,b,k,name,place,live] of events) {
        if(filter!=='all' && filter!==k) continue;
        const url=live?null:k==='book'?booking:k==='remote'?zoom:null;
        const card=document.createElement(url?'a':'div');
        card.className='oh-event '+k;
        card.style.gridRow=(row.get(Math.floor(a))+Math.round((a%1)*60))+' / span '+Math.round((b-a)*60);
        if(url) Object.assign(card,{href:url,target:'_blank',rel:'noopener'});
        const action=k==='book'?'Book a time ↗':k==='remote'?'Join Zoom ↗':place;
        const lines=[['b',times(a,b)]];
        if(k==='class' && name==='Lecture' && lecture){
          if(lecture.name!=='OH') lines.push(['strong',lecture.name.replace('LEC ','Lecture ')]);
          lines.push(['span',lecture.title]);
        }else {
          const label=k==='class'||/office hours|\bOH\b/i.test(name)?name:name+"’s Office Hours";
          lines.push(['span',label]);
        }
        if(live){
          lines.length=0;
          if(b-a>=0.75) lines.push(['strong','Suraj’s Office Hours']);
          card.title='Suraj’s Office Hours · Zoom';
        }else lines.push(['small',action]);
        for(const [tag,value] of lines){
          const line=document.createElement(tag);
          line.textContent=value;
          card.append(line);
        }
        if(live){
          const slots=document.createElement('div');
          slots.className='oh-slots';
          for(let t=a;t<b;t+=0.25){
            const slot=document.createElement('button');
            const label=fmt(d,{weekday:'long',month:'long',day:'numeric'})+' · '+times(t,t+0.25)+' ET';
            slot.textContent=time(t)+(t%1?'':':00');
            slot.setAttribute('aria-label','Book Zoom office hours, '+label);
            slot.title=label;
            slot.onclick=()=>{
              const portal=byId('oh-portal');
              byId('portal-time').textContent=label;
              portal.showModal();
            };
            slots.append(slot);
          }
          card.append(slots);
        }
        column.append(card);
      }
      days.append(column);
    });
  }
  if(calendar){
    for(const [key,label] of Object.entries(kinds)){
      const button=document.createElement('button');
      button.className=key;
      button.textContent=label;
      button.setAttribute('aria-pressed',key===filter);
      button.onclick=()=>{
        filter=key;
        for(const el of byId('filters').children) el.setAttribute('aria-pressed',el===button);
        if(weeks) render();
      };
      byId('filters').append(button);
    }
    byId('prev').onclick=()=>{if(index>0 && weeks){index--;render()}};
    byId('next').onclick=()=>{if(weeks && index<weeks.length-1){index++;render()}};
    byId('refresh').onclick=()=>refresh(true);
  }
  async function syncSlots(force){
    if(checking) return;
    checking=true;

    if(weeks) render();
    try{
      const response=await fetch(feedUrl('appointments',force),{cache:'no-store',signal:AbortSignal.timeout(20000)});
      const data=await response.json();
      const age=feedBase ? Date.now()-Date.parse(data.checked) : 0;
      const slots=feedBase ? data.slots : data;
      if(!response.ok || !Array.isArray(slots) || !(age>=-60000 && age<180000)) throw Error();
      available=slots;
      clearTimeout(expires);
      expires=setTimeout(()=>{available=null;byId('oh-portal')?.close();if(weeks) render()},180000-Math.max(0,age));
    }catch{available=null}finally{
      if(!available && byId('oh-portal')?.open) byId('oh-portal').close();
      checking=false;
      if(weeks) render();
    }
  }
  async function refresh(force=false){
    if(calendar) syncSlots(force);
    if(loading) return;
    loading=true;
    if(calendar && !current) byId('checked').textContent='Checking…';
    try{
      const response=await fetch(feedUrl('office-hours',force),{cache:'no-store',signal:AbortSignal.timeout(20000)});
      if(!response.ok) throw Error();
      const incoming=await response.json();
      if(validSchedule(incoming) && (!current || Date.parse(incoming.checked)>=Date.parse(current.checked))){
        current=incoming;
        try{localStorage.setItem(cacheKey,JSON.stringify(current))}catch{}
      }
    }catch{}finally{loading=false}
    displaySchedule();
  }
  function displaySchedule(){
    if(current){
      const data=current.weeks;
      const wanted=weeks?.[index]?.monday || new URLSearchParams(location.search).get('week');
      const match=data.findIndex(w=>w.monday===wanted);
      const today=eastern().slice(0,10);
      index=match>=0?match:Math.max(0,data.filter(w=>w.monday<=today).length-1);
      weeks=data;
      if(calendar) render();
    }
    showStatus();
  }
  current=readSaved();
  if(current) displaySchedule();
  refresh();
  if(calendar) setInterval(()=>syncSlots(false),60000);
  setInterval(refresh,300000);
  document.addEventListener('visibilitychange',()=>{if(!document.hidden) refresh()});
})();
