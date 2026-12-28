local M = {}
local abs, clamp, sqrt = math.abs, math.clamp, math.sqrt
local function length(x:number,z:number):number
    return sqrt(x*x+z*z)
end

function M.reset(g:any, side:number)
    g.players={}
    for i=1,8 do
        local d=if i<=4 then 1 else -1
        local role=(i-1)%4
        local x=({-14.6,-4.8,-4.8,if d==side then -0.6 else -5.3})[role+1]*d
        local z=({0,-5,5,0})[role+1]*d
        g.players[i]={x=x,z=z,d=d,role=role,run=0,face=if d==1 then .22 else math.pi-.22,
            ux=d,uz=0,moving=false,id=i,prevX=x,prevZ=z,stride=0,recovery=0,shot=0}
    end
    g.owner=if side==1 then 4 else 8
    g.active=4
    g.x,g.z,g.h=0,0,0.22
    g.targetX,g.targetZ=g.players[4].x,0
    g.lock,g.goal,g.wind,g.flight,g.flash=if side==1 then 1.28 else .53,0,0,0,0
    g.last,g.receiver,g.power=g.owner,0,false
    g.mark,g.warn,g.recover,g.react,g.pressTime=8,0,0,0,0
    g.readX,g.readZ,g.charging,g.charge=0,0,false,0
    g.keys,g.burst,g.cool,g.lob,g.lead=g.keys or {},0,0,false,false
end

function M.new():any
    local g:any={time=90,clock=0,red=0,blue=0,playing=false,dark=0,night=false,
        cam=0,depth=0,zoom=1,drag=false,burstX=0,burstZ=0,air=0,foot=0,
        sound=function(_name:string,_gain:number) end}
    M.reset(g,1)
    return g
end

local function take(g:any,i:number)
    if g.receiver==i and g.owner==0 then g.sound('trap',.6)
    elseif g.players[i].role==0 then g.sound('save',.72)
    else g.sound('steal',.65) end
    g.owner=i
    g.lock=if i<=4 then 1.08 else .36
    g.warn,g.recover,g.react,g.charge,g.charging=0,0,0,0,false
    g.flight=0
    g.power=false
    g.lead,g.lob=false,false
    if i<=4 then
        g.active=i
        g.targetX,g.targetZ=g.players[i].x,g.players[i].z
    end
end

local function kick(g:any,to:number,power:boolean)
    local p=g.players[g.owner]
    local x,z=16.1*p.d,if p.z>=0 then -2.05 else 2.05
    if to>0 then
        x,z=g.players[to].x,g.players[to].z
        if g.lead then x=clamp(x+3*p.d,-14,14) end
    end
    g.sx,g.sz,g.sh=g.x,g.z,g.h
    g.dx,g.dz=x-g.x,z-g.z
    p.aim=math.atan2(g.dz,g.dx)
    if power then p.recovery=.56 else p.shot=.34 end
    g.sound(if power or g.charge>.85 then 'perfect' else 'kick',if to>0 then .56 else .83)
    g.duration=math.max(.12,length(g.dx,g.dz)/(if to>0 then 26 elseif power then 38 else 21+g.charge*14))
    if g.lob or g.lead then g.duration=math.max(.52,g.duration) end
    g.flight,g.receiver,g.last,g.owner,g.power=g.duration,to,g.owner,0,power
    g.charge,g.charging,g.warn=0,false,0
    g.flash,g.burstX,g.burstZ=if power then .58 else .27,g.x,g.z
end

function M.menu(g:any)
    g.intro,g.practice,g.playing,g.clock,g.keys,g.drag,g.looped=true,false,false,0,{},false,false
end

local function start(g:any,practice:boolean)
    g.sound('select',.72)
    g.intro,g.practice,g.playing=false,practice,false
    g.time,g.red,g.blue,g.clock,g.cam,g.depth,g.zoom=90,0,0,0,0,0,1
    M.reset(g,1)
end

