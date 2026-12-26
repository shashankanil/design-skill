# lovisdotio/cloud-lab: source code (verbatim, MIT)

- Source URL: https://github.com/lovisdotio/cloud-lab/tree/ca81df1
- Commit: `ca81df1` (2026-12-14, "Merge pull request #3 from lovisdotio/docs/cloud-motion"), the latest commit when fetched
- Fetched: 2026-12-20 (IST), with `git clone`
- Licence: MIT, Copyright (c) 2026 Lovis Odin (full text below). Copied here so agents can check the card's claims without opening GitHub.
- Not copied: `engine/cells.dat` (3,538,944 bytes, the 96³ RGBA noise tile; `node engine/noise.mjs` rebuilds it), `preview.jpg` (saved as `media/github-lovisdotio-cloud-lab-preview.jpg`), `.gitignore`, `.gitattributes`. READMEs are in `github-lovisdotio-cloud-lab.md`.
- Not in this repo: the hosted studio UI (`src/lab.mjs`, `controls.mjs`, `probe.mjs`, `previews.mjs`, `record.mjs`, `lab.css` on cloud-lab-lovis.vercel.app). See `cloud-lab-lovis-vercel-app.md`.

---

## `LICENSE`

```text
MIT License

Copyright (c) 2026 Lovis Odin

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## `package.json`

```json
{
  "name": "cloud-lab",
  "version": "1.0.0",
  "license": "MIT",
  "description": "Procedural volumetric clouds for WebGL 2",
  "private": true,
  "type": "module",
  "exports": "./engine/index.mjs",
  "scripts": { "test": "node --test tests/*.test.mjs" }
}
```

## `engine/index.mjs`

```js
import {clouds, lighting, scene, direction, frame, rad} from './library.mjs';
import {makeSamples,makeProbe} from './samples.mjs';
import {buildForm,grid} from './forms.mjs';
export {clouds, lighting, scene, frame, direction, orbit, defaults} from './library.mjs';
const header='#version 300 es\n';
const vertex=header+`
void main(){
  gl_Position=vec4(gl_VertexID==1 ? 3. : -1.,gl_VertexID==2 ? 3. : -1.,0.,1.);
}`;
const finish=header+`
precision highp float;
uniform highp sampler2D imageTex;
uniform vec2 resolution;
uniform float filtering;
uniform vec2 emitter;
uniform vec3 shaft;
out vec4 frag;
vec3 denoise(vec2 uv,vec3 center){
  // Range-weighted neighbours reduce the dither during single-sample motion.
  vec3 sum=center;
  float total=1.;
  for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){
    if(x==0&&y==0)continue;
    vec3 next=textureLod(imageTex,uv+vec2(x,y)/resolution,0.).rgb;
    vec3 delta=next-center;
    float w=1./(1.+dot(delta,delta)*17.);
    sum+=w*next;
    total+=w;
  }
  return sum/total;
}
// Supplement the 3D haze integral with higher-frequency shafts at openings.
// Use actual camera transmittance, never the brightness of a sunlit surface.
vec3 lightShafts(vec2 uv,float noise){
  vec2 ray=emitter-uv;
  float r=length(ray*vec2(resolution.x/resolution.y,1.));
  if(shaft.r<=.0||r>.96)return vec3(0.);
  float stop=min(.99,.41/max(r,.001));
  float flux=0.;
  float lod=clamp(log2(resolution.y*.0018),.0,3.);
  for(int i=0;i<22;i++){
    float t=(float(i)+noise)/22.;
    vec2 p=uv+ray*(t*stop);
    float aperture=textureLod(imageTex,p,lod).a;
    float base=textureLod(imageTex,p,lod+4.).a;
    flux+=max(0.,aperture-.83*base)*(.4+t);
  }
  return shaft*(flux/22.)*exp(-4.6*r)*(1.-smoothstep(.68,.96,r));
}
void main(){
  vec2 uv=gl_FragCoord.xy/resolution;
  vec3 image=textureLod(imageTex,uv,0.).rgb;
  vec3 soft=textureLod(imageTex,uv,1.35).rgb;
  vec3 bloom=textureLod(imageTex,uv,3.).rgb*.64+textureLod(imageTex,uv,5.).rgb*.36;
  float grain=fract(52.982*fract(dot(gl_FragCoord.yx,vec2(.06711056,.00583715))))-.5;
  vec3 glow=max(bloom-.57,0.)*.21;
  if(filtering>0.)image=mix(image,denoise(uv,image),filtering);
  vec3 beams=lightShafts(uv,grain+.5);
  frag=vec4(image+.33*(1.-filtering)*(image-soft)+(glow+beams)*(1.-image)+grain*.009,1.);
}`;
async function source(name){
  const response=await fetch(new URL(name,import.meta.url));
  if(!response.ok)throw Error('Cloud Lab could not load '+name);
  return name.endsWith('.dat')?new Uint8Array(await response.arrayBuffer()):response.text();
}
const shapeSize=[160,112,160],lightSize=[96,72,96];

// The renderer owns its WebGL2 context. No DOM, input events or animation loop.
export async function createCloudRenderer(canvas){
  const gl=canvas.getContext('webgl2',{alpha:false,depth:false,antialias:false,
    preserveDrawingBuffer:true,powerPreference:'high-performance'});
  if(!gl)throw Error('Cloud Lab needs WebGL 2. Enable graphics acceleration and reload.');
  const [shared,bake,trace,cells]=await Promise.all(['volume.glsl','bake.glsl','trace.glsl','cells.dat'].map(source));
  const resources=[];
  function make(type){
    const id=gl['create'+type]();
    resources.push(()=>gl['delete'+type](id));
    return id;
  }
  function program(fragment,name,vert=vertex){
    const prog=make('Program');
    for(const [type,src] of [[gl.VERTEX_SHADER,vert],[gl.FRAGMENT_SHADER,fragment]]){
      const sh=gl.createShader(type);
      gl.shaderSource(sh,src);
      gl.compileShader(sh);
      if(!gl.getShaderParameter(sh,gl.COMPILE_STATUS))throw Error(name+' shader '+gl.getShaderInfoLog(sh));
      gl.attachShader(prog,sh);
      gl.deleteShader(sh);
    }
    gl.linkProgram(prog);
    if(!gl.getProgramParameter(prog,gl.LINK_STATUS))throw Error(name+' '+gl.getProgramInfoLog(prog));
    const uniforms={};
    for(let i=0;i<gl.getProgramParameter(prog,gl.ACTIVE_UNIFORMS);++i){
      const {name,type}=gl.getActiveUniform(prog,i);
      const location=gl.getUniformLocation(prog,name);
      uniforms[name]=[location,type];
    }
    return (values)=>{
      gl.useProgram(prog);
      for(const [key,[loc,type]] of Object.entries(uniforms)){
        const value=values[key];
        if(value===undefined)throw Error('Missing uniform '+key);
        if(type===gl.FLOAT)gl.uniform1f(loc,value);
        else if(type===gl.FLOAT_VEC3)gl.uniform3fv(loc,value);
        else if(type===gl.FLOAT_VEC2)gl.uniform2fv(loc,value);
        else gl.uniform1i(loc,value);
      }
    };
  }
  const prepare=program(header+'#define BUILD_FIELD\n'+shared+bake,'Structure');
  const illuminate=program(header+shared+bake,'Sunlight');
  const integrate=program(header+shared+trace,'Cloud');
  const finishFrame=program(finish,'Lens');

  const V=gl.TEXTURE_3D,T=gl.TEXTURE_2D,F=gl.FRAMEBUFFER;
  function bind(unit,target,texture){
    gl.activeTexture(gl.TEXTURE0+unit);
    gl.bindTexture(target,texture);
  }
  function texture(unit,target,mips,repeat=false){
    const id=make('Texture');
    bind(unit,target,id);
    gl.texParameteri(target,gl.TEXTURE_MIN_FILTER,mips?gl.LINEAR_MIPMAP_LINEAR:gl.LINEAR);
    gl.texParameteri(target,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
    if(!repeat)for(const dim of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T,gl.TEXTURE_WRAP_R])
      gl.texParameteri(target,dim,gl.CLAMP_TO_EDGE);
    return id;
  }
  texture(0,V,false,true);
  gl.texImage3D(V,0,gl.RGBA8,96,96,96,0,gl.RGBA,gl.UNSIGNED_BYTE,cells);
  texture(1,V,false);
  gl.texStorage3D(V,1,gl.R8,...grid);
  function volume(unit,size,format){
    const tex=texture(unit,V,true);
    gl.texStorage3D(V,1+Math.floor(Math.log2(Math.max(...size))),format,...size);
    return {tex,size};
  }
  const field=volume(2,shapeSize,gl.RG8), light=volume(3,lightSize,gl.RGBA8);
  const layers=make('Framebuffer');
  const attachments=[0,1,2,3].map(i=>gl.COLOR_ATTACHMENT0+i);
  const targets=[0,1].map(()=>{
    const fb=make('Framebuffer'),tex=texture(4,T,true);
    gl.bindFramebuffer(F,fb);
    gl.framebufferTexture2D(F,gl.COLOR_ATTACHMENT0,T,tex,0);
    return {fb,tex};
  });
  gl.bindFramebuffer(F,null);
  gl.disable(gl.DITHER);
  const triangle=()=>gl.drawArrays(gl.TRIANGLES,0,3);
  function bakeVolume({tex,size},unit,use,params){
    gl.bindFramebuffer(F,layers);
    gl.drawBuffers(attachments);
    gl.viewport(0,0,size[0],size[1]);
    const values={...params,texel:size.map(x=>1/x)};
    for(let z=0;z<size[2];z+=4){
      for(let a=0;a<4;a++)gl.framebufferTextureLayer(F,attachments[a],tex,0,z+a);
      if(z===0&&gl.checkFramebufferStatus(F)!==gl.FRAMEBUFFER_COMPLETE)
        throw Error('Cannot render volume slices on this WebGL device.');
      values.slice=z;
      use(values);
      triangle();
    }
    gl.bindFramebuffer(F,null);
    gl.activeTexture(gl.TEXTURE0+unit);
    gl.generateMipmap(V);
  }

  let lobes,measureState,points;
  let formKey='',fieldKey='',lightKey='',previous='',offset,sequence=0,size='';
  function draw(options={},camera,time=0,{quality=1,accumulate=true,history=.88}={}){
    const s=scene(options);
    const {cloud,seed,erosion,density,elevation,bearing,wind,scattering,rays,haze,exposure}=s;
    const {span,center,extinction,kind}=clouds[cloud];
    const lamp=lighting[s.lighting];
    const w=canvas.width,h=canvas.height;
    const {position,yaw,pitch,fov,roll=0}=camera??frame(cloud,w/h);
    const formID=[cloud,seed].join();
    if(formID!==formKey){
      const form=buildForm(cloud,seed);
      offset=form.offset;
      lobes=form.lobes;
      gl.activeTexture(gl.TEXTURE1);
      gl.texSubImage3D(V,0,0,0,0,...grid,gl.RED,gl.UNSIGNED_BYTE,form.data);
      formKey=formID;
    }
    const sun=direction(bearing*rad,elevation*rad);
    const common={span,kind,origin:[0,center,0],offset,sun,extinction:extinction*density,
      erosion,cells:0,form:1,field:2,lighting:3,history:4};
    const fieldID=[formID,erosion].join();
    if(fieldID!==fieldKey){
      for(const unit of [2,3]){
        gl.activeTexture(gl.TEXTURE0+unit);
        const wrap=(kind===5||kind===7)?gl.MIRRORED_REPEAT:gl.CLAMP_TO_EDGE;
        gl.texParameteri(V,gl.TEXTURE_WRAP_S,wrap);
        gl.texParameteri(V,gl.TEXTURE_WRAP_R,wrap);
      }
      bakeVolume(field,2,prepare,common);
      fieldKey=fieldID;
    }
    const lightID=[fieldKey,elevation,bearing,density].join();
    if(lightKey!==lightID){
      bakeVolume(light,3,illuminate,common);
      lightKey=lightID;
    }
    const res=[w,h].join();
    if(res!==size){
      for(const {tex} of targets){
        bind(4,T,tex);
        gl.texImage2D(T,0,gl.RGBA8,w,h,0,gl.RGBA,gl.UNSIGNED_BYTE,null);
        gl.generateMipmap(T);
      }
      size=res;
    }
    const id=[lightID,s.lighting,position,yaw,pitch,fov,scattering,rays,haze,exposure,s.shear,s.lift,s.swirl,s.pass,s.reveal,s.slice,roll,s.assembly,res,quality].join();
    if(id!==previous||!accumulate||s.pass>=5)sequence=0;
    previous=id;
    const write=targets[sequence%2],read=targets[1-sequence%2];
    gl.viewport(0,0,w,h);
    bind(4,T,read.tex);
    gl.bindFramebuffer(F,write.fb);
    integrate({...lamp,...common,resolution:[w,h],angles:[yaw,pitch],eye:position,fov:fov*rad,
      subpixel:[(sequence*.754877666+.5)%1-.5,(sequence*.56984029+.5)%1-.5],
      sequence:(sequence*.61803398875)%1,blend:Math.min(history,sequence/(sequence+1)),
      quality,roll,flow:[s.shear,s.lift,s.swirl],diagnostic:s.pass,reveal:s.reveal,cutPlane:s.slice,
      seconds:time*wind,scattering,rays,haze:haze*lamp.mist,exposure});
    triangle();
    measureState={...common,cutPlane:s.slice,diagnostic:s.pass};
    if(s.pass>=5){
      points??=makeSamples(gl,make,program,header,shared);
      points(lobes,{...measureState,eye:position,angles:[yaw,pitch],fov:fov*rad,
        roll,resolution:[w,h],assembly:s.assembly,reveal:s.reveal});
    }
    gl.bindFramebuffer(F,null);
    bind(4,T,write.tex);
    gl.generateMipmap(T);
    const plane=2*Math.tan(fov*rad*.5);
    const horizontal=sun[0]*Math.sin(yaw)+sun[2]*Math.cos(yaw);
    const depth=horizontal*Math.cos(pitch)+sun[1]*Math.sin(pitch);
    const x=sun[0]*Math.cos(yaw)-sun[2]*Math.sin(yaw);
    const y=sun[1]*Math.cos(pitch)-horizontal*Math.sin(pitch);
    const q=Math.max(.01,depth)*plane;
    const emitter=[.5+(x*Math.cos(roll)+y*Math.sin(roll))*h/(q*w),.5+(y*Math.cos(roll)-x*Math.sin(roll))/q];
    const edge=Math.min(emitter[0],emitter[1],1-emitter[0],1-emitter[1]);
    const energy=!(s.pass&&s.reveal>=1)&&depth>0?Math.min(1,Math.max(0,edge*8))*rays*haze*lamp.halo:0;
    const shaft=lamp.direct.map(c=>Math.sqrt(c)*energy*1.54);
    finishFrame({imageTex:4,resolution:[w,h],emitter,shaft,filtering:quality===0?.74:0});
    triangle();
    sequence++;
    return canvas;
  }
  function still(options,camera,time=0,samples=8){
    for(let i=0;i<samples;i++)draw(options,camera,time,{quality:2,accumulate:i!==0,history:1});
    return canvas;
  }
  let read;
  function profile(){
    if(!measureState)return null;
    read??=makeProbe(gl,make,program,header,shared);
    return {lobes,...read(measureState)};
  }
  return {draw,still,profile,dispose(){for(const release of resources.splice(0))release();}};
}
```

## `engine/library.mjs`

```js
// All distances are in kilometres. Camera angles are radians, artist controls degrees.
export const clouds = {
  cumulus: {kind:0, name:'Cumulus', span:[11.6, 7.5, 11.6], center:2, focus:[.17,1.94,0], distance:9.27, pitch:.035, fov:40.5, extinction:36},
  cumulonimbus: {kind:1, name:'Cumulonimbus', span:[21,14,17], center:5, focus:[-.35,5.18,0], distance:20, pitch:.025, fov:40, extinction:24},
  cirrus: {kind:2, name:'Cirrus', span:[24,9,17], center:3, focus:[0,2.86,0], distance:13.1, pitch:.25, fov:42, extinction:2.25},
  lenticular: {kind:3, name:'Lenticular', span:[16,8,12], center:2, focus:[0,2.12,0], distance:11.5, pitch:.16, fov:36, extinction:19},
  mammatus: {kind:4, name:'Mammatus', span:[21,9,21], center:2.2, focus:[0,2.13,-1.97], distance:6.45, pitch:.48, fov:59, extinction:19},
  stratocumulus: {kind:5, name:'Stratocumulus', span:[21,6,21], center:1.1, focus:[0,1.25,0], distance:7.6, pitch:-.39, fov:51, extinction:20},
  supercell: {kind:6, name:'Supercell', span:[23,12,21], center:3.3, focus:[0,3.85,0], distance:17.1, pitch:.079, fov:42, extinction:27},
  sea: {kind:7, name:'Sea of clouds', span:[24,7,24], center:1.3, focus:[0,1.94,0], distance:6.9, pitch:-.17, fov:50, extinction:21}
};

