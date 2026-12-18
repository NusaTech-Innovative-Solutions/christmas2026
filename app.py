from flask import Flask

app = Flask(__name__)

@app.get("/")
def home():
    return r"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Marcell ♥ Angel</title>
<style>
body{margin:0;background:#04091c;display:grid;place-items:center;height:100vh;height:100dvh}
canvas{width:min(100vw,80vh);width:min(100vw,80dvh);cursor:pointer;touch-action:manipulation}
</style>
</head>
<body>
<canvas width="1120" height="1400" role="button" tabindex="0"
 aria-label="Marcell dan Angel. Ketuk untuk menjeda atau melanjutkan animasi"></canvas>
<script>
const canvas=document.querySelector('canvas'), c=canvas.getContext('2d')
c.scale(2,2)
const {sin,cos,PI,random:R}=Math, tau=2*PI
const make=(n,f)=>Array.from({length:n},(_,i)=>f(i))
const snow=make(460,()=>[R()*560,R()*700,R()*1.7+.3,R()*tau])
const green=['#0a776d','#26c890','#83fbd2','#105553','#159977']
const needles=green.map(()=>make(3500,()=>{
  const h=R(), a=R()*tau, r=205*h*(.27+.73*R())
  return [r*cos(a),r*sin(a),102+478*h,R()*1.55+.5]
}))
const ribbon=make(3900,()=>{
  const h=.04+.96*R()
  return [h*tau*5.3+.6,210*h+14*(R()-.5),102+478*h+11*(R()-.5)]
})
const bulbs=make(330,()=>[.08+.91*R()**.65,R()*tau,R()*tau])
function dot(x,y,r,col){
  c.fillStyle=col;c.beginPath();c.arc(x,y,r,0,tau);c.fill()
}
function heart(x,y,r,col){
  c.save();c.translate(x,y);c.scale(r,r);c.fillStyle=col;c.beginPath()
  c.moveTo(0,1);c.bezierCurveTo(-2,-.5,-.6,-1.45,0,-.52)
  c.bezierCurveTo(.6,-1.45,2,-.5,0,1);c.fill();c.restore()
}
function glow(x,y,r,col){
  const g=c.createRadialGradient(x,y,0,x,y,r)
  g.addColorStop(0,col);g.addColorStop(1,col.slice(0,7)+'00')
  c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r)
}
function ornaments(p){
  for(let row=0;row<5;row++){
    for(let j=0;j<4+2*row;j++){
      const a=tau*j/(4+2*row)+.7*row
      const h=(.5+row+((a-.6)/tau+1)%1)/5.3,z=sin(a+p)
      if(z<-.12||h>.99)continue
      const x=280+208*h*cos(a+p),y=102+478*h+39*h*z,r=7+5*h
      c.globalAlpha=Math.min(1,(z+.12)*5)
      c.fillStyle='#ffda86';c.fillRect(x-.5,y-r-7,1,7);c.fillRect(x-2,y-r-2,4,4)
      const k=(row+j)%4
      if(k===2){
        heart(x,y,r*1.2,'#ffd9a1');heart(x,y,r,'#fa3163')
      }else{
        const g=c.createRadialGradient(x-r*.35,y-r*.4,0,x,y,r)
        g.addColorStop(0,'#fff4bb')
        g.addColorStop(.3,['#ff3746','#ffcf46','','#ff70ad'][k])
        g.addColorStop(1,['#830321','#ad5208','','#890844'][k])
        dot(x,y,r,g)
      }
      dot(x-r*.4,y-r*.42,1.5,'white')
    }
  }
  c.globalAlpha=1
}
function frame(t){
  const p=t*tau/10,cs=cos(p),sn=sin(p)
  c.fillStyle='#04091c';c.fillRect(0,0,560,700)
  glow(280,350,280,'#105963cc')
  for(const [x,y,r,a] of snow){
    c.globalAlpha=r*.43
    dot(x+12*sin(p+a),(y+t*(18+19*r))%700,r,'#d2efff')
  }
  c.globalAlpha=1
  needles.forEach((group,i)=>{
    c.fillStyle=green[i]
    for(const [x,z,y,s] of group)c.fillRect(280+x*cs-z*sn,y+.19*(z*cs+x*sn),s,s)
  })
  for(const [a,r,y] of ribbon){
    const z=sin(a+p)
    if(z<-.18)continue
    c.fillStyle=z>.5?'#ffe69c':'#ffb84f'
    c.fillRect(280+r*cos(a+p),y+.19*r*z,1.9,1.9)
  }
  bulbs.forEach(([h,a,b],i)=>{
    const z=sin(a+p)
    if(z<0)return
    const x=280+206*h*cos(a+p),y=102+478*h+39*h*z
    const k=2.2+1.2*sin(t*4+b)
    glow(x,y,k*4,['#ff385b','#ffbf37','#71ffff'][i%3])
    dot(x,y,k*.65,'#fffbd4')
  })
  ornaments(p)
  glow(280,75,72,'#ffc038aa')
  const star=make(10,i=>{
    const a=i*PI/5-PI/2+.08*sin(2*p),r=(i%2?18:42)*(1+.05*sin(p*4))
    return [280+r*cos(a),75+r*sin(a)]
  })
  star.forEach((pt,i)=>{
    c.fillStyle=i%2?'#ffb62e':'#fff5ae'
    c.beginPath();c.moveTo(280,75);c.lineTo(...pt);c.lineTo(...star[(i+1)%10]);c.fill()
  })
  for(let i=0;i<10;i++){
    const k=(t/10+Math.floor(i/2)*.2+.09*(i%2))%1
    heart(280+(-1)**i*(235-137*k+17*sin(2*p+i)),577-470*k,
          (7+4*sin(i+p))*Math.sqrt(sin(k*PI)),'#ff7594')
  }
  c.font='italic 54px Georgia,serif';c.fillStyle='#fff0cf'
  c.textAlign='right';c.fillText('Marcell',264,674,220)
  c.textAlign='left';c.fillText('Angel',329,674,205)
  glow(297,655,34,'#ff355744')
  heart(297,655,17+2.5*sin(10*p),'#ff4267')
}
let elapsed=0,last=performance.now(),paused=false
function tick(now){
  if(!paused){
    elapsed+=(now-last)/1000
    frame(elapsed)
  }
  last=now
  requestAnimationFrame(tick)
}
canvas.onclick=()=>{paused=!paused}
window.onkeydown=e=>{
  if(['Space','Enter'].includes(e.code)&&!e.repeat){e.preventDefault();canvas.click()}
}
requestAnimationFrame(tick)
</script>
</body></html>"""

if __name__ == "__main__":
    app.run()
