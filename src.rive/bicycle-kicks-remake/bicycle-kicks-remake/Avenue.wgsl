struct Scene {
    camera: vec4<f32>,
    ball: vec4<f32>,
    play: vec4<f32>,
    poses: array<vec4<f32>,16>,
}
@group(0) @binding(0) var<uniform> frame: Scene;
@group(0) @binding(1) var day: texture_2d<f32>;
@group(0) @binding(2) var night: texture_2d<f32>;
@group(0) @binding(3) var linearSampler: sampler;

struct Output {
    @builtin(position) clip: vec4<f32>,
    @location(0) n: vec3<f32>,
    @location(1) pos: vec3<f32>,
    @location(2) @interpolate(flat) key: vec2<u32>,
    @location(3) tex: vec2<f32>,
}
fn twist(p:vec2<f32>,a:f32)->vec2<f32>{
    return vec2(p.x*cos(a)-p.y*sin(a),p.y*cos(a)+p.x*sin(a));
}
fn project(p:vec3<f32>)->vec4<f32>{
    let t=frame.play.x;
    let side=twist(p.xz,.45+.065*sin(t*.63));
    let depth=1.-side.y/7.5;
    return vec4(side.x*.21,.378*(p.y-1.65)+.145*depth,depth-.12,depth);
}
fn walk(q:vec3<f32>,joint:u32,phase:f32,w:f32,id:u32)->vec3<f32>{
    let step=cos(phase);
    let drop=.026+.056*step*step;
    let tossCycle=fract(frame.play.x*.56+.16);
    let release=exp(-100.*(tossCycle-.08)*(tossCycle-.08));
    let signSide=select(-1.,1.,(joint>=7u && joint<10u) || joint>=12u);
    var v=q.xy;
    if(joint>=4u && joint<=9u){
        let hip=vec2(0.,1.2)*w;
        let knee=vec2(0.,.66)*w;
        let cycle=fract(phase/6.2831853+select(0.,.5,signSide>0.));
        let swing=max(0.,cycle*2.-1.);
        let lift=sin(swing*3.14159);
        let dx=1.6*select(.25-cycle,.5*smoothstep(0.,1.,swing)-.25,cycle>.5);
        let dy=1.08-drop-.22*lift;
        let angle=acos(clamp(length(vec2(dx,dy))/1.08,.01,1.));
        let thigh=atan2(dx,dy)+angle;
        if(joint==6u || joint==9u){
            let ankle=vec2(0.,.12)*w;
            v=twist(v-ankle,2.*angle-thigh-.32*lift)+ankle;
        }
        if(joint!=4u && joint!=7u){
            v=twist(v-knee,-2.*angle)+knee;
        }
        v=twist(v-hip,thigh)+hip;
    }else if(joint>=10u){
        let elbow=vec2(0.,1.35)*w;
        let shoulder=vec2(0.,1.83)*w;
        let toss=id==1u && joint<12u;
        if(joint==11u || joint==13u){
            v=twist(v-elbow,select(.33,1.28,toss))+elbow;
        }
        var angle=-.18+.43*step*signSide;
        if(toss){angle=.45+.36*release;}
        if(id==2u && joint<12u){angle=.64;}
        v=twist(v-shoulder,angle)+shoulder;
    }else if(joint==3u && id==1u){
        let neck=vec2(0.,1.9)*w;
        v=twist(v-neck,.27*sin(tossCycle*3.14159))+neck;
    }
    v.y-=w*drop;
    let twistAmount=select(.085,.012,(joint>=4u && joint<=9u) || (joint>=10u && joint<12u && id>0u));
    let xz=twist(vec2(-v.x,-q.z),twistAmount*sin(phase));
    return vec3(xz.x,v.y,xz.y);
}
@vertex fn vs(@location(0) position:vec4<f32>,@location(1) norm:vec4<f32>,@location(2) data:vec4<f32>,@builtin(instance_index) instance:u32)->Output{
    let t=frame.play.x;
    let kind=u32(norm.w);
    let id=instance%3u;
    var p=position.xyz;
    var n=norm.xyz;
    var o:Output;
    o.key=vec2(kind,id);
    o.tex=data.zw;
    o.pos=p;
    o.n=n;
    if(kind==100u){
        o.clip=vec4(p.xy,.9998,1.);
        return o;
    }
    if(kind>=110u){
        p.x-=frame.camera.x;
        p.z+=16.;
        if(kind==143u || kind==134u){p.x+=sin(t+p.z)*.036*p.y;}
        o.tex=data.xy;
    }else if(kind==101u){
        let cycle=fract(t*.56+.16);
        p=vec3(-.73-.12*sin(cycle*3.14159),1.84+cycle*(1.-cycle)*5.,.38)+p*.22;
        let rot=twist(n.xy,t*4.);
        o.tex=rot;
    }else{
        let phase=t*6.2831853+f32(id)*2.1;
        let kit=kind>=32u && kind<=39u;
        let bike=kind>=40u && kind<=47u;
        let hair=kind==7u || kind==18u || (kind>=21u && kind<32u) || kind>=49u;
        let show=(id==0u && kind==49u) || (id==1u && kind==23u) || (id==2u && (kind==50u || kind==51u));
        if(instance>=6u || (hair && !show) || (bike && id!=2u)){
            o.clip=vec4(2.,2.,2.,1.);
            return o;
        }
        if(bike){
            if(position.w>.5){
                let hub=vec2(select(-.47,.47,position.w>1.5),.297);
                p=vec3(hub+twist(p.xy-hub,t*3.932),p.z);
            }
            p=p*1.37+vec3(2.05,.02,.85);
        }else{
            let j=u32(position.w);
            let k=u32(data.y);
            p=mix(walk(p,j,phase,1.,id),walk(p,k,phase,1.,id),data.x);
            n=mix(walk(n,j,phase,0.,id),walk(n,k,phase,0.,id),data.x);
            if(kit){p.y+=.033*sin(phase*2.);}
            let shift=array<vec3<f32>,3>(vec3(-2.15,0.,-.16),vec3(0.,0.,.08),vec3(2.1,0.,-.06));
            p+=shift[id];
        }
        if(instance>=3u){
            p=vec3(p.x+p.y*.57,.007,p.z+p.y*.27);
            o.key.x=105u;
        }
    }
    o.clip=project(p);
    o.pos=p;
    o.n=n;
    return o;
}
fn hash(q:vec2<f32>)->f32{
    let v=fract(q*.139);
    return fract(31.24*v.x*v.y*(v.x+v.y));
}
@fragment fn fs(v:Output)->@location(0) vec4<f32>{
    let k=v.key.x;
    let id=v.key.y;
    let t=frame.play.x;
    let dark=frame.camera.w;
    let coord=v.clip.xy/vec2(1280.,720.);
    let farUV=vec2(.31+coord.x*.5+frame.camera.x*.009,coord.y*.94);
    let bg=mix(textureSampleLevel(day,linearSampler,farUV,0.).rgb,textureSampleLevel(night,linearSampler,farUV,0.).rgb,dark);
    let deriv=cross(dpdx(v.pos),dpdy(v.pos));
    let sun=normalize(vec3(-.7,.88,.25));
    var color=bg;
    if(k==100u){
        let cameraZ=7.5*(1.-.624/max(.01,coord.y*2.-.855));
        let cameraX=(coord.x*2.-1.)*(1.-cameraZ/7.5)/.21;
        let ground=twist(vec2(cameraX,cameraZ),-.45-.065*sin(t*.63));
        let street=ground+vec2(frame.camera.x,0.);
        let grit=hash(floor(street*28.));
        let mottled=.08*sin(street.x*2.+street.y)+.038*sin(street.x*5.-street.y*4.)+.022*grit;
        let sunPatch=smoothstep(-.05,.04,mottled);
        let verge=smoothstep(1.21,1.46,abs(ground.y)+grit*.15);
        let path=mix(vec3(.8,.63,.48),vec3(.31,.48,.135),verge);
        let groundLight=mix(vec3(.59,.62,.7),vec3(1.23,1.15,.94),sunPatch)+.084*grit;
        let land=path*groundLight*mix(vec3(1.),vec3(.27,.4,.58),dark);
        color=mix(bg,land,smoothstep(.48,.61,coord.y));
    }else if(k>=110u){
        let normal=normalize(deriv+vec3(.00000001));
        let diffuse=abs(dot(sun,normal));
        let detail=hash(floor(v.pos.xy*34.+v.pos.zz*16.));
        var tint=v.n;
        if(k==146u){tint=select(vec3(.84,.16,.11),vec3(1.,.9,.68),fract(v.pos.x*.86)<.49);}
        if(k==143u){tint*=vec3(.95,1.18,.91);}
        let ambient=mix(vec3(.63,.66,.78),vec3(1.4,1.17,.85),diffuse);
        color=tint*ambient*(.93+.12*detail);
        color=mix(color,color*vec3(.3,.4,.67),dark);
        if(k==131u){color+=dark*vec3(.99,.55,.16);}
        color=mix(color,bg,.13+.55*smoothstep(8.,31.,-v.pos.z));
    }else if(k==105u){
        color=mix(vec3(.34,.28,.25),vec3(.08,.09,.15),dark);
    }else{
        let n=normalize(v.n);
        let tone=dot(n,sun);
        let kit=array<vec3<f32>,3>(vec3(.92,.24,.09),vec3(.97,.88,.59),vec3(1.,.62,.1));
        let bags=array<vec3<f32>,3>(vec3(.03,.68,.54),vec3(.87,.11,.17),vec3(.3,.34,.88));
        color=select(vec3(.97,.6,.35),vec3(.62,.31,.19),id==0u);
        if(k==1u){color=kit[id];}
        if(k==2u){color=select(vec3(.08,.16,.27),vec3(.78,.65,.4),id==0u);}
        if(k==3u || k==6u || k==16u){color=vec3(.96,.92,.8);}
        if(k==4u || k==10u || k==15u){color=vec3(.16,.11,.18);}
        if(k==7u || k==18u || k>=21u){color=select(vec3(.12,.063,.07),vec3(.56,.195,.064),id==0u);}
        if(k>=32u && k<=39u){
            color=bags[id];
            if(k==33u || k==39u){color*=.68;}
            if(k==34u || k==38u){color=vec3(.98,.79,.41);}
        }
        if(k>=40u && k<48u){
            color=vec3(.09,.075,.11);
            if(k==42u || k==43u){color=vec3(.84,.82,.76);}
            if(k==40u || k==44u){color=vec3(1.,.25,.04);}
        }
        if(k==101u){
            let q=abs(vec3(v.tex,n.z));
            color=select(vec3(.95,.94,.91),vec3(.04,.05,.09),max(max(q.x+.618*q.y,q.y+.618*q.z),q.z+.618*q.x)>1.105);
        }
        color*=.57+.31*smoothstep(-.08,.07,tone)+.31*smoothstep(.42,.47,tone);
        color=color*mix(vec3(1.),vec3(.7,.76,1.),dark)+pow(1.-abs(n.z),3.)*max(0.,tone)*vec3(.59,.4,.16);
    }
    let vignette=1.-.4*dot(coord-.5,coord-.5);
    return vec4(color*vignette*(1.-.82*smoothstep(.72,.98,coord.y)),1.);
}
