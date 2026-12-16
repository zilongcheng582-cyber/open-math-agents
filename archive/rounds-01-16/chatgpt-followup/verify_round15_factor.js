#!/usr/bin/env node
// Exact integer certificate. H1 parent list copied from verify.py at 3435545d272168ff9630ea403cc614a206c3aca9.
// Executed as the same JS function in the coordinator tool; no large scan.
function verify(){
const R=new Set([0,1,3,5,6,8,10,12,14,15,16,17,19,20,21,22,24,25,26,29,30,35,36,37,39,40,41,42,43,44,46,48,49,50,51,52,53,54,55,57,59,60,61,62,63,64,65,66,69,70,71,72,73,74,75,77,81,82,83,84,85,86,88,89,91,92,93,94,95,96,97,99,100,102,103,104,105,106,108,109,111,112,114,115,117,119,120,121,122,123,124]);
function assert(x){if(!x)throw Error("certificate failed")}
function pow(a,b,m){let v=1n;while(b){if(b&1n)v=v*a%m;a=a*a%m;b>>=1n}return v}
let counts=[0,0,0,0,0], exceptional=[],lifts=0;
for(let a=0;a<2500;a++)if(R.has(a%500)){lifts++;let s=pow(12n,BigInt(a+2500),100000n).toString().padStart(5,"0");if(s.includes("0"))continue;
let d=[...s].reverse().map(Number),D=d.reduce((v,x,i)=>i?v+i*x*10**(i-1):v,0),v=0;while(v<4&&D%2**(v+1)===0)v++;counts[v]++;if(v===4){assert(a%4===2&&d[0]===4);assert(d[2]%2===1);exceptional.push(a)}}
assert(R.size===91&&lifts===455&&counts.join(",")==="217,94,44,35,13");
assert(exceptional.join(",")==="42,82,102,542,582,602,1042,1082,1102,1542,1582,2042,2102");
assert(12n**25n<10n**27n);
assert(4n**200n>11n**108n*72n**2n*109n);
assert(4n**50n*100n**50n>101n**50n*11n**27n);
const n=33, N=(12n**33n).toString(),d=[...N].reverse().map(Number),digitSum=d.reduce((a,b)=>a+b,0),D3=d.reduce((a,b,i)=>a+i*b,0)%3;
assert(N.includes("0")&&n%4===1&&digitSum===117&&D3===2);
return {parents:R.size,lifts,counts,exceptional,degree100:true,counterexample:{n,N,digitSum,D3}};
}
console.log(JSON.stringify(verify(),null,2));