// Linear RGB. Separate sky, scattered skylight and key spectra let the cloud
// keep a cool fill even when the direct beam is strongly reddened.
export const lighting = {
  alpine: {name:'High altitude', bearing:73, elevation:38,
    zenith:[.006,.062,.215], horizon:[.52,.89,1.32], below:[.076,.22,.47],
    direct:[2.68,2.53,2.32], sky:[.32,.52,.83], bounce:[.13,.16,.23], mist:.62, halo:.32},
  silver: {name:'Silver lining', bearing:-11, elevation:12.4,
    zenith:[.008,.029,.082], horizon:[.17,.26,.38], below:[.042,.076,.135],
    direct:[2.44,2.43,2.36], sky:[.29,.4,.6], bounce:[.072,.092,.14], mist:.77, halo:1.06},
  dawn: {name:'Pastel dawn', bearing:-54, elevation:7,
    zenith:[.049,.135,.38], horizon:[1.35,.77,.62], below:[.167,.137,.29],
    direct:[3.45,1.49,.93], sky:[.62,.52,.91], bounce:[.21,.147,.24], mist:.86, halo:.67},
  gold: {name:'Golden hour', bearing:56, elevation:13,
    zenith:[.009,.061,.185], horizon:[.96,.69,.49], below:[.047,.121,.248],
    direct:[4.84,2.27,.89], sky:[.24,.37,.65], bounce:[.089,.105,.152], mist:1.04, halo:.92},
  ember: {name:'Afterglow', bearing:-19, elevation:2,
    zenith:[.012,.015,.056], horizon:[1.17,.228,.071], below:[.061,.024,.064],
    direct:[5.85,1.04,.25], sky:[.255,.153,.34], bounce:[.112,.039,.056], mist:1.15, halo:1.14},
  storm: {name:'Storm light', bearing:32, elevation:9,
    zenith:[.01,.025,.041], horizon:[.257,.334,.34], below:[.022,.051,.077],
    direct:[1.71,1.64,1.29], sky:[.11,.19,.26], bounce:[.056,.076,.1], mist:1.32, halo:.745},
  moon: {name:'Moonlight', bearing:21, elevation:11.5,
    zenith:[.002,.004,.016], horizon:[.037,.08,.16], below:[.003,.009,.034],
    direct:[.292,.51,.84], sky:[.047,.093,.2], bounce:[.011,.021,.041], mist:.78, halo:.52}
};
export const defaults = Object.freeze({
  cloud:'cumulus', lighting:'gold', seed:18, density:1, erosion:1.38, wind:1,
  scattering:1, rays:1, exposure:0, haze:1,
  shear:.36, lift:.55, swirl:.32, pass:0, reveal:1, slice:0, assembly:1
});
function angles(id){
  const {bearing,elevation}=lighting[id];
  return {bearing,elevation};
}
export function scene(options={}){
  const id=Object.hasOwn(lighting,options.lighting)?options.lighting:defaults.lighting;
  const cloud=Object.hasOwn(clouds,options.cloud)?options.cloud:defaults.cloud;
  return {...defaults,...angles(id),...options,lighting:id,cloud,seed:(options.seed??defaults.seed)>>>0};
}
export const rad=Math.PI/180;
export function direction(yaw,pitch){
  return [Math.sin(yaw)*Math.cos(pitch),Math.sin(pitch),Math.cos(yaw)*Math.cos(pitch)];
}
export function orbit(target,distance,yaw,pitch,fov){
  const f=direction(yaw,pitch);
  return {position:target.map((x,i)=>x-distance*f[i]),yaw,pitch,fov};
}
export function frame(cloud,aspect=16/9){
  const {focus,distance,pitch,fov}=clouds[cloud];
  return orbit(focus,distance*Math.pow(Math.max(1,1.53/aspect),.68),0,pitch,fov);
}
```

## `engine/forms.mjs`

```js
import {clouds} from './library.mjs';

export function generator(seed) {
  let n=seed>>>0;
  return ()=>{
    n=(n+0x6D2B79F5)>>>0;
    let v=Math.imul(n^(n>>>15),1|n);
    v^=v+Math.imul(v^(v>>>7),61|v);
    return ((v^(v>>>14))>>>0)/4294967296;
  };
}

