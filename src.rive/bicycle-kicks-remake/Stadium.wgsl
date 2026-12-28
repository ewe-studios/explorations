// Each instance uses two rows. The second set of eight instances casts shadows.
struct MatchFrame {
    camera: vec4<f32>,
    ball: vec4<f32>,
    play: vec4<f32>,
    player: array<vec4<f32>,8>,
    motion: array<vec4<f32>,8>,
}
@group(0) @binding(0) var<uniform> frame: MatchFrame;
@group(0) @binding(1) var daylight: texture_2d<f32>;
@group(0) @binding(2) var floodlit: texture_2d<f32>;
@group(0) @binding(3) var linearSampler: sampler;

struct Vertex {
    @builtin(position) clip: vec4<f32>,
    @location(0) normal: vec3<f32>,
    @location(1) local: vec3<f32>,
    @location(2) @interpolate(flat) item: vec2<u32>,
}
fn rotate(v:vec2<f32>, a:f32) -> vec2<f32> {
    return vec2(v.x*cos(a)-v.y*sin(a),v.x*sin(a)+v.y*cos(a));
}
fn project(p:vec3<f32>) -> vec4<f32> {
    let cam=frame.camera;
    let z=p.z-cam.y;
    let w=1.-z/38.;
    return vec4((p.x-cam.x)*60.*cam.z/640.,(p.y*60.-z*19.)*cam.z/360.-55.*w/360.,w-.08,w);
}
// Transform the rest pose about the hip, knee, shoulder and elbow pivots.
// A normal has no translation. Both sides of a joint use the same bend.
fn articulate(q:vec3<f32>,bone:u32,state:vec4<f32>,action:vec4<f32>,point:f32)->vec3<f32>{
    var p=q.xy;
    var lateral=q.z;
    let side=select(-1.,1.,(bone>=7u && bone<10u) || bone>=12u);
    let cycle=fract(state.w/6.2831853+select(0.,.5,side>0.));
    let phase=state.w;
    let kick=action.x;
    let bike=smoothstep(.13,.96,kick)*(1.-smoothstep(1.06,1.85,kick));
    let crouch=sin(3.14159*clamp(kick/.4,0.,1.))+sin(3.14159*clamp((kick-1.48)/.52,0.,1.));
    let cheer=action.y;
    let stride=action.z*(1.-bike)*(1.-cheer);
    let shot=action.w;
    let bounce=.5+.5*cos(phase*2.-2.13);
    let rise=-(.115+.058*bounce)*stride+.012*sin(frame.play.x*3.+state.x)*(1.-stride);
    let root=rise+.72*bike+.88*cheer*cheer-.19*crouch;
    var twist=.0;
    if (bone>=4u && bone<=9u) {
        // During stance the ankle moves backwards by the distance the pelvis travels.
        let swing=clamp((cycle-.34)/.66,0.,1.);
        let lift=sin(3.14159*swing);
        let reach=select(.5-cycle/.34,smoothstep(.12,.93,swing)-.5,cycle>.34);
        let footX=mix(side*.115,1.10*reach,stride);
        let footY=1.08+min(0.,root)-.53*lift*stride;
        let kneeAngle=acos(clamp(length(vec2(footX,footY))/1.08,.05,1.));
        let base=atan2(footX,footY)+kneeAngle;
        let scissor=select(-.83,1.12,side>0.)*smoothstep(.5,1.,kick);
        let forward=mix(base,.38+scissor,bike)+select(-.11,1.23,side>0.)*shot+side*.35*cheer;
        let bend=mix(-2.*kneeAngle,-.65+side*.54,bike);
        if(bone==6u || bone==9u){
            let ankle=vec2(0.,.12)*point;
            p=rotate(p-ankle,(-base+2.*kneeAngle-.49*lift*stride)*(1.-bike))+ankle;
        }
        if (bone==5u || bone==6u || bone==8u || bone==9u) {
            let knee=vec2(0.,.66)*point;
            p=rotate(p-knee,bend)+knee;
        }
        let hip=vec2(0.,1.2)*point;
        p=rotate(p-hip,forward)+hip;
    } else {
        let pump=side*cos(phase+.35)*stride;
        twist=.19*sin(phase+.4)*stride+.21*shot;
        if(bone==3u){twist*=.36;}
        if (bone>=10u) {
            let shoulder=vec2(0.,1.79)*point;
            let elbow=vec2(0.,1.42)*point;
            let bend=.27+1.02*stride-.2*pump+.5*bike+.36*cheer;
            if (bone==11u || bone==13u) {p=rotate(p-elbow,bend)+elbow;}
            p=rotate(p-shoulder,-.18-.51*stride+.88*pump+side*(.85*bike-.58*shot))+shoulder;
            let socket=vec2(1.79,.305*side)*point;
            let raised=rotate(vec2(p.y,lateral)-socket,-side*2.51*cheer)+socket;
            p.y=raised.x;
            lateral=raised.y;
        }
        let waist=vec2(0.,1.16)*point;
        p=rotate(p-waist,-.045-.22*stride-.36*crouch+.21*shot)+waist;
    }
    let pivot=vec2(0.,1.23)*point;
    p=rotate(p-pivot,1.37*bike)+pivot;
    p.y+=point*root;
    let turn=state.z+twist+.035*sin(frame.play.x*1.4+state.x);
    let dir=rotate(vec2(p.x,lateral),turn);
    return vec3(dir.x,p.y,dir.y);
}

