(function(){
var mt=document.querySelector('.mt'),nv=document.getElementById('nv');
if(mt)mt.addEventListener('click',function(){var o=nv.classList.toggle('open');mt.setAttribute('aria-expanded',o)});
document.querySelectorAll('a[href]').forEach(function(a){var u=a.getAttribute('href');if(a.target||/^(https?:|mailto:|#)/.test(u))return;a.addEventListener('click',function(e){if(e.metaKey||e.ctrlKey||e.shiftKey)return;if(u.indexOf('#')>-1&&u.split('#')[0]===location.pathname.split('/').pop())return;e.preventDefault();document.body.classList.add('out');setTimeout(function(){location.href=a.href},180)})});
window.addEventListener('pageshow',function(){document.body.classList.remove('out')});
var g=document.getElementById('pgrid');
if(g){var cards=[].slice.call(g.children),btns=[].slice.call(document.querySelectorAll('.fc')),cn=document.getElementById('cn'),em=document.getElementById('em');
btns.forEach(function(b){b.addEventListener('click',function(){var f=b.dataset.f;btns.forEach(function(x){x.setAttribute('aria-pressed',x===b)});var n=0;
cards.forEach(function(c){var show=f==='All Projects'||c.dataset.cats.split('|').indexOf(f)>-1;if(show)n++;
if(show){c.hidden=false;requestAnimationFrame(function(){requestAnimationFrame(function(){c.classList.remove('fade')})})}else{c.classList.add('fade');setTimeout(function(){if(c.classList.contains('fade'))c.hidden=true},280)}});
cn.textContent=n;em.hidden=n>0})})}
var tabs=[].slice.call(document.querySelectorAll('[role=tab]'));
tabs.forEach(function(t,i){t.addEventListener('click',function(){sel(i)});t.addEventListener('keydown',function(e){if(e.key==='ArrowDown'||e.key==='ArrowRight'){sel((i+1)%tabs.length);tabs[(i+1)%tabs.length].focus()}if(e.key==='ArrowUp'||e.key==='ArrowLeft'){sel((i+tabs.length-1)%tabs.length);tabs[(i+tabs.length-1)%tabs.length].focus()}})});
function sel(k){tabs.forEach(function(t,i){t.setAttribute('aria-selected',i===k);document.getElementById('pp'+i).hidden=i!==k})}
var f=document.getElementById('cf');
if(f)f.addEventListener('submit',function(e){e.preventDefault();var d=new FormData(f),ok=true;
['name','email','message'].forEach(function(n){var el=f.elements[n];var bad=!el.value.trim()||(n==='email'&&!/^\S+@\S+\.\S+$/.test(el.value));el.classList.toggle('bad',bad);if(bad)ok=false});
var s=document.getElementById('fs');if(!ok){s.textContent='Please fill in your name, a valid email, and a message.';return}
var body='Name: '+d.get('name')+'\nEmail: '+d.get('email')+'\nCompany / Project: '+d.get('project')+'\nService: '+d.get('service')+'\n\n'+d.get('message');
location.href='mailto:codera048@gmail.com?subject='+encodeURIComponent('Project enquiry from '+d.get('name'))+'&body='+encodeURIComponent(body);
s.textContent='Your email app should open with the message ready. If it does not, write to codera048@gmail.com.'});
})();