function M.press(g:any,x:number,y:number)
    if x>1100 and y<90 then g.night=not g.night; g.sound('select',.45); return end
    if g.intro then
        if y>=600 and y<=684 and abs(x-640)<310 then start(g,x>=640) end
        return
    end
    if x<180 and y>640 then M.menu(g); return end
    if g.time<=0 and g.goal<=0 then
        g.time,g.red,g.blue,g.playing=90,0,0,false
        M.reset(g,1)
        return
    end
    if g.goal>0 or g.wind>0 then return end
    g.playing=true
    if y>=608 and x>=813 then
        if g.owner>0 and g.owner<=4 then
            if x<959 then
                local best,score=2,-1000
                for i=2,4 do
                    local p=g.players[i]
                    if i~=g.owner then
                        local value=p.x-.15*length(p.x-g.x,p.z-g.z)
                        if value>score then best,score=i,value end
                    end
                end
                kick(g,best,false)
            elseif x<1105 then kick(g,0,false)
            else
                g.wind=.7
                g.sound('bounce',.58)
                local p=g.players[g.owner]
                p.aim=math.atan2((if p.z>=0 then -2.05 else 2.05)-p.z,16.1-p.x)
            end
        elseif g.owner>4 then
            local p=g.players[g.active]
            if length(p.x-g.x,p.z-g.z)<2.3 and g.lock<=0 then take(g,g.active)
            else g.pressTime=1.35 end
        end
        return
    end
    local v=(y-415)/g.zoom
    local z=v/math.max(1,19+v/38)
    g.targetZ=clamp(z+g.depth,-8.7,8.7)
    g.targetX=clamp(g.cam+(x-640)*(1-z/38)/(60*g.zoom),-15.4,15.4)
end

local function axis(g:any)
    return (if g.keys[262] then 1 else 0)-(if g.keys[263] then 1 else 0),
        (if g.keys[264] then 1 else 0)-(if g.keys[265] then 1 else 0)
end

local function move(p:any,x:number,z:number,speed:number,dt:number)
    local r=length(x-p.x,z-p.z)
    p.moving=r>.045 and speed>0
    if p.moving then
        local step=math.min(r,speed*dt)
        p.ux,p.uz=(x-p.x)/r,(z-p.z)/r
        p.x=clamp(p.x+p.ux*step,-15.4,15.4)
        p.z=clamp(p.z+p.uz*step,-8.7,8.7)
    end
end

local function nearestToBall(g:any,first:number):number
    local best,dist=first,100
    for i=first,first+2 do
        local p=g.players[i]
        local r=length(g.x-p.x,g.z-p.z)
        if r<dist then best,dist=i,r end
    end
    return best
end

local function drive(g:any,p:any,dt:number)
    local x,z=g.targetX,g.targetZ
    local speed=if g.owner>4 then 6.7 else 5.9
    local dx,dz=axis(g)
    if g.owner>4 and (g.keys[83] or g.pressTime>0) then
        x,z=g.x,g.z
    elseif dx~=0 or dz~=0 then
        x,z=p.x+dx,p.z+dz
    end
    if g.burst>0 then speed=10.6 end
    if g.charging then speed*=.68 end
    move(p,x,z,speed,dt)
end

-- One opponent reads a delayed ball position. The others cover passing lanes.
local function defend(g:any,dt:number)
    g.react-=dt
    if g.react<=0 and g.warn<=0 then
        g.react=.29
        g.mark=nearestToBall(g,6)
        g.readX,g.readZ=g.x,g.z
    end
    local p=g.players[g.mark]
    if g.warn>0 then
        g.warn=math.max(0,g.warn-dt)
        move(p,g.readX,g.readZ,if g.warn>.1 then .4 else 6,dt)
        if g.warn==0 then
            g.recover=.94
            if g.burst<=0 and g.lock<=0 and length(g.x-p.x,g.z-p.z)<1.22 then
                take(g,g.mark)
            end
        end
    elseif g.recover>0 then
        move(p,p.x,p.z,0,dt)
    elseif g.lock<=.54 and length(p.x-g.x,p.z-g.z)<1.9 then
        g.warn=.34
        g.readX,g.readZ=g.x,g.z
    elseif g.lock>.55 then
        move(p,p.x,p.z,0,dt)
    else
        move(p,g.readX,g.readZ,3.65,dt)
    end
end

