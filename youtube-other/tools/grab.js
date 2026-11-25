// Paste this whole snippet into javascript_tool on a youtube.com/watch page.
// Opens the transcript panel, collects every segment, puts JSON into a yellow textarea (#cc-ta)
// at the top-left, and returns {vid, n, chars, sha, lastTs, videoSec}.
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const vid=new URLSearchParams(location.search).get('v');
for(let i=0;i<30 && !document.querySelector('video');i++) await sleep(500);
document.querySelector('video')?.pause();
for(let i=0;i<30 && !document.querySelector('#description-inline-expander #expand');i++) await sleep(500);
document.querySelector('#description-inline-expander #expand')?.click(); await sleep(1000);
document.querySelector('ytd-video-description-transcript-section-renderer button')?.click();
let prev=-1, n=0;
for(let i=0;i<60;i++){ await sleep(700); n=document.querySelectorAll('transcript-segment-view-model').length; if(n>0 && n===prev) break; prev=n; }
const toSec=t=>t.split(':').map(Number).reduce((a,b)=>a*60+b,0);
const segs=[...document.querySelectorAll('transcript-segment-view-model')].map(s=>{
  const ts=s.querySelector('.ytwTranscriptSegmentViewModelTimestamp'); const a11y=ts?.querySelector('.ytwTranscriptSegmentViewModelTimestampA11yLabel');
  const tsText=[...(ts?.childNodes||[])].filter(x=>x!==a11y).map(x=>x.textContent).join('').trim();
  return {start: toSec(tsText), ts: tsText, text: (s.querySelector('span.ytAttributedStringHost')?.textContent||'').replace(/\s+/g,' ').trim()};
});
const payload=JSON.stringify({videoId: vid, title: document.title.replace(/ - YouTube$/,''), segments: segs});
const buf=await crypto.subtle.digest('SHA-256', new TextEncoder().encode(payload));
const sha=[...new Uint8Array(buf)].map(b=>b.toString(16).padStart(2,'0')).join('');
document.getElementById('cc-ta')?.remove();
const ta=document.createElement('textarea'); ta.id='cc-ta'; ta.value=payload;
Object.assign(ta.style,{position:'fixed',top:'10px',left:'10px',width:'300px',height:'120px',zIndex:2147483647,background:'#ffe'});
document.body.appendChild(ta);
JSON.stringify({vid, n: segs.length, chars: payload.length, sha, lastTs: segs.at(-1)?.ts, videoSec: Math.round(document.querySelector('video')?.duration||0)})