export const grid=[112,80,112];
// Splat ellipsoidal distance fields into a coarse scaffold once per seed.
// The edge width is expressed in km so that tiny lobes can break into mist.
function scaffold({span,center}){
  const [nx,ny,nz]=grid;
  const data=new Uint8Array(nx*ny*nz), lobes=[];
  const [sx,sy,sz]=span.map((s,i)=>grid[i]/s);
  function puff(x,y,z,rx,ry,rz,k=.095){
    lobes.push(x,y,z,rx,ry,rz,k);
    const r=Math.min(rx,ry,rz);
    const gain=127.5/.84, rel=1+Math.min(.86,.49/r);
    const cx=x*sx+nx*.5-.5,cy=(y-center)*sy+ny*.5-.5,cz=z*sz+nz*.5-.5;
    const ax=rx*sx,ay=ry*sy,az=rz*sz;
    const x0=Math.max(0,Math.floor(cx-ax*rel)),x1=Math.min(nx,Math.ceil(cx+ax*rel)+1);
    const y0=Math.max(0,Math.floor(cy-ay*rel)),y1=Math.min(ny,Math.ceil(cy+ay*rel)+1);
    const z0=Math.max(0,Math.floor(cz-az*rel)),z1=Math.min(nz,Math.ceil(cz+az*rel)+1);
    const width=k*gain;
    for(let l=z0;l<z1;l++){
      const dz=((l-cz)/az)**2;
      for(let j=y0;j<y1;j++){
        const d=dz+((j-cy)/ay)**2;
        if(d>rel*rel)continue;
        let i=(l*ny+j)*nx+x0;
        for(let m=x0;m<x1;m++,i++){
          const dist=(d+((m-cx)/ax)**2);
          if(dist>rel*rel)continue;
          const v=127.5+gain*r*(1-Math.sqrt(dist));
          const b=data[i];
          const t=Math.max(0,width-Math.abs(b-v));
          data[i]=Math.min(255,Math.max(v,b)+.25*t*t/width+.5);
        }
      }
    }
  }
  return {data,puff,lobes};
}
function cumulus({puff,rand,jitter}){
  const tilt=jitter(.17);
  const crown=jitter(.42);
  function head(x,y,z,r,h,d,n){
    puff(x,y,z,r,h,d);
    for(let i=0;i<n;i++){
      const a=rand()*Math.PI*2, v=rand()*1.44-.52, u=Math.sqrt(1-v*v);
      const size=.19+rand()*.34;
      const spread=1-size*.67+rand()*.23;
      const b=r*size;
      puff(x+r*spread*u*Math.cos(a),y+h*v*spread,z+d*u*Math.sin(a)*spread,
            b,b*(.78+rand()*.51),b*(.84+rand()*.3),.063);
    }
  }
  // Low horizontal shelf, then a series of updrafts of unequal age.
  puff(0,.48,.05,2.9,.63,1.63);
  for(let i=0;i<23;i++){
    const x=jitter(3.12), r=.38+rand()*.65;
    const z=jitter(1.35)*Math.sqrt(1-(x/3.5)**2);
    puff(x,.32+rand()*.28,z,r*1.33,.36+r*.25,r*.96);
  }
  for(const [x,y,z,r,h,d,n] of [
    [-2.47,.84,.07,.83,.68,.83,13],[-1.84,1.27,.35,.85,.84,.89,12],
    [-1.25,1.18,-.61,.77,.90,.83,13],[-.72,1.87,.11,1.16,1.46,1.15,19],
    [-.58,3,.22,1.02,1.12,.97,18],[.47,1.85,.43,1.27,1.54,1.34,18],
    [.75,2.78,.53,.86,.91,.98,15],[.17,1.21,-1.03,1.03,1.14,.89,17],
    [1.51,1.5,-.44,1.06,1.11,.96,17],[2.3,1,.3,.88,.89,.72,14],
    [3.1,.6,.25,.62,.48,.57,8]
  ]){
    const s=1+jitter(.135);
    head(x+jitter(.23)+tilt*y,y+jitter(.15)+crown*Math.max(0,y-1)*.5,z+jitter(.26),r*s,h*s,d*s,n);
  }
  for(let i=0;i<26;i++){
    const a=rand()*Math.PI*2;
    const b=.16+.43*rand();
    puff(3.57*Math.cos(a)+jitter(.46),rand()*.76,1.92*Math.sin(a)+jitter(.32),b,.47*b,b*.7);
  }
}
function cumulonimbus({puff,rand,jitter}){
  // Plumes overshoot the stable layer while the ice cap spreads downwind.
  const shear=.86+jitter(.58);
  puff(-.72,.91,0,5.08,1.19,3.02);
  for(let i=0;i<34;i++){
    const x=jitter(4.6), z=jitter(1.96);
    const h=.75+rand()**2*3.57;
    puff(x,.61*h,z,.72+rand(),.63*h,.67+rand());
  }
  for(let i=0;i<17;i++){
    const a=i*2.399, w=rand()*2.37;
    const x=-1.9+w*Math.cos(a),z=w*Math.sin(a);
    const h=8.69-w*.84+jitter(1.26);
    const r=1.03+jitter(.34);
    puff(x+shear*.5,h*.51,z,r,h*.51,r);
    for(let j=0;j<14;j++){
      const y=1.06+rand()*(h-.72), b=.46+rand()*.69;
      puff(x+shear*y*.137+jitter(r),y,z+jitter(r),b,b*1.21,b,.17);
    }
  }
  puff(.67,8.3,.49,7.12,1.07,3.6,.2);
  for(let i=0;i<26;i++){
    const x=jitter(5.86)+.78;
    const r=rand()*.91+.53;
    puff(x,8.26+jitter(.42),jitter(2.18),r*2,r*.58,r,.14);
  }
  puff(-1.33,9.03,-.35,2.3,1.23,1.74);
}
function cirrus({puff,jitter,rand}){
  // Guides get drawn out into ice fibres by the shear field in the shader.
  for(let i=0;i<17;i++){
    const x=jitter(4.1),y=3+jitter(1.51),z=jitter(4.2);
    const l=2.24+rand()*3.7;
    puff(x,y,z,l,.27+rand()*.24,.57+rand()*1.51);
    puff(x-l*.64,y-.04,z,l*.62,.24,.6);
  }
}
function lenticular({puff,rand,jitter}){
  const layers=4+Math.floor(2*rand());
  const shift=jitter(.62);
  for(let i=0;i<layers;i++){
    const t=i/(layers-1);
    const r=4.2-t*1.17+.79*Math.sin(t*4.64)+jitter(.31);
    const y=1.02+2.41*t;
    const x=shift*(i-1)+jitter(.28);
    puff(x,y,jitter(.24),r,.25+(1-t)*.16,r*.67);
    puff(x+.12,y-.12,jitter(.15),r*.84,.21,r*.56);
  }
}
function mammatus({puff,jitter,rand}){
  puff(0,4.23,1.44,8.82,1.10,7.42);
  // A suspended cellular canopy with pendant lobes of varying depth.
  for(let j=-3;j<=6;j++)for(let i=-5;i<=5;i++){
    const x=1.57*(i+.5*(j&1))+jitter(.34);
    const z=j*1.42+jitter(.39);
    if(Math.hypot(x*.93,z-1.7)>7.95+jitter(.8))continue;
    const r=.70+rand()*.4;
    const h=1.17+rand()*1.09+.18*Math.sin(i*.9+j*.64);
    puff(x,3.29+jitter(.23),z,r,h,r*.96,.14);
    if(rand()<.32)puff(x+.57,3.18,z-.51,r*.58,h*.78,r*.52,.15);
  }
}
function stratocumulus({puff,rand,jitter}){
  // Rows of shallow cells alternate with clear slots.
  for(let i=-5;i<=5;i++)for(let j=-6;j<=6;j++){
    if(rand()<.21)continue;
    const x=i*2.12+jitter(.73);
    const z=j*1.86+.48*Math.sin(x*.92+j*.8)+jitter(.23);
    const r=.66+rand()*.84;
    puff(x,.83+jitter(.13),z,1.36*r,.54*r,.75*r,.14);
    puff(x-.63,.94+jitter(.24),z+.16,r,.47*r,.57*r);
  }
}
function supercell({puff,rand,jitter}){
  // A low wall cloud, flared mesocyclone and spiral bands of scud.
  puff(-.53,3.7,0,3.9,3,3.7);
  puff(.24,6.3,.34,8.64,1.45,6.23);
  puff(-1.21,1.23,-.6,2.07,1.14,1.86);
  for(let i=0;i<90;i++){
    const a=i*.37, h=.5+rand()*5.32;
    const w=1.19+h*.9+jitter(.43),b=.51+rand()*1.04;
    puff(-1+h*.22+Math.cos(a)*w,h,Math.sin(a)*w*.83,b*1.36,b*.53,b*1.23,.12);
  }
  for(let i=0;i<22;i++){
    const a=i*.22;
    puff(-.48+2.97*Math.cos(a),1.15+jitter(.43),2.67*Math.sin(a),.77,.46+rand()*.51,.81);
  }
}
function sea({puff,rand,jitter}){
  // Long swell is computed in the shader. These towers breach its surface.
  for(let i=0;i<138;i++){
    const x=jitter(12),z=jitter(12),r=.34+rand()*1.42;
    const h=.52+rand()**3*1.74;
    puff(x,1.05,z,r,h,r,.21);
    puff(x+.59,1.08+h*.35,z+.34,r*.61,h*.59,r*.6);
  }
}
const recipes={cumulus,cumulonimbus,cirrus,lenticular,mammatus,stratocumulus,supercell,sea};
export function buildForm(id,seed){
  const rand=generator(seed);
  const jitter=amount=>(2*rand()-1)*amount;
  const {data,puff,lobes}=scaffold(clouds[id]);
  const offset=[rand(),rand(),rand()];
  recipes[id]({puff,rand,jitter});
  return {data,offset,lobes:Float32Array.from(lobes)};
}
```

## `engine/samples.mjs`

```js
// The construction views read the same lobe buffer and textures as the ray marcher.
export function makeSamples(gl,make,program,header,shared){
  const vert=header+shared+`
  layout(location=0) in vec3 centre;
  layout(location=1) in vec3 radii;
  uniform vec3 eye;
  uniform vec2 angles,resolution;
  uniform float fov,roll,assembly,cutPlane;
  uniform int diagnostic;
  out vec4 ink;
  const float PI=3.14159265;
  void main(){
    vec3 f=vec3(sin(angles.x),0.,cos(angles.x));
    vec3 right=vec3(f.z,0.,-f.x);
    vec3 up=UP*cos(angles.y)-f*sin(angles.y);
    vec3 front=f*cos(angles.y)+UP*sin(angles.y);
    vec3 p;
    float size=1.;
    vec3 cold=vec3(.23,.72,1.),hot=vec3(1.,.39,.108);
    if(diagnostic==5){
      // Each instance is one actual ellipsoid, drawn as a family of rings.
      float band=float(gl_VertexID/160);
      float phi=2.*PI*float(gl_VertexID%160)/160.;
      float u=band<3.?0.:(band-8.)/6.;
      float r=sqrt(1.-u*u);
      vec3 a=vec3(r*cos(phi),u,r*sin(phi));
      if(band<1.)a=a.xzy;
      else if(band<2.)a=a.yxz;
      float j=float(gl_InstanceID);
      float lag=fract(j*.61803399);
      float growth=smoothstep(.68*lag,.68*lag+.32,assembly);
      p=centre+(centre-origin)*(.46*(1.-assembly))+a*radii*growth;
      float facing=max(0.,dot(normalize(eye-centre),a));
      float outline=pow(1.-abs(dot(normalize(eye-centre),a)),4.);
      vec3 col=mix(cold,vec3(.89,.97,1.),facing);
      if(growth<.998||mod(j,13.)<1.)col=mix(hot,vec3(1.,.9,.64),facing*.6);
      float k=band<3.?.78:.31;
      if(band==8.)k=0.;
      size=2.43;
      ink=vec4(col,growth*k*(.13+.66*facing+.35*outline)*smoothstep(.055,.31,max(radii.x,radii.y)));
      if(gl_VertexID==0){p=centre+(centre-origin)*(.46*(1.-assembly));size=4.8;ink=vec4(1.,.64,.23,growth*.96);}
    }else{
      ivec3 dim=textureSize(field,0);
      int j=gl_VertexID;
      ivec3 index=ivec3(j%dim.x,(j/dim.x)%dim.y,j/(dim.x*dim.y));
      vec3 uv=(vec3(index)+.5)/vec3(dim);
      vec2 voxel=texelFetch(field,index,0).rg;
      float d=voxel.r-.5;
      if(d<-.078||uv.z+0.003<cutPlane){
        gl_Position=vec4(2.,2.,2.,1.);gl_PointSize=1.;ink=vec4(0.);return;
      }
      vec4 l=textureLod(lighting,uv,0.);
      float shell=exp(-22.*abs(d));
      float edge=exp(-abs(uv.z-cutPlane)*78.);
      vec3 base=mix(cold,vec3(.95,.99,1.),l.g*.6+l.r*.36);
      p=world(uv);
      float fall=exp(-abs(uv.z-.39)*3.);
      size=3.5+1.75*edge+1.64*shell;
      vec3 c=mix(base,hot+vec3(.14,.08,0.),clamp(edge*2.+.16*l.b,0.,1.));
      ink=vec4(c,fall*(.15*voxel.g+.61*shell+.35*l.g*shell)+.73*edge);
    }
    vec3 delta=p-eye;
    float z=dot(delta,front);
    vec2 xy=vec2(dot(delta,right),dot(delta,up));
    xy=mat2(cos(roll),-sin(roll),sin(roll),cos(roll))*xy;
    gl_Position=vec4(xy*vec2(resolution.y/resolution.x,1.)/tan(fov*.5),0.,z);
    gl_PointSize=max(1.1,size*(resolution.y/935.)*clamp(span.x/max(.001,z),.68,1.7));
  }`;
  const frag=header+`
  precision highp float;
  in vec4 ink;
  uniform vec2 resolution;
  uniform float reveal;
  out vec4 color;
  void main(){
    if(gl_FragCoord.x>=reveal*resolution.x)discard;
    vec2 d=gl_PointCoord-.5;
    color=vec4(ink.rgb,ink.a*exp(-16.*dot(d,d)));
  }`;
  const use=program(frag,'Samples',vert);
  const vao=make('VertexArray'),buffer=make('Buffer');
  gl.bindVertexArray(vao);
  gl.bindBuffer(gl.ARRAY_BUFFER,buffer);
  for(let j=0;j<2;j++){
    gl.enableVertexAttribArray(j);
    gl.vertexAttribPointer(j,3,gl.FLOAT,false,28,12*j);
    gl.vertexAttribDivisor(j,1);
  }
  gl.bindVertexArray(null);
  let previous;
  return (lobes,params)=>{
    if(lobes!==previous){
      gl.bindBuffer(gl.ARRAY_BUFFER,buffer);
      gl.bufferData(gl.ARRAY_BUFFER,lobes,gl.STATIC_DRAW);
      previous=lobes;
    }
    gl.bindVertexArray(vao);
    gl.enable(gl.BLEND);
    gl.blendFunc(gl.SRC_ALPHA,gl.ONE);
    use(params);
    if(params.diagnostic===5)gl.drawArraysInstanced(gl.POINTS,0,14*160,lobes.length/7);
    else gl.drawArraysInstanced(gl.POINTS,0,160*112*160,1);
    gl.disable(gl.BLEND);
    gl.bindVertexArray(null);
  };
}