local function control(g:any,dt:number)
    local ours=g.owner>0 and g.owner<=4
    if g.owner>0 then drive(g,g.players[g.active],dt) end
    if ours and not g.practice then
        defend(g,dt)
        if g.owner>4 then return end
    end
    for i=1,8 do
        local p=g.players[i]
        if g.practice and i>4 then
            move(p,11-(i-5)*3,-8.7,5,dt)
        elseif g.owner==0 and i==g.receiver then
            move(p,g.sx+g.dx,g.sz+g.dz,8,dt)
        elseif i==g.active or (ours and i==g.mark) then
            -- The user and the committed defender already moved.
        elseif p.role==0 then
            move(p,-14.65*p.d,clamp(g.z*.5,-2,2),if g.power then .6 else 3.4,dt)
        elseif i==g.owner then
            local lane=if g.blue%2==0 then 3.2 else -3.2
            move(p,if p.x> -5 then -6 else -14,if p.x> -5 then lane else 0,3.85,dt)
        else
            local forward=if p.d==(if ours then 1 else -1) then 4.8 else -4.6
            local lane=({0,-5.7,5.7,0})[p.role+1]
            local x=clamp(g.x*.63+forward*p.d,-12,12)
            local z=lane+g.z*.16
            if ours and p.d==1 and abs(z-g.z)<1.8 then z=if g.z>0 then -3.8 else 3.8 end
            move(p,x,z,if p.d==1 then 4.4 else 2.75,dt)
        end
    end
    if g.owner==0 then return end
    local p=g.players[g.owner]
    -- Keep touches on the leading foot. When stationary, tuck away from pressure.
    local dx,dz=p.ux,p.uz
    local reach=.46+.21*(1-math.cos(p.run*1.55))
    if not p.moving then
        reach=.39
        if ours and not g.practice then
            local defender=g.players[g.mark]
            local dist=length(p.x-defender.x,p.z-defender.z)
            if dist<2.4 and dist>.01 then
                dx,dz=(p.x-defender.x)/dist,(p.z-defender.z)/dist
            end
        end
    end
    local alpha=math.min(1,dt*19)
    g.x+=alpha*(clamp(p.x+reach*dx,-15.94,15.94)-g.x)
    g.z+=alpha*(clamp(p.z+reach*dz,-8.94,8.94)-g.z)
    g.h=.22+.052*abs(math.sin(p.run*1.55))*p.stride
    if not ours and g.lock<=0 then
        local hero=g.players[g.active]
        local pressing=g.keys[83] or g.pressTime>0
        if length(hero.x-g.x,hero.z-g.z)<(if pressing then 1.72 else 1.04) then
            take(g,g.active)
        elseif p.role==0 then kick(g,8,false)
        elseif p.x< -7 then kick(g,0,false) end
    end
end

function M.key(g:any,k:number,down:boolean)
    if down and k==256 then M.menu(g); return end
    if g.intro then
        if down then
            if k==263 or k==262 then g.practice=k==262; g.sound('select',.42)
            elseif k==78 then M.press(g,1200,42)
            elseif k==257 or k==32 then start(g,g.practice) end
        end
        return
    end
    if k==83 then
        g.keys[k]=down
        if g.owner>4 then
            if down then g.playing=true end
            return
        end
    end
    if k==68 and not down and g.charging then
        M.press(g,1030,660)
        return
    end
    if k>=262 and k<=265 then
        g.keys[k]=down
        g.playing=true
        local p=g.players[g.active]
        g.targetX,g.targetZ=p.x,p.z
    elseif down then
        if k==78 then M.press(g,1200,42)
        elseif k==257 then M.press(g,640,415)
        elseif k==32 and g.cool<=0 then
            g.sound('dash',.8)
            g.burst,g.cool=.43,1.65
        elseif k==67 and g.owner>4 then
            g.active=nearestToBall(g,2)
            g.targetX,g.targetZ=g.players[g.active].x,g.players[g.active].z
        elseif k==68 and g.owner>0 and g.owner<=4 and g.wind<=0 then
            g.playing,g.charging,g.charge=true,true,0
        elseif k==66 then M.press(g,1180,660)
        elseif k==83 or k==87 or k==65 then
            if g.owner>0 and g.owner<=4 and g.wind<=0 then
                g.lead,g.lob=k==87,k==65
            end
            M.press(g,880,660)
        end
    end
end

