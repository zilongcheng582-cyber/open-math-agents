function verify(){
 const M=1000,K=1000000000000n,P=3141592653590n;
 function fact(n){let f=1n;for(let i=2n;i<=BigInt(n);i++)f*=i;return f}
 if(22n**26n*K>=7n**26n*fact(26))throw Error("cos remainder");
 function atanBig(q,J){let S=10n**20n,lo=0n,hi=0n;for(let j=0;j<J;j++){let den=BigInt(2*j+1)*BigInt(q)**BigInt(2*j+1),v=S/den;if(j%2===0){lo+=v;hi+=v+1n}else{lo-=v+1n;hi-=v}}let den=BigInt(2*J+1)*BigInt(q)**BigInt(2*J+1),v=S/den+1n;if(J%2===0)hi+=v;else lo-=v;return [lo,hi]}
 let a=atanBig(5,20),b=atanBig(239,8),pl=16n*a[0]-4n*b[1],pu=16n*a[1]-4n*b[0];if(pl<=(P-1n)*10n**8n||pu>=P*10n**8n)throw Error("pi bracket");
 const facts=Array.from({length:13},(_,j)=>fact(2*j)),powers=Array.from({length:13},(_,j)=>K**BigInt(Math.max(0,2*j-1)));
 function cosScaled(num,den){num=((num%den)+den)%den;if(2*num>den)num=den-num;let x=2n*P*BigInt(num)/BigInt(den),x2=x*x,pow=1n,s=K;for(let j=1;j<=12;j++){pow*=x2;let term=pow/(facts[j]*powers[j]);s+=j%2?-term:term}return s}
 function gUpper(num,den,radDen){let s=K;for(let j=1;j<=4;j++)s+=2n*cosScaled(j*num,den);if(s<0n)s=-s;let v=(s+168n)/9n+(7n*K+BigInt(radDen)-1n)/BigInt(radDen);return v>K?K:v}
 const p1=Array.from({length:M},(_,i)=>Array.from({length:10},(_,a)=>gUpper(2*i+1+2*M*a,20*M,10*M)));
 const paths=Array.from({length:M},(_,i)=>Array.from({length:100},(_,j)=>[Math.floor((i+M*j)/100),p1[i][j%10]*gUpper(2*i+1+2*M*j,200*M,100*M)]));
 const fp=paths.map(p=>p.map(([idx,v])=>[idx,Number(v)/1e24]));
 function step(w){return fp.map(p=>{let z=new Float64Array(25);for(let j=0;j<100;j++)z[j%25]+=p[j][1]*w[p[j][0]];let s=Array.from({length:5},(_,i)=>Math.min(z[i],z[i+5],z[i+10],z[i+15],z[i+20])).sort((a,b)=>a-b);return z.reduce((a,b)=>a+b,0)-s[0]-s[1]})}
 let w=Array(M).fill(1);for(let k=0;k<40;k++){let z=step(w),a=Math.max(...z);w=z.map(v=>v/a)}let W=w.map(v=>BigInt(Math.round(v*1e8)));if(W.some(v=>v<=0n))throw Error("nonpositive weight");
 let maxNum=0n,maxDen=1n;
 for(let i=0;i<M;i++){let z=Array(25).fill(0n);for(let j=0;j<100;j++){let [idx,v]=paths[i][j];z[j%25]+=v*W[idx]}let min5=Array.from({length:5},(_,i)=>[z[i],z[i+5],z[i+10],z[i+15],z[i+20]].reduce((a,b)=>a<b?a:b)).sort((a,b)=>a<b?-1:a>b?1:0);let s=z.reduce((a,b)=>a+b,0n)-min5[0]-min5[1],den=K*K*W[i];if(s*500n>2047n*den)throw Error("certificate failed "+i);if(s*maxDen>maxNum*den){maxNum=s;maxDen=den}}
 const num=165807n**2177n*2250001n**91292n,den=2000n**2177n*2500000n**91292n;if(num>=den)throw Error("exponent");
 let dp=[1],old;for(let j=1;j<=12;j++){let M=2**j,h=M/2,next=new Array(M).fill(0);for(let r=0;r<h;r++)for(let d=1;d<=9;d++)next[(10*r+d)%M]+=dp[r];if(j===12)old=dp;dp=next}
 let im=0,il=0;for(let i=1;i<4096;i++){if(BigInt(dp[i])*BigInt(old[im%2048])>BigInt(dp[im])*BigInt(old[i%2048]))im=i;if(BigInt(dp[i])*BigInt(old[il%2048])<BigInt(dp[il])*BigInt(old[i%2048]))il=i}
 if(dp[im]!==61396890||dp[il]!==61396851||old[im%2048]!==13643749||old[il%2048]!==13643749)throw Error("DP extrema");
 let rowCounts=[];for(let c=0;c<4;c++){let row=[];for(let d0=1;d0<=9;d0++){let z=0;for(let d1=1;d1<=9;d1++)if((d0+10*d1)%4===c)z++;if(z)row.push(z)}rowCounts.push(row);if(row.length===5&&row.filter(x=>x<=4).length<2)throw Error("missing separation")}
 const U=4.500002,B=Math.sqrt(4.5*Math.sqrt(4.094)),theta=Math.log(B)/(Math.log(B)+Math.log(5/U));
 return {grid:M,piBracket:[String(pl),String(pu)],maxRatio:[String(maxNum),String(maxDen)],approxRatio:Number(maxNum)/Number(maxDen),minW:String(W.reduce((a,b)=>a<b?a:b)),maxW:String(W.reduce((a,b)=>a>b?a:b)),bound:4.094,theta,strictRationalExponentCheck:true,dpMax:[dp[im],old[im%2048]],dpMin:[dp[il],old[il%2048]],rowCounts};
}
console.log(JSON.stringify(verify(),null,2));
