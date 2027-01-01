function casCheck(raw) {
 const s=raw.trim();
 if(!/^\d{2,7}-\d{2}-\d$/.test(s)) return false;
 const digits=s.replaceAll('-','');
 let sum=0;
 for(let i=0;i<digits.length-1;i++) sum += Number(digits[digits.length-2-i])*(i+1);
 return sum%10===Number(digits[digits.length-1]);
}
function review(h,min,t,o,tol) {
 if([h,min,t,o,tol].some(v=>!Number.isFinite(v)) || h<0||h>100||min<0||min>100||t<=0||o<=0||tol<0)
   throw new Error('Enter purity values from 0 to 100, positive masses, and a non-negative tolerance.');
 const delta=o-t, ppm=delta/t*1e6;
 return 'HPLC: ' + h + '% (' + (h>=min?'meets':'below') + ' the ' + min + '% minimum)\nMass difference: ' + delta.toFixed(4) + ' Da (' + ppm.toFixed(2) + ' ppm), ' + (Math.abs(ppm)<=tol?'within':'outside') + ' the ' + tol + ' ppm tolerance';
}
if(typeof document!=='undefined'){
 document.getElementById('casBtn').addEventListener('click',()=>{
   document.getElementById('casOut').textContent=casCheck(document.getElementById('cas').value)?'CAS format and check digit are valid.':'CAS format or check digit is invalid.';
 });
 document.getElementById('msBtn').addEventListener('click',()=>{
   const out=document.getElementById('msOut');
   try{ out.textContent=review(...['hplc','minimum','theo','obs','tol'].map(id=>{const v=document.getElementById(id).value.trim();return v===''?NaN:Number(v);})); }
   catch(e){out.textContent=e.message;}
 });
}
if(typeof module!=='undefined') module.exports={casCheck,review};