// Read back one 256-pixel transect. The horizontal graph samples along +X
// through the section. For transport the probe follows the light axis.
export function makeProbe(gl,make,program,header,shared){
  const shader=header+shared+`
  uniform float cutPlane;
  uniform int diagnostic;
  out vec4 values;
  void main(){
    float u=gl_FragCoord.x/256.;
    vec3 uv=vec3(u,.5,cutPlane==0.?.5:cutPlane);
    if(diagnostic==1)uv=vec3(u,cutPlane,.5);
    if(diagnostic==3||diagnostic==4||diagnostic==0){
      float len=1./max(max(abs(sun.x/span.x),abs(sun.y/span.y)),abs(sun.z/span.z));
      uv=.5+sun/span*(.5-u)*len;
    }
    vec4 light=textureLod(lighting,uv,0.);
    vec2 f=textureLod(field,uv,0.).rg;
    float tau=(1./max(.015,light.r)-1.)/.24;
    values=vec4(textureLod(form,uv,0.).r,f.g,exp(-tau),light.b);
  }`;
  const use=program(shader,'Field probe');
  const frame=make('Framebuffer'),storage=make('Renderbuffer');
  gl.bindRenderbuffer(gl.RENDERBUFFER,storage);
  gl.renderbufferStorage(gl.RENDERBUFFER,gl.RGBA8,256,1);
  gl.bindFramebuffer(gl.FRAMEBUFFER,frame);
  gl.framebufferRenderbuffer(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.RENDERBUFFER,storage);
  const values=new Uint8Array(4*256);
  return params=>{
    gl.bindFramebuffer(gl.FRAMEBUFFER,frame);
    gl.viewport(0,0,256,1);
    use(params);
    gl.drawArrays(gl.TRIANGLES,0,3);
    gl.readPixels(0,0,256,1,gl.RGBA,gl.UNSIGNED_BYTE,values);
    gl.bindFramebuffer(gl.FRAMEBUFFER,null);
    gl.viewport(0,0,gl.drawingBufferWidth,gl.drawingBufferHeight);
    return {values};
  };
}
```

## `engine/noise.mjs`

```js
// Bake one repeatable seamless noise volume locally. No third-party assets.
import {writeFileSync} from 'node:fs';
let seed=773134;
const random=()=>((seed=Math.imul(1664525,seed)+1013904223>>>0)/4294967296);
const smooth=t=>t*t*(3-2*t);
const lerp=(a,b,t)=>a+t*(b-a);
const wrap=(i,n)=>(i+n)%n;
function lattice(n,channels){
  const a=Float32Array.from({length:n*n*n*channels},random);
  const index=(x,y,z)=>channels*(wrap(x,n)+n*(wrap(y,n)+n*wrap(z,n)));
  if(channels===1)return (x,y,z)=>{
    const i=Math.floor(x*=n),j=Math.floor(y*=n),k=Math.floor(z*=n);
    const u=smooth(x-i),v=smooth(y-j),w=smooth(z-k);
    const l=(j,k)=>lerp(a[index(i,j,k)],a[index(i+1,j,k)],u);
    return lerp(lerp(l(j,k),l(j+1,k),v),lerp(l(j,k+1),l(j+1,k+1),v),w);
  };
  return (x,y,z)=>{
    const i=Math.floor(x*=n),j=Math.floor(y*=n),k=Math.floor(z*=n);
    let r=1;
    for(let c=k-1;c<=k+1;++c)for(let b=j-1;b<=j+1;++b)for(let d=i-1;d<=i+1;++d){
      const q=index(d,b,c);
      const px=d-x+a[q],py=b-y+a[q+1],pz=c-z+a[q+2];
      r=Math.min(r,px*px+py*py+pz*pz);
    }
    return 1-Math.sqrt(r);
  };
}
const f=[4,8,16,32].map(n=>lattice(n,1));
const w=[5,11,23].map(n=>lattice(n,3));
const N=96;
const data=new Uint8ClampedArray(N**3*4);
for(let z=0,i=0;z<N;z++)for(let y=0;y<N;y++)for(let x=0;x<N;x++){
  const q=(x+.5)/N,r=(y+.5)/N,s=(z+.5)/N;
  data[i++]=(0.58*f[0](q,r,s)+0.25*f[1](q,r,s)+0.12*f[2](q,r,s)+0.05*f[3](q,r,s))*255;
  for(let j=0;j<3;j++)data[i++]=w[j](q,r,s)*255;
}
writeFileSync(new URL('./cells.dat',import.meta.url),data);
```

## `engine/volume.glsl`

```glsl
// Shared by the volume builders and the camera pass.
precision highp float;
precision highp sampler3D;
precision highp sampler2D;
uniform sampler3D cells, form, field, lighting;
uniform vec3 span, origin, offset, sun;
uniform float extinction, erosion;
uniform int kind;
bool blanket(){return kind==5||kind==7;}
float textureStrength(){
  if(kind==3)return .132;
  if(kind==2)return .55;
  if(kind==4)return .305;
  return 1.;
}
const vec3 UP=vec3(0.,1.,0.);
float sat(float v){return clamp(v,0.,1.);}
vec4 noise3(vec3 p){return textureLod(cells,p+offset,0.);}
vec3 coord(vec3 p){return (p-origin)/span+.5;}
vec3 world(vec3 uv){return (uv-.5)*span+origin;}
float mask(float d){return smoothstep(-.018,.181,d);}
float cell(vec4 a){return dot(a.gba,vec3(.64,.265,.095))-.485;}
float macro(vec3 p){
  return (textureLod(form,coord(p),0.).x-.5)*1.68;
}
float structure(vec3 p){
  float base=macro(p);
  if(base<-.61&&kind!=7&&kind!=6&&kind!=2&&kind!=3)return -.5;
  vec4 m=noise3(p*.077);
  vec4 a=noise3(.147*p+.064*(m.brg-.5));
  vec4 b=noise3(.359*p+.046*(a.rab-.5));
  vec4 c=noise3(.782*p+.041*(b.rga-.5));
  if(kind==2){
    float curve=.24*sin(.75*p.x+.48*p.z+offset.z*4.)+.27*sin(p.z*.8);
    vec3 pos=p-vec3(0.,curve+.13*p.x-.019*p.x*p.x,.21*p.x);
    vec4 tails=noise3(pos*vec3(.052,.61,.239)+.069*(m.rga-.5));
    vec4 fibres=noise3(pos*vec3(.076,1.41,.61)+.041*(tails.rgb-.5));
    float lines=.48*(tails.r-.5)+.26*cell(tails)+.18*cell(fibres)+.16*(fibres.r-.5);
    return .44*macro(pos+.31*(m.brg-.5))+erosion*lines-.131;
  }
  if(kind==3){
    vec3 q=p;
    q.y+=.019*p.x*p.x+.01*p.z*p.z+.032*sin(p.x*1.72+offset.y*6.);
    float d=macro(q+.09*(a.rgb-.5));
    return d+erosion*(.079*(m.r-.5)+.049*cell(b)+.033*cell(c));
  }
  if(kind==4){
    return macro(p+.235*(m.gbr-.5)+.133*(a.rgb-.5))+
           .25*(m.r-.5)+erosion*(.106*cell(a)+.06*cell(b)+.053*cell(c));
  }
  vec3 q=p+.49*(a.rbg-.5)+.28*(m.gbr-.5);
  float d=macro(q);
  if(kind==6){
    vec2 axis=p.xz-vec2(-1.04+p.y*.24,-.23)+.44*(m.gb-.5);
    float radius=length(axis*vec2(.96,1.14));
    float spin=atan(axis.y,axis.x)+offset.x*6.28;
    float band=p.y+.17*radius+.39*sin(spin*2.+radius*.61)+.49*(m.r-.5);
    float shelf=.32-abs(fract(.81*band+.13*sin(spin))-.5);
    float wall=1.67+.96*p.y+.79*sin(band*4.9)+.63*sin(spin*3.-p.y)+.53*(a.g-.5)-radius;
    float lathe=min(min(wall,.65*shelf),min(p.y-1.27,6.2-p.y));
    d=max(d-.28,lathe*2.32);
    return d+.38*(a.r-.5)+erosion*(.28*cell(b)+.182*cell(c)+.21*(b.r-.5)-.018);
  }
  if(kind==7){
    float sea=1.26+1.22*(m.r-.5)+.91*cell(a)-p.y;
    d=max(d,min(sea,p.y+.6));
  }
  if(kind==1&&p.y>7.){
    vec4 ice=noise3(p*vec3(.038,.58,.21)+.044*(a.grb-.5));
    d+=smoothstep(7.,8.3,p.y)*(.53*(ice.r-.5)+.39*cell(ice));
  }
  d+=.58*(m.r-.5)+.52*cell(a)+.23*(a.r-.5);
  d+=erosion*(.43*cell(b)+.275*cell(c)+.24*(b.r-.5)-.045);
  if(kind!=0)return min(d,p.y+.08+.14*(m.g-.5)+.15*cell(b));
  // Dry air entrained between rising columns leaves irregular, connected
  // low-density pockets. They admit sunlight well inside the formation.
  vec3 axis=vec3(.48+.27*sin(1.8*p.z+offset.y*5.),
                 1.99+.24*sin(1.47*p.z+.3)+.15*p.x,0.);
  vec2 gap=(p.xy-axis.xy)+.57*(m.br-.5)+.33*(a.rb-.5);
  float ch=length(gap*vec2(.91,1.24))-.54-.18*sin(p.z*2.1+offset.x*6.);
  float cleft=length(vec2(p.y-axis.y+.26*(a.g-.5),p.z-.6*p.x+.34*(m.r-.5)))-.48;
  d=min(d,min(ch,cleft)+.56*(a.r-.5)+.31*cell(b)+.17*cell(c));
  // The condensation level flattens only the underside.
  d=min(d,p.y+.095+.18*(m.g-.5)+.11*cell(b));
  return d;
}
```

## `engine/bake.glsl`

```glsl
uniform vec3 texel;
uniform float slice;
layout(location=0) out vec4 a;
layout(location=1) out vec4 b;
layout(location=2) out vec4 c;
layout(location=3) out vec4 d;

