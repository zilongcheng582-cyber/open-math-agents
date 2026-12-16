#!/usr/bin/env node
// Exact certificate, same function executed in coordinator tool.
function verify(){
function ok(x){if(!x)throw Error("certificate failed")}
function tail(N){const s=N.toString();let k=0;while(k<s.length&&s[s.length-1-k]!=="0")k++;return k}
function v(N,p){let e=0;while(N%p===0n){N/=p;e++}return e}
const r=5,p=3,K=5,C=37580062501n,N=C*12n**5n;
const before=[],after=[];
for(let i=0;i<=r;i++){const x=12n**BigInt(i),y=C*x;before.push(tail(x));after.push(tail(y));ok(v(y,2n)===2*i&&v(y,3n)===i&&v(y,5n)===0)}
ok(C% (4n*3n*5n**BigInt(K))===1n);ok(N===9351122112248832n);
ok(before.join()==="1,2,3,4,3,6"&&after.join()==="1,2,3,4,3,16");
ok(tail(N)===N.toString().length);
const residues=[0,0,0,0];for(let a=1;a<=9;a++)for(let b=1;b<=9;b++)residues[(a+10*b)%4]++;
ok(residues.join()==="18,22,18,23");
return {r,p,K,C:String(C),N:String(N),before,after,residues,fullValuations:true};
}
console.log(JSON.stringify(verify(),null,2));
