"use strict";
(() => {
  const $ = id => document.getElementById(id);
  const library = LIBRARY;
  const titles = {
    title:["插件和 DAW 支持目录","Studio directory"],
    sub:["找一个熟悉的插件，查实测记录、接入方式和可以借用的编曲声部。","Find your plug-in or DAW, check what actually ran and hear a musical idea you can reuse."],
    contribute:["贡献模块 ↗","Contribute ↗"], full:["整曲","Full track"], abc:["三版混音","3 mixes"],
    privacy:["离线可用。点外部链接才会打开上游网站。复制命令不会运行任何程序。","Works offline. Links open external sites. Copying a command does not run it."],
    methods:["资料与方法 ↗","Research notes ↗"],more:["加载更多","Show more"],search:["搜 Serum、Cubase、UKG…","Find Serum, Cubase, UKG…"],
    plugins:["发声实测","Render tests"],profiles:["模块目录","Adapters"],styles:["曲风试听","Styles"],leads:["同类项目","Candidates"],
    distinct:["有可测差异","Distinct audio"],silent:["静音","Silent"],timeout:["超时","Timed out"],inconclusive:["差异未确认","Inconclusive"],unverified:["尚未实测","Unverified"],
    exited:["进程退出","Worker exited"],unavailable:["加载失败","Load failed"],
    audio:["收到 WAV","WAV received"],read:["读到数据","Data read"],listed:["已列工具","Tools listed"],fixture:["样例转换","Fixture only"],mapped:["工具名映射","Name mapped"],discovery:["仅发现模板","Discovery only"],
    daw:["工作站和工程桥","DAWs & editors"],host:["宿主与封装器","Hosts & wrappers"],synth:["合成器与预设","Synths & presets"],fx:["效果器","Effects"],
    analysis:["分析与分轨","Audio analysis"],midi:["MIDI 与硬件","MIDI & hardware"],vocal:["人声与修音","Voice & pitch"],samples:["采样","Samples"],dj:["DJ 曲库","DJ"],tools:["插件与路由工具","Utilities"],
    reference:["有配置","Profile found"],candidate:["待对接","Research only"],archived:["已归档","Archived"],
    all:["全部","All"],copy:["复制命令","Copy CLI"],try:["复制用法","Copy plan"],open:["上游 ↗","Source ↗"],guide:["指南 ↗","Guide ↗"],note:["记录 ↗","Report ↗"],
    empty:["没有匹配项，试试其他分类或关键词。","No matches. Try another tab or keyword."],reset:["清空筛选","Reset filters"],
    wave:["28 轨  ·  172 BPM  ·  UK Garage / DnB / Hi-Tech / Hyperflip","28 tracks  ·  172 BPM  ·  UK Garage / DnB / Hi-Tech / Hyperflip"],
    cuts:["0:00 原版    /    0:05.83 主音更圆润    /    0:11.66 空间更大","0:00 Printed    /    0:05.83 Rounder    /    0:11.66 More space"],
    play:["播放","Play"],pause:["暂停","Pause"],error:["无法播放，请检查本地音频文件。","Playback unavailable. Check the local MP3."],
    copied:["已复制","Copied"],select:["选中后手动复制","Select and copy"],filter:["筛选","Filter"],seek:["播放位置","Seek"],
    family:["按类型","By family"],level:["按验证层级","By evidence"],names:["工具名和依据","Tool names & sources"],
  };
  const notes = {
    plugins:["在一台 Apple Silicon Mac 上测试了指定版本和参数。仅代表表中这套设置。","Specific versions and settings tested on one Apple Silicon Mac."],
    profiles:["映射只记录上游工具名。复制的命令会打印配置模板，默认权限为空。","A mapping records the upstream tool name. The command prints a template with an empty allowlist."],
    styles:["片段都是原创的四小节。点播放试听，复制编曲参数后可以只选一种声部。","Each study is an original four-bar loop. Play it or copy an arrangement and keep just the parts you like."],
    leads:["截至 2026-12-31 的调研快照。条目按项目、产品或包标识归并，包含未实测项目。","Research snapshot on 2026-12-31. IDs group projects, products or packages and include untested leads."],
  };
  const headings = {
    plugins:[["插件和版本","测试结果","设置与观察","操作"],["Plugin & version","Result","Setting and observation","Actions"]],
    profiles:[["目标和配置 ID","验证层级","接入内容","操作"],["Target & ID","Evidence","Connection details","Actions"]],
    styles:[["曲风和速度","调性","听哪里","操作"],["Style & BPM","Key","Listen for","Actions"]],
    leads:[["项目或包","接入情况","检索笔记","操作"],["Project or package","Coverage","Screening note","Actions"]],
  };
  const repository="https://github.com/skitse/VSTudio-MCPs/blob/main/";
  const track="relay-bloom.mp3", comparison="relay-mixes.mp3";
  let lang=navigator.language.startsWith("zh")?0:1;
  let localClip, clipBuffer, seekVersion=0;
  let tab="plugins", selected="", limit=24, current=track, noticeTimer;
  const tr=key=>titles[key]?.[lang]??key;
  const el=(tag,text="",cls="")=>{
    const node=document.createElement(tag);
    if(text) node.textContent=text;
    if(cls) node.className=cls;
    return node;
  };
  function button(label,fn,cls){
    const b=el("button",label,cls);
    b.type="button"; b.addEventListener("click",fn);
    return b;
  }
  function link(href,label){
    const a=el("a",label);
    if(href.startsWith("https://")){
      a.href=href;a.target="_blank";a.rel="noopener noreferrer";
    }
    return a;
  }
  function toast(message){
    $("toast").textContent=message;
    clearTimeout(noticeTimer);
    noticeTimer=setTimeout(()=>{$("toast").textContent=""},2500);
  }
  function copy(text,key="copy"){
    const b=button(tr(key),async()=>{
      try{
        await navigator.clipboard.writeText(text);
        toast(tr("copied")+" ✓");
      }catch{ window.prompt(tr("select"),text); }
    });
    b.title=text;
    return b;
  }

  const audio=$("audio"), canvas=$("wave").querySelector("canvas");
  function clock(t){
    t=Math.max(0,Math.floor(t));
    return Math.floor(t/60)+":"+String(t%60).padStart(2,"0");
  }
  function showPlayer(){
    const file=library.media[current], playing=!audio.paused&&!audio.ended;
    const pos=audio.currentTime||0, amount=pos/file.seconds;
    $("time").textContent=clock(pos)+" / "+clock(file.seconds+.2);
    $("scrub").value=String(Math.round(1000*amount));
    $("scrub").setAttribute("aria-valuetext",clock(pos));
    $("play").setAttribute("aria-label",tr(playing?"pause":"play")+" "+$("song").textContent);
    $("play").querySelector("path").setAttribute("d",playing?"M4 3H9V17H4ZM12 3H17V17H12Z":"M5 2L18 10 5 18Z");
    const g=canvas.getContext("2d");
    g.clearRect(0,0,canvas.width,canvas.height);
    const bars=Math.min(160,Math.max(30,Math.floor(canvas.clientWidth/3.8)));
    const step=canvas.width/bars;
    for(let i=0;i<bars;i++){
      const amp=Math.max(3,file.levels[Math.floor(i*file.levels.length/bars)]*.365);
      g.fillStyle=i/bars<=amount?"#cdf568":"#9da9bc";
      g.fillRect(i*step,40-amp,step*.62,2*amp);
    }
    for (const b of document.querySelectorAll("button.listen")) {
      const pause=playing && current===b.dataset.file;
      b.textContent=pause?"Ⅱ":"▶";
      b.setAttribute("aria-label",tr(pause?"pause":"play")+" "+b.title);
    }
  }
  function choose(file,autoplay){
    current=file;
    const item=library.styles.find(s=>s.audio===file);
    $("song").textContent=item?item.title:"Relay Bloom";
    $("caption").textContent=item?item.tempo+" BPM   /   "+item.key+"   /   "+item.roles.join(" · "):tr(file===track?"wave":"cuts");
    $("full").setAttribute("aria-pressed",String(file===track));
    $("abc").setAttribute("aria-pressed",String(file===comparison));
    if(audio.dataset.file!==file){
      seekVersion++;
      if(localClip)URL.revokeObjectURL(localClip);
      localClip=undefined;
      clipBuffer=undefined;
      audio.pause();audio.dataset.file=file;
      audio.src=library.media[file].src||file;
    }
    showPlayer();
    if(autoplay)audio.play().catch(e=>{if(e.name!=="AbortError")toast(tr("error"))});
  }
  function toggle(file){
    if(file===current&&!audio.paused)audio.pause();
    else choose(file,true);
  }
  $("play").onclick=()=>toggle(current);
  $("full").onclick=()=>choose(track,true);
  $("abc").onclick=()=>choose(comparison,true);
  $("scrub").oninput=async()=>{
    const file=current, version=++seekVersion;
    const desired=Number($("scrub").value)/1000*library.media[file].seconds;
    const seek=()=>{if(version===seekVersion)audio.currentTime=desired};
    // Lightweight file servers sometimes ignore Range. The local copy can seek normally.
    const webFile=!library.media[file].src && /^https?:$/.test(location.protocol);
    const seekable=audio.seekable.length && audio.seekable.end(0)>=desired;
    if(webFile && !localClip && !seekable){
      try{
        clipBuffer??=fetch(file,{mode:"same-origin"}).then(response=>{
          if(!response.ok)throw new Error("Audio unavailable");
          return response.blob();
        });
        const blob=await clipBuffer;
        if(version!==seekVersion)return;
        const resume=!audio.paused;
        localClip=URL.createObjectURL(blob);
        audio.src=localClip;
        audio.addEventListener("loadedmetadata",seek,{once:true});
        if(resume)await audio.play();
        else audio.load();
      }catch{if(version===seekVersion){clipBuffer=undefined;toast(tr("error"))}}
    }else if(audio.readyState)seek();
    else{
      audio.addEventListener("loadedmetadata",seek,{once:true});
      audio.load();
    }
  };
  ["timeupdate","play","pause","ended","loadedmetadata"].forEach(evt=>audio.addEventListener(evt,showPlayer));
  window.addEventListener("resize",showPlayer);
  function status(r){return r.archived==="True"?"archived":r.profiles?"reference":"candidate"}
  function matches(r,key){
    if(!selected)return true;
    if(key==="profiles")return r.family===selected||r.level===selected;
    if(key==="styles")return r.category===selected;
    return (key==="plugins"?r.result:status(r))===selected;
  }
  function filters(){
    const f=$("filter");
    f.replaceChildren(new Option(tr("all"),""));
    const group=(target,field)=>{
      const options=Array.from(new Set(library[tab].map(field)));
      for(let key of options)target.append(new Option(tr(key),key));
    };
    if(tab==="profiles"){
      for(const field of ["family","level"]){
        const opt=el("optgroup");opt.label=tr(field);group(opt,r=>r[field]); f.append(opt);
      }
    }else group(f,tab==="leads"?status:tab==="styles"?r=>r.category:r=>r.result);
    f.value=selected;
  }
  function card(r,key){
    const line=el("article","","line");
    const name=el("div"),more=el("div","","sub"),label=el("strong");
    const badge=el("span","","badge"),desc=el("div","","desc"),controls=el("div","","buttons");
    name.append(label,more);line.append(name,badge,desc,controls);
    if(key==="plugins"){
      label.textContent=r.product;
      more.textContent=[r.format,r.version,r.platform].filter(Boolean).join(" · ");
      badge.textContent=tr(r.result);
      badge.classList.add(r.result==="distinct"?"good":"warn");
      desc.textContent=r[lang?"en":"zh"]||tr("unverified");
      if(r.profile)controls.append(copy("uv run vstudio play "+r.profile));
      controls.append(link(repository+"docs/compatibility"+(lang?"":".zh-CN")+".md",tr("note")));
    }else if(key==="profiles"){
      label.textContent=r.product;
      more.textContent=r.id+(r.provider!==r.id?" → "+r.provider:"");
      badge.textContent=tr(r.level);
      if(["audio","read"].includes(r.level))badge.classList.add("good");
      if(["listed","fixture"].includes(r.level))badge.classList.add("test");
      desc.textContent=r[lang?"en":"zh"]||tr(r.family);
      if(Object.keys(r.aliases).length){
        const details=el("details");
        details.append(el("summary",tr("names")+" · "+Object.keys(r.aliases).length));
        for(const [key,tool] of Object.entries(r.aliases)){
          const preset=r.fixed?.[key];
          const fields=preset?" "+JSON.stringify(preset):"";
          details.append(link(library.refs[r.id][key],"@"+key+" → "+tool+fields+" ↗"));
        }
        desc.append(details);
      }
      controls.append(copy("uv run vstudio config "+r.id),link(r.url,tr("open")));
    }else if(key==="styles"){
      const nameCN=r.tags.find(t=>/[\u4e00-\u9fff]/.test(t));
      label.textContent=r.title+(!lang&&nameCN?" · "+nameCN:"");
      more.textContent=r.tempo+" BPM · "+r.id;
      badge.textContent=r.key;
      desc.textContent=r.listen_for;
      desc.append(el("div",r.roles.join(" · "),"sub"));
      const b=button("▶",()=>toggle(r.audio),"listen");
      b.title=r.title;b.dataset.file=r.audio;
      controls.append(b,copy(JSON.stringify({layers:[{style:r.id}],changes:{sections:{A:4}}}),"try"),link(repository+r.skill.replace(/^\.\.\//,""),tr("guide")));
    }else{
      label.textContent=r.id;
      more.textContent=r.profiles;
      badge.textContent=tr(status(r));
      if(r.profiles)badge.classList.add("test");
      desc.textContent=r.screening_note;
      controls.append(link(r.reference,tr("open")));
    }
    return line;
  }
  function fold(value){return value.normalize("NFKC").toLowerCase().replace(/[\s_./-]/g,"")}
  const sources=Object.keys(headings).map(key=>[key,library[key].map(item=>{
    const text=[...Object.values(item).filter(v=>typeof v==="string"||typeof v==="number"),...(item.tags||[]),...(item.roles||[]),...Object.entries(item.aliases||{}).flat(),...(titles[item.family]||[])];
    return [item,text.map(t=>fold(String(t))).join("\n")];
  })]);
  function render(){
    const terms=$("search").value.trim().split(/\s+/).map(fold);
    const tabs=$("tabs");tabs.replaceChildren();
    let subset=[];
    const found=[];
    for(const [key,rows] of sources){
      const results=rows.filter(([,text])=>terms.every(t=>text.includes(t)));
      if(key===tab)subset=results.map(([r])=>r).filter(r=>matches(r,key));
      if(results.length)found.push(key);
      const item=button(tr(key),()=>{tab=key;limit=24;selected="";filters();render();$("tabs").querySelector('[aria-pressed="true"]').focus({preventScroll:true})});
      item.append(el("span",String(results.length)));
      item.setAttribute("aria-pressed",String(key===tab));tabs.append(item);
    }
    $("note").textContent=notes[tab][lang];
    $("count").textContent=Math.min(limit,subset.length)+" / "+subset.length;
    const list=$("list");
    const heading=el("div","","heading");
    headings[tab][lang].forEach(h=>heading.append(el("span",h)));
    list.replaceChildren(heading);
    subset.slice(0,limit).forEach(item=>list.append(card(item,tab)));
    if(subset.length===0){
      const empty=el("div","","empty");empty.append(el("p",tr("empty")));
      const jump=found.find(k=>k!==tab);
      if(jump)empty.append(button(tr(jump)+" →",()=>{tab=jump;selected="";filters();render()}));
      empty.append(button(tr("reset"),()=>{$("search").value="";selected="";filters();render()}));
      list.append(empty);
    }
    $("more").hidden=subset.length<=limit;
    $("more").textContent=tr("more")+" · "+Math.max(0,Math.min(subset.length-limit,24));
    showPlayer();
  }
  function labels(){
    document.documentElement.lang=lang?"en":"zh-Hans";
    document.querySelectorAll("[data-t]").forEach(n=>n.textContent=tr(n.dataset.t));
    $("language").textContent=lang?"中文":"English";
    $("search").placeholder=tr("search");
    $("search").setAttribute("aria-label",tr("search"));
    $("filter").setAttribute("aria-label",tr("filter"));
    $("scrub").setAttribute("aria-label",tr("seek"));
    filters();choose(current,false);render();
  }
  $("search").addEventListener("input",()=>{limit=24;render()});
  $("filter").addEventListener("change",e=>{limit=24;selected=e.target.value;render()});
  $("more").onclick=()=>{limit+=24;render()};
  $("language").onclick=()=>{lang=1-lang;labels()};
  document.addEventListener("keydown",e=>{
    if(e.key==="/"&&!/INPUT|SELECT/.test(e.target.tagName)&&!e.metaKey&&!e.ctrlKey&&!e.altKey){
      e.preventDefault();$("search").focus();
    }
  });
  labels();
})();