#ifdef BUILD_FIELD
vec4 sampleVolume(vec3 uv){
  float f=structure(world(uv));
  vec3 edge=abs(uv-.5);
  float wall=blanket()?edge.y:max(max(edge.x,edge.z),edge.y);
  f=mix(f,-.5,smoothstep(.456,.498,wall));
  return vec4(sat(f+.5),mask(f),0.,1.);
}
#else
float densityAt(vec3 uv,float lod){
  return textureLod(field,uv,lod).g;
}
vec4 sampleVolume(vec3 uv){
  // Exponentially expanding light cone, evaluated even in clear air. Its
  // shadow footprint is later integrated along the line of sight for shafts.
  vec3 v=uv, dir=sun/span;
  float tau=0., s=.063;
  for(int i=0;i<15;++i){
    tau+=s*densityAt(uv+dir*(.49*s),max(0.,float(i)*.28-.8));
    if(tau*extinction>85.)break;
    uv+=dir*s;
    s*=1.304;
  }
  tau*=extinction;
  // Elevation-dependent ambient occlusion from a widening sky cone.
  vec3 up=UP/span;
  float cover=.31*densityAt(v+up*.11,1.)+.30*densityAt(v+up*.32,2.)
             +.23*densityAt(v+up*.74,3.)+.16*densityAt(v+up*1.54,4.);
  float openSky=exp(-3.8*cover);
  float mass=densityAt(v,1.);
  float reflected=mass*(exp(-.21*tau)*.67+.33*exp(-.047*tau));
  // Side and lower hemisphere visibility keeps the underside modelled
  // when the upper cone is completely blocked by a thick cloud deck.
  vec3 side=normalize(vec3(sun.x,.001,sun.z))/span;
  float lower=.26*densityAt(v-up*.12,1.)+.28*densityAt(v-up*.29,2.)
      +.24*densityAt(v+side*.38-up*.16,2.)+.22*densityAt(v+side*.89-up*.3,3.);
  return vec4(1./(1.+.24*tau),openSky,reflected,exp(-4.15*lower));
}
#endif
void main(){
  vec3 v=vec3(gl_FragCoord.xy,slice+.5)*texel;
  a=sampleVolume(v);
  v.z+=texel.z;b=sampleVolume(v);
  v.z+=texel.z;c=sampleVolume(v);
  v.z+=texel.z;d=sampleVolume(v);
}
```

## `engine/trace.glsl`

```glsl
uniform vec2 resolution,angles,subpixel;
uniform vec3 eye, zenith,horizon,below,direct,sky,bounce;
uniform float fov, seconds, scattering, rays, haze, halo, exposure, sequence, blend;
uniform sampler2D history;
uniform int quality, diagnostic;
uniform float reveal, cutPlane, roll;
uniform vec3 flow; // horizontal shear, thermal lift, vorticity

out vec4 frag;

// A soft horizon through the entire lower hemisphere. No surface intersection.
vec3 skyLight(vec3 ray,float mu,out vec3 air){
  float y=ray.y+.047;
  float fall=sqrt(.0009+y*y);
  vec3 high=mix(zenith,horizon,exp(-9.1*fall));
  vec3 low=mix(below,horizon,exp(-6.5*fall));
  vec3 color=mix(low,high,smoothstep(-.09,.06,y));
  float a=max(.0,1.-mu);
  vec3 haloColor=direct*halo;
  color+=haloColor*(.028*exp(-4.9*a)+.152*exp(-30.*a));
  // Wind-streaked vapour at the tropopause. Project a thin shell onto
  // the view sphere, with smooth coordinates even below the horizon.
  vec3 uv=ray*vec3(1.16,5.7,1.85)+eye*.011-vec3(seconds*.00027,0.,0.);
  vec4 a0=noise3(uv*.51);
  vec4 a1=noise3(uv*1.45+.23*(a0.rga-.5));
  vec4 a2=noise3(uv*4.7+.19*(a1.rbg-.5));
  float vapour=smoothstep(.52,.81,a0.r*.53+a1.r*.29+a2.r*.18);
  color+=vapour*(.028+halo*.018)*(direct*.33+sky)*(.43+.57*exp(-9.*abs(y)));
  air=color;
  color+=haloColor*(.34*exp(-170.*a)+1.5*exp(-1470.*a)+7.*exp(-14500.*a));
  float moon=1.-smoothstep(.38,.63,direct.r);
  float disk=smoothstep(.99997-moon*.000076,.999984-moon*.000076,mu);
  return color+direct*42.*disk;
}

// Keep advection bounded. Eddy phases, condensation and edge peel continue
// independently at three scales. The density and light cache move together.
vec3 advect(vec3 p){
  float h=coord(p).y;
  float t=seconds*.018;
  vec3 q=p;
  // Sample backwards along a sheared streamline. Open decks can advect
  // indefinitely, isolated towers taper to zero displacement at the walls.
  float drift=blanket()?t*1.6:sin(t)*.84;
  q.x-=flow.x*drift*(.1+h*h);
  float spin=flow.z*(kind==6?.74:.23)*sin(t*.86)*(.4+.7*h);
  if(kind==6)spin+=.074*sin(.007*seconds+p.y*.25);
  q.xz=mat2(cos(spin),-sin(spin),sin(spin),cos(spin))*q.xz;
  vec4 w=noise3(q*.126+seconds*vec3(-.0011,-.00053,.00034));
  float billow=sin(t*1.27+.54*q.x+.75*q.z)-sin(.54*q.x+.75*q.z);
  float layer=kind==3?.33:kind==4?-.52:1.;
  q.y-=layer*flow.y*(.22*sin(t*1.67)*(.5+w.r)+.142*billow)*smoothstep(.05,.52,h);
  q+=textureStrength()*(.174+.21*flow.z*sin(.68*t))*(w.rgb-.5);
  q.x+=.09*sin(.017*seconds+.8*p.y);
  if(blanket())q.y+=.34*sin(q.x*.43+q.z*.13+seconds*.002);
  vec3 edge=abs(coord(p)-.5);
  float wall=blanket()?edge.y:max(max(edge.x,edge.y),edge.z);
  return mix(q,p,smoothstep(.396,.499,wall));
}
float boundary(vec3 p,float d,bool fine){
  vec3 scroll=seconds*vec3(-.0031,-.0018,.00048);
  if(kind==2){
    p.y-=.24*sin(.75*p.x+.48*p.z+offset.z*4.)+.13*p.x-.019*p.x*p.x;
    p*=vec3(.082,1.73,.62);
  }
  vec4 a=noise3(p*1.48+scroll);
  vec4 b=noise3(p*3.84+.047*(a.brg-.5)+scroll*1.72);
  float ripple=.207*cell(a)+.101*(a.r-.5)+.096*cell(b);
  if(fine){
    vec4 c=noise3(p*9.5+.052*(b.rab-.5)+scroll*2.96);
    ripple+=.052*cell(c)+.029*(c.r-.5);
  }
  return d+erosion*ripple*textureStrength();
}

float forwardPhase(float mu,float g){
  float d=1.+g*g-2.*g*mu;
  return (1.-g*g)/(d*sqrt(d));
}
vec3 scatter(vec3 p,float mu,float k,float phase){
  vec3 uv=coord(p);
  vec3 dir=sun/span;
  // Resolve the first two hundred metres at the actual erosion frequency.
  vec3 nearP=p+.035*sun;
  float d=textureLod(field,coord(nearP),0.).r-.5;
  if(quality>0&&abs(d)<.28)d=boundary(nearP,d,false);
  float k1=mask(d);
  float k2=textureLod(field,uv+.128*dir,0.).g;
  vec4 cache=textureLod(lighting,uv+.205*dir,0.);
  float tau=(.014*k+.063*k1+.128*k2)*extinction
            +(1./max(.022,cache.r)-1.)/.24;
  float h=sat((p.y+.22)/(origin.y*2.2));
  vec4 aperture=textureLod(lighting,uv,0.);
  float openSky=aperture.g;
  // Successive orders have shorter effective optical paths and broader lobes.
  float beam=phase*exp(-tau);
  float multiple=(.406+.103*mu)*exp(-.32*tau)+(.221+.02*mu)*exp(-.094*tau)+.068*exp(-.034*tau);
  // Irradiance from illuminated neighbours at two radii. The B channel
  // contains the product of occupied fraction and outgoing radiance.
  vec4 local=textureLod(lighting,uv,2.);
  vec4 wide=textureLod(lighting,uv+UP*.042,3.6);
  float indirect=local.b*.31+wide.b*.52;
  vec3 fill=sky*(.038+.095*h+(.16+.34*h)*openSky)+bounce*(.245+.19*(1.-h));
  float baseLight=kind==4?1.06:kind==6?.73:.24;
  fill+=aperture.a*baseLight*(bounce*.76+direct*.041+sky*.092);
  vec3 reflected=direct*(multiple+indirect)+fill;
  // In frontal light, leave headroom for surface relief. Broadly occluded
  // pockets collect less diffuse light than the sun-facing ridges.
  float back=smoothstep(.03,.91,-mu);
  float relief=mix(.42,1.,openSky);
  float shoulder=mix(1.,.49*relief+.06,back);
  return (direct*beam+scattering*reflected*(diagnostic==4&&gl_FragCoord.x<resolution.x*reveal?0.:1.))*shoulder;
}