@vertex fn vs(@location(0) pos:vec4<f32>,@location(1) norm:vec4<f32>,@location(2) info:vec4<f32>,@builtin(instance_index) instance:u32)->Vertex {
    let tag=u32(norm.w);
    let id=instance%8u;
    var p=pos.xyz;
    var n=norm.xyz;
    var out:Vertex;
    out.local=p;
    out.item=vec2(tag,id);
    if(tag==100u){
        out.clip=vec4(p.xy,.9999,1.);
        out.normal=n;
        return out;
    }
    if(tag<100u){
        let player=frame.player[id];
        let motion=frame.motion[id];
        let hair=tag==7u || tag==18u || tag>=21u;
        let style=array<u32,8>(18u,21u,49u,23u,24u,25u,29u,50u);
        let useHair=tag==style[id] || (id==6u && (tag==30u || tag==31u)) || (id==7u && tag==51u) || (id==4u && tag==26u);
        if(hair && !useHair){
            out.clip=vec4(2.,2.,2.,1.);
            out.normal=n;
            return out;
        }
        let a=u32(pos.w);
        let b=u32(info.y);
        p=mix(articulate(p,a,player,motion,1.),articulate(p,b,player,motion,1.),info.x);
        n=mix(articulate(n,a,player,motion,0.),articulate(n,b,player,motion,0.),info.x);
        p=p*.87+vec3(player.x,0.,player.y);
        if(instance>=8u){
            out.local=p-vec3(player.x,0.,player.y);
            p=vec3(p.x+p.y*.82,.008,p.z+p.y*.31);
            out.item.x=105u;
        }
    }else if(tag==101u){
        p=frame.ball.xyz+p*.217;
        let rolled=rotate(n.xy,frame.ball.x*2.9);
        out.local=vec3(rolled,n.z);
    }else if(tag==103u && frame.play.z>0. && p.x*frame.ball.x>0.){
        let d=distance(p.yz,frame.ball.yz);
        let t=2.5-frame.play.z;
        let border=smoothstep(0.,.52,min(3.-abs(p.z),min(p.y,2.5-p.y)));
        p.x+=sign(p.x)*border*exp(-d*d*.67-t*2.4)*(.91+.38*sin(20.*t-d*5.));
    }else if(tag==104u){
        p.x+=sin(frame.play.x*2.+p.x)*p.y*.27;
    }
    out.normal=n;
    out.clip=project(p);
    return out;
}

