(async ()=>{
const btn = document.getElementById('generate');
const ta = document.getElementById('text');
const qrArea = document.getElementById('qr-area');
const qrImage = document.getElementById('qr-image');
const preview = document.getElementById('raw-preview');


async function generate(){
btn.disabled = true;
btn.textContent = 'Generating...';
qrArea.style.display = 'none';


const text = ta.value;


try{
const res = await fetch('/api/generate', {
method: 'POST',
headers: {'Content-Type':'application/json'},
body: JSON.stringify({text})
});


if(!res.ok){
const txt = await res.text();
throw new Error(txt || res.statusText);
}


const data = await res.json();
qrImage.src = `data:${data.mime};base64,${data.image_base64}`;
preview.textContent = text;
qrArea.style.display = 'flex';
}catch(err){
alert('Error generating QR: ' + err.message);
}finally{
btn.disabled = false;
btn.textContent = 'Generate QR';
}
}


btn.addEventListener('click', generate);


// allow ctrl+enter to submit
ta.addEventListener('keydown', (e)=>{
if((e.ctrlKey||e.metaKey) && e.key === 'Enter'){
generate();
}
});
})();