vec2 intersect(vec3 p,vec3 rd){
  vec3 r=mix(vec3(-1.),vec3(1.),step(0.,rd))/max(abs(rd),vec3(1e-6));
  vec3 box=span;
  if(blanket())box.xz=vec2(140.);
  vec3 a=(origin-.5*box-p)*r, b=(origin+.5*box-p)*r;
  vec3 lo=min(a,b),hi=max(a,b);
  return vec2(max(0.,max(lo.x,max(lo.y,lo.z))),min(hi.x,min(hi.y,hi.z)));
}

vec3 integrate(vec3 rd,float mu,float jitter,vec3 background,vec3 air,out float transmittance){
  vec2 bounds=intersect(eye,rd);
  float limit=max(length(origin-eye)+.54*length(span),1.);
  if(blanket()){
    limit=42.;
    bounds.y=min(bounds.y,limit);
  }
  float phase=.22+.335*forwardPhase(mu,.64)+.043*forwardPhase(mu,.89)+.13*forwardPhase(mu,-.28);
  float T=1.;
  vec3 sum=vec3(0.);
  float t=bounds.x;
  float stepSize=quality==2?.023:quality==1?.045:.062;
  float first=0.;
  // At the finest step the longest diagonal takes ~930 intervals.
  // Preserve coverage even for a ray starting inside the volume.
  for(int i=0;i<1024;++i){
    if(t>=bounds.y||T<.004)break;
    float ds=stepSize*(.55+.45*smoothstep(.0,.72,t)+.04*t);
    if(blanket())ds+=max(.0,t-6.)*.019;
    vec3 p=advect(eye+(t+jitter*ds)*rd);
    float d=textureLod(field,coord(p),0.).r-.5;
    float skirt=.15*textureStrength()*min(1.48,erosion*.74);
    if(d< -skirt-.016){
      // After erosion and advection d is not a safe distance. Skipping
      // ahead can cross a thin wisp and shift every subsequent sample.
      t+=ds;
      continue;
    }
    if(d<.39)d=boundary(p,d,quality>0);
    float k=mask(d);
    if(k>.0002){
      vec3 light=scatter(p,mu,k,phase);
      // Resolve depth inside saturated fog with a short near-field fade.
      // It keeps eddies visible while flying a few metres from a dense lobe.
      float local=k;
      if(t<1.4){
        vec4 eddy=noise3(p*.93-seconds*.001);
        float wet=smoothstep(.12,.84,.62*eddy.r+.38*eddy.b);
        float nearFade=smoothstep(.16,1.4,t);
        local*=mix(.024+.14*wet,1.,nearFade);
        light*=mix(.54+wet*.87,1.,nearFade);
      }
      float w=T*(1.-exp(-local*extinction*ds));
      first+=w*t;
      sum+=w*light;
      T-=w;
    }
    t+=ds;
  }
  T*=smoothstep(.004,.008,T);
  transmittance=T;
  float travel=first+T*limit;
  float fog=1.-exp(-.0062*haze*travel);
  if(blanket())fog=1.-(1.-fog)*(1.-smoothstep(7.,38.,travel));
  vec3 rad=mix(sum,air*(1.-T),fog)+T*background;
  // Sample actual sun visibility along the camera ray in unoccupied air.
  float len=min(23.,travel);
  if(len>.0&&rays>0.){
    float occluded=0.;
    int n=quality==2?28:quality==1?16:13;
    for(int i=0;i<28;++i){
      if(i>=n)break;
      vec3 q=eye+len*((float(i)+jitter)/float(n))*rd;
      vec2 interval=intersect(q,sun);
      if(interval.x>=interval.y)continue;
      vec3 uv=coord(advect(q+sun*interval.x));
      float visibility=textureLod(lighting,uv,.0).r;
      occluded+=(1.-visibility*visibility)*exp(-.093*interval.x);
    }
    float path=occluded*len/float(n);
    float strength=rays*haze*path;
    float forward=pow(max(0.,mu),8.);
    rad*=exp(-min(1.37,strength*(.079+forward*.103)*(.66+.34*T)));
    rad+=direct*rays*haze*(.0003+.0056*forward)
           *max(0.,len-path)*exp(-.086*path);
  }
  return rad;
}

vec3 labBackground(){
  vec2 xy=gl_FragCoord.xy/resolution, p=(xy-.5)*vec2(resolution.x/resolution.y,1.);
  float dots=1.-smoothstep(.4,1.24,length(mod(gl_FragCoord.xy,28.)-14.));
  float g=exp(-3.7*dot(p,p));
  return vec3(.015,.026,.051)+vec3(.031,.075,.104)*g+vec3(.11,.15,.18)*dots*.70;
}

// SDF isopleths, clipped voxel sections and irradiance with light paths.
vec3 inspectVolume(vec3 rd,float jitter){
  vec2 hit=intersect(eye,rd);
  float t=hit.x,T=1.;
  vec3 result=vec3(0.);
  vec3 cyan=vec3(.16,.7,.99),ivory=vec3(.85,.99,1.),gold=vec3(1.,.42,.095);
  vec3 start=eye;
  float plane=origin.z+(cutPlane-.5)*span.z;
  float crossing=abs(rd.z)>.0001?(plane-eye.z)/rd.z:-1.;
  vec3 hitP=eye+rd*crossing;
  bool cut=diagnostic==2&&cutPlane>0.;
  if(cut&&rd.z>0.)t=max(t,crossing);
  if(cut&&rd.z<0.)hit.y=min(hit.y,crossing);
  vec3 beamDir=normalize(cross(sun,vec3(0.,0.,1.))+vec3(1e-7));
  float q=dot(beamDir,eye-origin);
  float b=dot(beamDir,rd);
  for(int i=0;i<282;i++){
    if(t>=hit.y||T<.006||t>39.)break;
    vec3 v=eye+rd*t;
    if(diagnostic==1){
      float d=macro(v);
      if(d>-.002){
        vec2 e=vec2(.039,0.);
        vec3 n=normalize(vec3(macro(v-e.xyy)-macro(v+e.xyy),
                    macro(v-e.yxy)-macro(v+e.yxy),macro(v-e.yyx)-macro(v+e.yyx))+1e-6);
        float rim=pow(1.-abs(dot(rd,n)),2.);
        float width=max(.002,t/resolution.y)*1.16;
        float h=v.y+.03*v.z;
        float curve=abs(fract(h*12.+.5)-.5)/12.;
        float isoline=1.-smoothstep(width*.11,width*.88,curve);
        float major=1.-smoothstep(width*.18,width,abs(fract(3.*h+.5)-.5)/3.);
        float intensity=pow(max(.0,.5+.5*dot(n,normalize(vec3(.33,.72,-.7)))),2.);
        float edge=exp(-abs(v.y-origin.y-(cutPlane-.5)*span.y)*10.);
        vec3 tint=mix(cyan,ivory,intensity);
        vec3 lit=tint*(.038+intensity*.21+rim*.44)
          +mix(tint,gold,edge)*(isoline*(.5+.37*intensity)+.46*major)+gold*edge*(.65+.3*rim);
        result=lit;T=0.;break;
      }
      t+=max(.003,-d*.65);
      continue;
    }
    float ds=.037+.002*t;
    vec3 p=advect(v+jitter*ds*rd);
    vec3 uv=coord(p);
    float d=textureLod(field,uv,0.).r-.5;
    if(diagnostic==2&&d<-.24){t+=max(ds,-d*.45);continue;}
    if(abs(d)<.35)d=boundary(p,d,true);
    float k=mask(d);
    vec4 cache=textureLod(lighting,uv,0.);
    float depth=(1./max(.015,cache.r)-1.)/.24;
    float vis=exp(-.21*depth);
    vec3 c;
    float tau;
    if(diagnostic==2){
      float rim=smoothstep(.0,.32,d);
      c=mix(cyan*.45,ivory,rim)*(.67+.81*vis);
      c+=gold*.42*cache.b;
      tau=k*ds*1.35;
    }else{
      // A sheet of parallel test rays in the plane spanned by the sun
      // and its projected normal. Beam energy is the cached transmission.
      vec3 orth=cross(beamDir,sun);
      float sheet=exp(-abs(dot(orth,v-origin))*6.);
      float axis=(q+b*t)*5.25;
      float lines=pow(.5+.5*cos(axis*6.283185),9.);
      float lengthwise=dot(sun,v-origin);
      float glint=pow(.5+.5*cos(lengthwise*4.4+seconds*2.2+floor(axis+.5)*17.),7.);
      float leak=exp(-depth);
      float beam=lines*sheet*(.52+1.26*glint)*leak;
      float density=k*8.5;
      float vapour=(.044+.07*sheet)*vis*(1.-k);
      tau=ds*(density+vapour);
      c=mix(vec3(.05,.061,.14),cyan*.59,vis);
      c+=(ivory*.59+gold*.85)*leak*k;
      result+=T*ds*(gold+.28*ivory)*beam*3.14;
    }
    float a=T*(1.-exp(-tau));
    result+=a*c;T-=a;
    t+=ds;
  }
  vec3 color=result+labBackground()*T;
  if(cut&&crossing>=0.){
    vec3 uv=coord(hitP);
    vec2 halfWidth=abs(uv.xy-.5);
    if(max(halfWidth.x,halfWidth.y)<.482){
      // The section is evaluated at the intersection, independent of step jitter.
      vec3 pos=advect(hitP);
      float d=textureLod(field,coord(pos),0.).r-.5;
      if(abs(d)<.38)d=boundary(pos,d,true);
      float rho=mask(d);
      float levels=.5+.5*cos(99.*d);
      float iso=pow(levels,5.);
      vec2 gr=abs(fract(hitP.xy*4.+.5)-.5);
      float grid=(1.-smoothstep(.015,.042,min(gr.x,gr.y)));
      float mark=step(.480,max(halfWidth.x,halfWidth.y));
      vec3 scan=gold*(.11*grid+.015+mark*.52);
      vec3 probe=mix(vec3(.51,.062,.024),gold+.43*ivory,smoothstep(.02,.48,d));
      float weight=rd.z>0.?1.:T;
      color+=weight*scan;
      color=mix(color,probe+iso*.32*ivory+grid*.11,min(.98,weight*(.17+.82*rho)*smoothstep(-.028,.034,d)));
      color+=weight*exp(-abs(d)*72.)*vec3(1.,.65,.27);
    }
  }
  return color;
}