fn noise(p:vec2<f32>)->f32{
    let a=fract(vec3(p.xyx)*vec3(.1031,.103,.0973));
    let b=a+dot(a,a.yzx+33.33);
    return fract((b.x+b.y)*b.z);
}
fn turf(p:vec2<f32>)->vec3<f32>{
    let dark=frame.camera.w;
    let clump=noise(floor(p*vec2(7.,12.)));
    let blade=noise(floor(p*vec2(39.,25.)));
    let fringe=sin(p.x*.81)+cos(p.y*1.53)+sin(p.x*2.36+p.y)+clump;
    let shade=smoothstep(.3,1.85,fringe*.6+p.y*.36-.94)+.6*smoothstep(7.,12.,-p.y);
    let base=mix(vec3(.56,.77,.22),vec3(.105,.31,.17),min(1.,shade));
    let night=mix(vec3(.10,.35,.29),vec3(.026,.113,.16),min(1.,shade));
    var col=mix(base,night,dark)*(.85+.125*blade+.12*clump+.05*cos(p.x*2.2));
    let q=abs(p);
    let touch=min(max(abs(q.x-16.),q.y-9.),max(abs(q.y-9.),q.x-16.));
    let box=min(max(abs(q.x-11.),q.y-5.),max(abs(q.y-5.),abs(q.x-13.5)-2.5));
    let chalk=min(min(touch,box),min(max(q.x,q.y-9.),abs(length(p)-3.)));
    col=mix(col,vec3(.99,.99,.81),(.68-.24*dark)*(1.-smoothstep(.027,.081,chalk)));
    let ring=length(p-frame.player[u32(frame.play.y)].xy);
    col=mix(col,vec3(1.,.88,.09),1.-smoothstep(.026,.065,abs(ring-.54)));
    col*=.55+.45*smoothstep(.08,.45,distance(p,frame.ball.xz));
    return col;
}
@fragment fn fs(v:Vertex)->@location(0) vec4<f32>{
    let tag=v.item.x;
    let id=v.item.y;
    let cam=frame.camera;
    let dark=cam.w;
    let pixel=v.clip.xy;
    if(tag==100u){
        let row=(pixel.y-415.)/cam.z;
        let z=row/max(1.,19.+row/38.);
        let ground=vec2(cam.x+(pixel.x-640.)*(1.-z/38.)/(60.*cam.z),cam.y+z);
        let horizon=415.-(11.+cam.y)*19.*cam.z/(1.+(11.+cam.y)/38.);
        // Keep the painted figures behind the touchline as the camera closes in.
        let distantZoom=1.+.34*(cam.z-1.);
        let u=.5+(pixel.x-640.)/(1224.*distantZoom)+cam.x*.006;
        let uv=vec2(1.-abs(1.-abs(u)),.885+(pixel.y-horizon)/(408.*distantZoom));
        let day=textureSampleLevel(daylight,linearSampler,uv,0.).rgb;
        let night=textureSampleLevel(floodlit,linearSampler,uv,0.).rgb;
        var scene=mix(day,night,dark);
        if(frame.play.z>0.){
            var glow=vec3(0.);
            for(var i=0;i<8;i++){
                let angle=f32(i)*.785398;
                let tap=uv+vec2(cos(angle),sin(angle))*.006;
                glow+=mix(textureSampleLevel(daylight,linearSampler,tap,0.).rgb,textureSampleLevel(floodlit,linearSampler,tap,0.).rgb,dark);
            }
            scene=mix(scene,glow*.125,.87);
        }
        return vec4(mix(scene,turf(ground),smoothstep(horizon-7.,horizon+12.,pixel.y)),1.);
    }
    if(tag==104u){return vec4(turf(v.local.xz)*(1.+v.local.y*1.6),1.);}
    if(tag==105u){return vec4(turf(v.local.xz+frame.player[id].xy)*vec3(.46,.58,.69),1.);}
    let n=normalize(v.normal);
    let lit=dot(n,normalize(vec3(-.69,.74,.37)));
    let team=select(vec3(.95,.15,.11),vec3(.025,.71,.65),id<4u);
    var base=mix(vec3(.48,.21,.105),vec3(1.,.71,.46),fract(.39*f32(id)+.45));
    if(tag==1u){base=team;}
    if(tag==2u || tag==4u || tag==10u){base=vec3(.1,.145,.24);}
    if(tag==3u || tag==6u || tag==15u || tag==16u || tag>=102u){base=vec3(.98,.97,.88);}
    if(tag==7u || tag==18u || (tag>=21u && tag<100u)){
        base=select(vec3(.14,.07,.085),vec3(.44,.19,.09),id==1u || id==7u);
        if(id==6u){base=vec3(.98,.71,.25);}
    }
    if(tag==17u && v.local.x>.07){
        let eye=length((vec2(v.local.y,abs(v.local.z))-vec2(2.326,.072))*vec2(.76,1.));
        if(eye<.022){base=vec3(.07,.035,.06);}
    }
    if(tag==101u){
        let q=abs(normalize(v.local));
        let spot=max(max(q.x+.618*q.y,q.y+.618*q.z),q.z+.618*q.x);
        base=select(vec3(1.,.986,.93),vec3(.054,.066,.115),spot>1.106);
    }
    let shade=.62+.28*smoothstep(-.07,.04,lit)+.22*smoothstep(.48,.6,lit);
    let rim=pow(1.-abs(n.z),3.)*max(0.,lit);
    let color=base*shade*mix(vec3(1.,.995,.94),vec3(.68,.76,1.),dark)+rim*vec3(.42,.31,.14);
    return vec4(color,1.);
}