local function step(g:any,dt:number)
    g.clock+=dt
    g.dark+=((if g.night then 1 else 0)-g.dark)*dt*5
    g.air-=dt
    if g.air<=0 then g.sound('parkAir',.72); g.air=5.6 end
    if g.intro then
        local function crossed(rate:number,offset:number):boolean
            return math.floor(g.clock*rate+offset)>math.floor((g.clock-dt)*rate+offset)
        end
        if crossed(2,0) then
            g.foot=g.foot%3+1
            g.sound(({'street','street2','street3'})[g.foot],.19)
        end
        if crossed(.56,.16) then g.sound('trap',.36) end
        g.looped=g.looped or g.clock>=12
        g.clock%=12
        return
    end
    local replay=g.goal>1.86
    local focus=if g.goal>0 and not replay then g.players[g.last] else g
    local tracking=if g.goal>0 then 1 else .82
    g.cam+=(focus.x*tracking-g.cam)*dt*(if g.goal>0 then 14 else 7)
    g.depth+=(focus.z*(if g.goal>0 then 1 else .55)-g.depth)*dt*7
    g.zoom+=((if replay then 2.2 elseif g.goal>0 then 1.75 elseif g.wind>0 then 1.3 else 1)-g.zoom)*dt*6
    if g.goal>0 then
        g.goal-=dt
        if g.goal<=0 then
            M.reset(g,if g.practice then 1 else -g.players[g.last].d)
            g.cam,g.depth,g.zoom=0,0,1
        end
        return
    end
    if not g.playing or g.time<=0 then return end
    if not g.practice then g.time=math.max(0,g.time-dt) end
    g.lock-=dt
    g.cool-=dt
    g.burst=math.max(0,g.burst-dt)
    g.flash=math.max(0,g.flash-dt)
    if g.wind>0 then
        g.wind=math.max(0,g.wind-dt)
        local p=g.players[g.owner]
        local follow=math.min(1,dt*10)
        g.x+=(p.x+.59*math.cos(p.aim)-g.x)*follow
        g.z+=(p.z+.59*math.sin(p.aim)-g.z)*follow
        g.h=.3+2.1*math.sin((.7-g.wind)*2.7)
        if g.wind==0 then kick(g,0,true) end
        return
    end
    g.recover-=dt
    g.pressTime-=dt
    if g.charging then
        g.charge=math.min(1,g.charge+dt)
        if g.charge>=1 then kick(g,0,false) end
    end
    local held=g.owner>0
    control(g,dt)
    if held then return end
    g.flight=math.max(0,g.flight-dt)
    local t=1-g.flight/g.duration
    g.x,g.z=g.sx+t*g.dx,g.sz+t*g.dz
    g.h=g.sh*(1-t)+.22*t+4*t*(1-t)*(if g.lob then 3 elseif g.receiver>0 then .45 elseif g.power then .65 else 1.25)
    for i=1,8 do
        local p=g.players[i]
        if not g.practice and p.d~=g.players[g.last].d and g.h<(if p.role==0 then 2 else 1.2)
            and length(g.x-p.x,g.z-p.z)<(if p.role==0 then 1.28 else .67) then
            take(g,i)
            return
        end
    end
    if g.flight==0 then
        if g.receiver>0 then take(g,g.receiver)
        else
            if g.x>0 then g.red+=1 else g.blue+=1 end
            g.goal=2.5
            g.sound('net',.65)
            g.sound('goal',.72)
        end
    end
end

local function animate(g:any,dt:number)
    for i,p in ipairs(g.players) do
        local dx,dz=p.x-p.prevX,p.z-p.prevZ
        p.prevX,p.prevZ=p.x,p.z
        local travel=length(dx,dz)
        local running=travel>.00001
        local kicking=(i==g.owner and g.wind>0) or p.recovery>0 or p.shot>0
        local target=if kicking then p.aim elseif running then math.atan2(dz,dx) else p.face
        if g.goal>0 and not kicking then
            local scorer=g.players[g.last]
            target=if i==g.last then 1.19 else math.atan2(scorer.z-p.z,scorer.x-p.x)
        end
        local delta=target-p.face
        local turn=if g.goal>0 then 3.3 else 14
        p.face+=clamp(math.atan2(math.sin(delta),math.cos(delta)),-dt*turn,dt*turn)
        p.shot=math.max(0,p.shot-dt)
        p.recovery=math.max(0,p.recovery-dt)
        local speed=if kicking then 0 else math.min(1,travel/(dt*5))
        p.stride+=(speed-p.stride)*math.min(1,dt*16)
        if p.stride<.001 then p.stride=0 end
        local old=p.run
        p.run+=travel*(if travel>dt*8 then 1.7 else 2.22)
        if i==g.active and not kicking and math.floor(p.run/math.pi)>math.floor(old/math.pi) then
            g.foot=g.foot%3+1
            g.sound(({'grass','grass2','grass3'})[g.foot],.21)
            if g.owner==i and g.foot~=2 then g.sound('bounce',.24) end
        end
    end
end

function M.advance(g:any,dt:number)
    while dt>0 do
        local h=math.min(dt,1/60)
        step(g,h)
        if not g.intro then animate(g,h) end
        dt-=h
    end
end
return M