// Compress the upper stops gently. Encode the history before quantization.
vec3 film(vec3 x){
  x*=exp2(exposure);
  vec3 v=x*(1.32*x+.159)/(x*(1.32*x+.95)+.224);
  return pow(max(v,vec3(0.)),vec3(.48));
}
void main(){
  vec2 uv=(2.*(gl_FragCoord.xy+subpixel)-resolution)/resolution.y;
  uv=mat2(cos(roll),sin(roll),-sin(roll),cos(roll))*uv;
  vec3 front=vec3(sin(angles.x),0.,cos(angles.x));
  vec3 right=vec3(front.z,0.,-front.x);
  vec3 up=UP*cos(angles.y)-front*sin(angles.y);
  vec3 rd=normalize(front*cos(angles.y)+UP*sin(angles.y)+tan(fov*.5)*(uv.x*right+uv.y*up));
  float jitter=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))+sequence);
  float mu=clamp(dot(rd,sun),-1.,1.);
  vec3 air;
  vec3 bg=skyLight(rd,mu,air);
  float transmittance=0.;
  vec3 color;
  float edgeX=gl_FragCoord.x-resolution.x*reveal;
  if(diagnostic>=5&&edgeX<0.){
    color=labBackground();
  }else if(diagnostic>0&&diagnostic<4&&edgeX<0.){
    color=inspectVolume(rd,jitter);
  }else{
    vec3 rad=integrate(rd,mu,jitter,bg,air,transmittance);
    vec2 edge=gl_FragCoord.xy/resolution-.5;
    color=film(rad*(1.-.47*dot(edge,edge)));
  }
  if(diagnostic>0&&reveal>0.&&reveal<1.&&abs(edgeX)<1.)color=vec3(1.);
  vec4 old=textureLod(history,gl_FragCoord.xy/resolution,0.);
  frag=mix(vec4(color,transmittance),old,blend)+vec4(vec3((jitter-.5)/255.),0.);
}
```

## `examples/index.html`

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cloud Lab · Sun gate</title>
<style>
  body { margin:0; background:#182031; color:white; font:14px system-ui }
  canvas { display:block; width:100vw; height:100dvh }
  button,output { position:fixed; bottom:24px; left:24px; padding:12px 20px; background:#141721bb; color:white; border:0; border-radius:32px; font:inherit }
  button { cursor:pointer }
</style>
<canvas aria-label="Fly through a golden cumulus"></canvas>
<output>Preparing the sky…</output>
<button hidden>Pause</button>
<script type="module">
  import {createCloudRenderer} from '../engine/index.mjs'
  import {Camera} from './camera.mjs'
  import {recipe} from './experiences.mjs'

  const canvas = document.querySelector('canvas')
  const status = document.querySelector('output')
  const toggle = document.querySelector('button')
  const state = recipe('passage')
  const rig = new Camera(state.cloud, innerWidth/innerHeight)
  rig.setMode('fly', 'passage')

  try {
    const engine = await createCloudRenderer(canvas)
    let last, time = 0, playing = !matchMedia('(prefers-reduced-motion: reduce)').matches
    function render() {
      rig.seek(time)
      engine.draw(state, rig.view, time, { quality: playing ? 0 : 2, accumulate: false })
    }
    function resize() {
      const scale = Math.min(devicePixelRatio, Math.sqrt(1e6 / (innerWidth*innerHeight)))
      canvas.width = Math.max(1, Math.round(innerWidth*scale))
      canvas.height = Math.max(1, Math.round(innerHeight*scale))
      rig.resize(innerWidth/innerHeight)
      render()
    }
    function tick(now) {
      if (playing) {
        time += Math.min(.1, (now - (last ?? now)) / 1000)
        render()
      }
      last = now
      requestAnimationFrame(tick)
    }
    function label() { toggle.textContent = playing ? 'Pause' : 'Fly' }
    toggle.onclick = () => { playing = !playing; label(); render() }
    addEventListener('resize', resize)
    resize()
    label()
    status.hidden = true
    toggle.hidden = false
    requestAnimationFrame(tick)
  } catch (error) {
    status.textContent = error.message
  }
</script>
</html>
```

## `examples/experiences.mjs`

```js
import {clouds,frame,orbit,scene} from '../engine/index.mjs';

export const experiences={
  passage:{name:'Sun gate',cloud:'cumulus',lighting:'gold',wind:1.6,lift:.6,lead:7.4},
  thermal:{name:'Updraft',cloud:'cumulonimbus',lighting:'dawn',wind:18,lift:1.85,shear:1.6,swirl:.75,pan:.31},
  vortex:{name:'Mesocyclone',cloud:'supercell',lighting:'storm',bearing:-55,elevation:15,exposure:.52,wind:10,lift:.42,swirl:1.85,shear:.7,pan:-.45},
  tide:{name:'Solar tide',cloud:'sea',lighting:'ember',wind:4.6,lift:1.36,shear:1.78,swirl:.19,lead:1.8,pace:2.85,phase:2},
  wave:{name:'Standing wave',cloud:'lenticular',lighting:'moon',wind:8,lift:1.7,swirl:.7,shear:.6,lead:2},
  vault:{name:'Cathedral',cloud:'mammatus',lighting:'gold',wind:2.5,lift:.85,swirl:1.3,shear:.5,lead:3.7}
};
export function recipe(id){
  const {name,pan,lead,phase,...state}=experiences[id];
  return scene({pace:1,...state});
}
export function panView(id,time,aspect){
  const {cloud,pan}=experiences[id];
  const home=frame(cloud,aspect),family=clouds[cloud];
  const phase=time*Math.PI/27;
  const dist=Math.hypot(...home.position.map((x,i)=>x-family.focus[i]));
  return orbit(family.focus,dist*(.97+.048*Math.cos(phase)),pan*Math.sin(phase),
    home.pitch+.063*Math.sin(phase),home.fov);
}
export const passes=[
  [5,'Ellipsoids','Seed geometry','dᵢ = rₘᵢₙ (1 − ‖(p − cᵢ) / rᵢ‖)','assembly','Lobe radius  /  km'],
  [1,'Distance','Smooth union','max(a,b) + h² / (4k)','slice','Field  /  X transect'],
  [6,'Voxels','Density samples','ρ = smoothstep(−.018, .181, d)','slice','Density  /  X transect'],
  [2,'Erosion','Volume section','d′ = d + ε · Δd','slice','Density  /  X transect'],
  [3,'Shadows','Sun transmittance','T = exp(−∫ σₜ ρ ds)','bearing','Transmission  /  sun ray'],
  [4,'Scattering','Scattering orders','Σ wᵢ exp(−kᵢ τ)','reveal','Transmission  /  sun ray'],
  [0,'Composite','Radiance','L = Σ Tᵢ αᵢ Lᵢ + Tₙ Lsky','scattering','Transmission  /  sun ray']
];
```

## `examples/camera.mjs`

```js
import {clouds,frame,direction,orbit} from '../engine/index.mjs';
import {rad} from '../engine/library.mjs';

export const clamp=(x,a,b)=>Math.min(b,Math.max(a,x));
import {experiences,panView} from './experiences.mjs';
const pi=Math.PI;
export function aim(camera,x,y,aspect){
  // Inverse of the view basis in trace.glsl. Coordinates run from 0 to 1.
  const {yaw,pitch,fov}=camera;
  const s=Math.tan(fov*rad/2);
  const u=(2*x-1)*aspect*s,v=(1-2*y)*s;
  const base=Math.cos(pitch)-v*Math.sin(pitch);
  const az=yaw+Math.atan2(u,base);
  const alt=Math.asin(clamp((Math.sin(pitch)+v*Math.cos(pitch))/Math.hypot(1,u,v),-1,1));
  return {bearing:Math.round(Math.atan2(Math.sin(az),Math.cos(az))/rad*10)/10,
    elevation:Math.round(clamp(alt/rad,-35,89)*10)/10};
}
export const duration=54;
export function flight(id,time,aspect){
  const {focus:[x,y,z],distance,pitch,fov}=clouds[id];
  const home=frame(id,aspect);
  const s=distance/9.27;
  const low=id==='mammatus',layer=id==='sea'||id==='stratocumulus';
  const lift=low?-.82:layer?.77:1;
  const under=low?-.87:layer?.4:0;
  const tilt=low?.3:layer?-.24:.08;
  // Camera keys specify position, unwrapped yaw, elevation and vertical FOV.
  // The route grazes the illuminated edge, enters a gap and orbits home.
  const keys=[
    [...home.position,0,pitch,fov],
    [x-.42*s,y-.42*s*lift,z-5.76*s,.14,pitch*.63,48],
    [x-.28*s,y+.51*s*lift,z-3.45*s,.38,tilt*.22,56],
    [x+.19*s,y+.03*s+under,z-1.26*s,.53,tilt,65],
    [x+.58*s,y+.31*s*lift,z+.34*s,-.48,tilt+.075,66],
    [x+2.05*s,y+.67*s*lift,z+1.67*s,-2.04,-.095*lift,61],
    [x+3.54*s,y+1.1*s*lift,z+4.7*s,-2.47,-.16*lift,54],
    [x+.81*s,y+1.8*s*lift,z+7.3*s,-3.01,-.29*lift,49],
    [x-4.8*s,y+2.84*s*lift,z+5.84*s,-3.83,-.39*lift,51],
    [x-7.94*s,y+2.55*s*lift,z+.07*s,-4.71,-.31*lift,47],
    [x-6.78*s,y+1.14*s*lift,z-4.85*s,-5.32,-.13*lift,45],
    [x-3.74*s,y-.3*s*lift,z-8*s,-5.84,pitch*.81,43]
  ];
  // Different formations have different clear corridors. Cross a tower at
  // its outer wall, look up under a shelf, skim the two horizontal decks.
  const routes={
    cumulonimbus:[
      [.8,5,-11,.12,.035],[1.72,5.38,-6,.19,.17],[2.34,5.1,-2.8,.48,.21],
      [2.66,5.6,.19,-.79,.18],[3.88,6.03,3.1,-2.13,.11]
    ],
    supercell:[
      [.2,1.06,-11.4,.06,.19],[1.5,.38,-7.36,.16,.24],[2.13,.58,-3.91,.37,.26],
      [2.82,1.1,-1.59,-.72,.22],[3.81,1.68,2.29,-2.16,.21]
    ],
    mammatus:[
      [-.55,-.75,-6.86,.2,.47],[-.12,.11,-4.61,.48,.38],[.4,.77,-2.94,.51,.32],
      [.68,.51,-1.16,-.29,.29],[1.85,.14,1.34,-1.92,.34],[2.59,-.12,3.5,-2.51,.38]
    ],
    lenticular:[
      [-.34,2.61,-7.6,.17,.04],[.32,2.08,-4.6,.24,.08],[.76,2.18,-1.95,.33,.045],
      [1.19,2.2,-.03,-.57,.015],[2.95,2.55,1.97,-2.08,.1]
    ],
    stratocumulus:[[.09,3.17,-5.35,.14,-.31],[.4,2.24,-3.76,.38,-.17]],
    sea:[[.19,3.22,-5.02,.17,-.17],[.29,2.69,-3.26,.21,-.11]]
  };
  routes[id]?.forEach((v,i)=>{keys[i+1]=[...v,keys[i+1][5]]});
  const k=((time%duration+duration)%duration)*keys.length/duration;
  const i=Math.floor(k),t=k-i;
  const at=(j,l)=>keys[(j+keys.length)%keys.length][l]-(l===3?2*pi*Math.floor(j/keys.length):0);
  const values=keys[i].map((b,l)=>{
    const a=at(i-1,l),c=at(i+1,l),d=at(i+2,l);
    return b+.5*t*(c-a+t*(2*a-5*b+4*c-d+t*(3*(b-c)+d-a)));
  });
  return {position:values.slice(0,3),yaw:values[3],pitch:values[4],fov:values[5]};
}

export class Camera {
  constructor(id,aspect){this.reset(id,aspect)}
  reset(id=this.id,aspect=this.aspect){
    this.id=id;
    this.route=null;
    this.elapsed=0;
    this.aspect=aspect;
    this.view=frame(id,aspect);
    this.target=clouds[id].focus;
    this.mode='orbit';
    this.guided=false;
    this.pristine=true;
  }
  resize(aspect){
    this.aspect=aspect;
    if(this.pristine)this.view=frame(this.id,aspect);
  }
  get radius(){return Math.hypot(...this.target.map((v,i)=>v-this.view.position[i]))}
  seek(seconds){
    this.elapsed=seconds;
    if(!this.guided)return;
    const path=experiences[this.route];
    this.view=path?.pan?panView(this.route,seconds,this.aspect):flight(this.id,seconds+(path?.lead||0),this.aspect);
  }
  setMode(mode,route=null){
    this.route=route;
    if(mode==='fly'){
      this.elapsed=0;
      this.guided=true;
      this.pristine=false;
      this.seek(0);
    }else{
      if(mode==='orbit')this.center();
      this.guided=false;
    }
    this.mode=mode;
  }
  center(){
    const [x,y,z]=this.target.map((v,i)=>v-this.view.position[i]);
    if(this.radius<.35){this.reset();return}
    this.view.yaw=Math.atan2(x,z);
    this.view.pitch=Math.atan2(y,Math.hypot(x,z));
  }
  rotate(dx,dy){
    const v=this.view;
    this.guided=false;
    this.pristine=false;
    const yaw=v.yaw+dx, pitch=clamp(v.pitch-dy,-1.553,1.553);
    if(this.mode==='orbit')this.view=orbit(this.target,this.radius,yaw,pitch,v.fov);
    else Object.assign(v,{yaw,pitch});
  }
  fly(forward,side=0,up=0){
    this.pristine=false;
    this.guided=false;
    const v=this.view;
    if(side||up||this.radius-forward<.32||this.mode!=='orbit')this.mode='fly';
    const f=direction(v.yaw,v.pitch);
    const r=[Math.cos(v.yaw),0,-Math.sin(v.yaw)];
    v.position=v.position.map((x,i)=>clamp(x+forward*f[i]+side*r[i]+(i===1?up:0),-47,47));
  }
  tick(dt,keys,playing){
    const diff=(p,n)=>Number(keys.has(p))-Number(keys.has(n));
    const f=diff('w','s'),r=diff('d','a'),u=diff('e','q');
    if(f||r||u){
      const step=dt*(keys.has('shift')?4:1.02)*clouds[this.id].distance/8.92;
      this.mode='fly';
      this.fly(f*step,r*step,u*step);
      return true;
    }
    if(this.guided&&playing){
      this.seek(this.elapsed+dt);
      return true;
    }
    return false;
  }
}
```

## `tests/engine.test.mjs`

```js
import test from 'node:test';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {readFileSync,readdirSync} from 'node:fs';
import {clouds,lighting,scene,frame,direction,orbit} from '../engine/index.mjs';
import {grid,buildForm} from '../engine/forms.mjs';
import {Camera,aim,flight,duration} from '../examples/camera.mjs';

const ids=Object.keys(clouds);
const lights=Object.keys(lighting);
const hash=data=>createHash('sha256').update(data).digest('hex');
const near=(a,b,tol=1e-6)=>assert.ok(Math.abs(a-b)<tol,a+' vs '+b);
test('Every family works with every lighting rig and preserves the seed',()=>{
  assert.equal(ids.length,8);
  assert.equal(lights.length,7);
  for(const cloud of ids)for(const light of lights){
    const s=scene({cloud,lighting:light,seed:4294967295});
    assert.equal(s.cloud,cloud);
    assert.equal(s.seed,4294967295);
    assert.equal(s.bearing,lighting[light].bearing);
    assert.equal(s.elevation,lighting[light].elevation);
    assert.equal(clouds[cloud].lighting,undefined);
    assert.equal(lighting[light].cloud,undefined);
  }
  assert.equal(scene({seed:0}).seed,0);
  assert.equal(scene({seed:-1}).seed,4294967295);
  assert.deepEqual(scene({cloud:'__proto__',lighting:'missing'}),scene());
});
test('Scaffolds are occupied, repeatable and different for each recipe and seed',()=>{
  const shapes=new Set();
  for(const cloud of ids){
    const {data,offset}=buildForm(cloud,18);
    assert.equal(data.length,grid.reduce((a,b)=>a*b));
    assert.ok(data.some(x=>x>150)&&data.includes(0));
    assert.deepEqual(offset,buildForm(cloud,18).offset);
    assert.equal(hash(data),hash(buildForm(cloud,18).data));
    shapes.add(hash(data));shapes.add(hash(buildForm(cloud,19).data));
  }
  assert.equal(shapes.size,16);
});
test('No interface or external packages are required by the renderer',()=>{
  const dir=new URL('../engine/',import.meta.url);
  for(const file of readdirSync(dir).filter(n=>n.endsWith('.mjs')&&n!=='noise.mjs')){
    const src=readFileSync(new URL(file,dir),'utf8');
    assert.doesNotMatch(src,/\b(document|window|localStorage|requestAnimationFrame)\b/);
    for(const [_,path] of src.matchAll(/from ['"]([^'"]+)['"]/g))assert.ok(path.startsWith('./'));
  }
});
test('Orbit and inverse screen projection agree at any aspect ratio',()=>{
  for(const aspect of [.52,1.6,2.35])for(const yaw of [-3.14,-.33,.5,2.9]){
    const cam=orbit([.2,2,-1],8.5,yaw,.13,49);
    const aimAt=aim(cam,.5,.5,aspect);
    near(aimAt.bearing,yaw*180/Math.PI,.051);
    near(aimAt.elevation,.13*180/Math.PI,.051);
    near(Math.hypot(...direction(yaw,.13)),1);
    const selected=aim(cam,.65,.31,aspect);
    const [x,y,z]=direction(selected.bearing*Math.PI/180,selected.elevation*Math.PI/180);
    const horiz=x*Math.sin(yaw)+z*Math.cos(yaw);
    const d=(horiz*Math.cos(cam.pitch)+y*Math.sin(cam.pitch))*Math.tan(cam.fov*Math.PI/360);
    near(.5+.5*(x*Math.cos(yaw)-z*Math.sin(yaw))/(aspect*d),.65,.003);
    near(.5-.5*(y*Math.cos(cam.pitch)-horiz*Math.sin(cam.pitch))/d,.31,.003);
  }
});
test('All camera routes loop without a jump and pass inside their volume',()=>{
  for(const id of ids)for(const aspect of [.52,16/9]){
    const start=frame(id,aspect);
    let closest=Infinity;
    for(let i=0;i<=duration*8;i++){
      const v=flight(id,i/8,aspect);
      assert.ok([...v.position,v.pitch,v.yaw,v.fov].every(Number.isFinite));
      closest=Math.min(closest,Math.hypot(...v.position.map((x,i)=>x-clouds[id].focus[i])));
    }
    const last=flight(id,duration-.00001,aspect);
    last.position.forEach((x,i)=>near(x,start.position[i],.001));
    near(Math.sin(last.yaw),Math.sin(start.yaw),.0001);
    assert.ok(closest<clouds[id].distance*.42,id);
  }
});
test('Guided flight hands over to independent first-person movement',()=>{
  const rig=new Camera('cumulus',16/9);
  const distance=rig.radius;
  rig.rotate(1.1,-.22);
  near(rig.radius,distance);
  rig.setMode('fly');rig.tick(12,new Set(),true);
  assert.ok(rig.guided);
  const start=rig.view.position;
  rig.tick(.12,new Set(['w','shift']),false);
  assert.notDeepEqual(start,rig.view.position);
  assert.ok(!rig.guided);
  rig.reset();near(rig.radius,distance);
});
test('Volume tile has four channels and a seamless 96-cube layout',()=>{
  const bytes=readFileSync(new URL('../engine/cells.dat',import.meta.url));
  assert.equal(bytes.length,4*96**3);
});

test('The inspector sees the primitives used to construct the volume',()=>{
  const first=buildForm('cumulus',18);
  assert.equal(first.lobes.length,225*7);
  assert.deepEqual(first.lobes,buildForm('cumulus',18).lobes);
  assert.notDeepEqual(first.lobes,buildForm('cumulus',19).lobes);
  for(let i=0;i<first.lobes.length;i+=7){
    const lobe=first.lobes.slice(i,i+7);
    assert.ok(lobe.every(Number.isFinite));
    assert.ok(lobe.slice(3).every(value=>value>0));
  }
});
```

## `tests/stability.mjs`

```js
// Reproduce the isolated backlit wisp at 16.65 seconds. The eye and
// field use the film path without roll, so the test works on both hosts.
// Bottom-left readback coordinates follow a single 16 x 13 px feature.
export function checkStability(renderer,canvas,{scene},flight){
  canvas.width=1920;canvas.height=1080;
  const gl=canvas.getContext('webgl2');
  const light=scene({lighting:'moon',exposure:.62,erosion:1.43});
  const track=[[1411,818],[1410,816],[1410,815],[1409,813],[1408,812],
    [1408,810],[1407,808],[1406,806],[1405,804],[1405,802]];
  const pixels=new Uint8Array(16*13*4);
  const values=track.map(([x,y],k)=>{
    const u=((994+k)/60-16.25)/2.25;
    const camera=flight('cumulus',4.33+7.52*u,16/9);
    camera.yaw-=.122;
    camera.pitch+=.065;
    renderer.still(light,camera,10+6*u,3);
    gl.readPixels(x,y,16,13,gl.RGBA,gl.UNSIGNED_BYTE,pixels);
    if(gl.getError()!==gl.NO_ERROR)throw Error('WebGL readback failed');
    let total=0;
    for(let i=0;i<pixels.length;i+=4)total+=.299*pixels[i]+.587*pixels[i+1]+.114*pixels[i+2];
    return Math.round(total/(16*13));
  });
  const jump=Math.max(...values.slice(1).map((v,i)=>Math.abs(v-values[i])));
  if(Math.min(...values)<115||Math.max(...values)>190||jump>12)
    throw Error('Unstable wisp · '+values.join(' '));
  return {values,jump};
}
```

## `tests/stability.html`

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<title>Cloud Lab · GPU stability check</title>
<style>
  body{background:#101620;color:#f5f8ff;font:16px system-ui;margin:5vw}
  canvas{width:min(100%,960px);display:block}
</style>
<h1>Cloud Lab · GPU stability</h1>
<p role="status">Tracking a backlit wisp for ten frames…</p>
<canvas></canvas>
<script type="module">
  import * as lib from '../engine/index.mjs';
  import {flight} from '../examples/camera.mjs';
  import {checkStability} from './stability.mjs';
  const status=document.querySelector('[role="status"]'),canvas=document.querySelector('canvas');
  let renderer;
  try{
    renderer=await lib.createCloudRenderer(canvas);
    const results=checkStability(renderer,canvas,lib,flight);
    status.textContent='Passed · Peak change '+results.jump+' / 255 · '+results.values.join(' ');
  }catch(e){
    status.textContent='Failed · '+e.message;
    throw e;
  }finally{renderer?.dispose()}
</script>
</html>
```
