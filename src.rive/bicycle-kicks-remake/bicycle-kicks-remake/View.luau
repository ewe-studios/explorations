local Field=require('Field')
local V=Vector.xy
local sin,cos=math.sin,math.cos
local ink,cream,gold,teal,red=0xff152038,0xfffffae2,0xffffdc39,0xff00b6a4,0xffff5145

local function draw(g:any,r:Renderer)
    local path=Path.new()
    local fill=Paint.new()
    local stroke=Paint.with({style='stroke',cap='round',join='round'})
    local function show(c:number,w:number?)
        if w then
            stroke.color=c
            stroke.thickness=w
            r:drawPath(path,stroke)
        else
            fill.color=c
            r:drawPath(path,fill)
        end
    end
    local function line(a:Vector,b:Vector,w:number,c:number)
        path:reset()
        path:moveTo(a)
        path:lineTo(b)
        show(c,w)
    end
    local function quad(a:Vector,b:Vector,d:Vector,e:Vector,c:number)
        path:reset()
        path:moveTo(a)
        path:lineTo(b)
        path:lineTo(d)
        path:lineTo(e)
        path:close()
        show(c)
    end
    local function label(x:number,y:number,s:string,n:number,c:number,maxWidth:number?)
        if not g.font then return end
        local t=Text.new()
        t.sizing='autoWidth'
        t.origin='baseline'
        t:append(s,{font=if n>=28 and g.title then g.title else g.font,size=n,paint=Paint.with({color=c})})
        local lo,hi=t:bounds()
        local limit=math.min(maxWidth or 1160,2*(math.min(x,1280-x)-16))
        if limit<=0 then return end
        local fit=math.min(1,limit/math.max(1,hi.x-lo.x))
        r:save()
        r:transform(Mat2D.values(fit,0,0,fit,x-fit*(lo.x+hi.x)/2,y-n*.34*(1-fit)))
        t:draw(r)
        r:restore()
    end
    local function scale(z:number):number
        return g.zoom/(1-(z-g.depth)/38)
    end
    local function world(x:number,z:number,h:number?):Vector
        local s=scale(z)
        return V(640+(x-g.cam)*60*s,415+((z-g.depth)*19-(h or 0)*60)*s)
    end
    Field.draw(g,r)
    if g.intro then
        local curtain=math.max(0,1-math.min(if g.looped then g.clock else 12,12-g.clock)*4)
        if curtain>0 then
            quad(V(0,0),V(1280,0),V(1280,720),V(0,720),math.floor(curtain*255)*16777216+0x11172a)
        end
        local rise=if g.looped then 0 else math.max(0,1-g.clock*2)^3*160
        local y=104-rise
        quad(V(0,y-85),V(375,y-101),V(341,y+12),V(0,y+29),ink)
        line(V(24,y+31),V(327,y+16),6,teal)
        label(175,y-14,'SUNBREAK',80,cream,302)
        label(275,y+16,'PARK',54,ink)
        label(272,y+12,'PARK',54,gold)
        quad(V(1100,22),V(1260,22),V(1248,66),V(1088,66),ink)
        label(1174,52,if g.night then 'N    NIGHT' else 'N    DAYLIGHT',22,cream,128)
        for i=0,1 do
            local chosen=g.practice==(i==1)
            local x=344+304*i
            local top=610-(if chosen then 7+2*sin(g.clock*4) else 0)
            quad(V(x+13,top+6),V(x+290,top+6),V(x+277,top+75),V(x,top+75),if chosen then teal else ink)
            quad(V(x+13,top),V(x+290,top),V(x+277,top+67),V(x,top+67),if chosen then gold else ink)
            label(x+145,top+48,if i==0 then 'QUICK MATCH' else 'FREE PRACTICE',42,if chosen then ink else cream,244)
        end
        label(640,699,'LEFT / RIGHT    SELECT           ENTER    PLAY',19,cream)
        return
    end
    local active=g.players[g.active]
    if g.warn>0 then
        local defender=g.players[g.mark]
        local warning=world(defender.x,defender.z,2.74)
        label(warning.x,warning.y,"!",48,red)
        line(world(defender.x,defender.z,.04),world(g.readX,g.readZ,.04),4,0xbaff6e50)
    end
    if g.charging then
        local aim=world(active.x,active.z,2.87)
        line(aim-V(49,0),aim+V(49,0),12,ink)
        line(aim-V(48,0),aim+V(96*g.charge-48,0),7,if g.charge>.65 then teal else gold)
    end
    if g.burst>0 then
        for j=1,5 do
            local width=g.burst*4+j*.09
            line(world(active.x,active.z,j*.13),world(active.x-width*active.ux,active.z-width*active.uz,j*.1),3,0xbb74ffed)
        end
    end
    local mark=world(active.x,active.z,2.6)
    local tip=mark.y+sin(g.clock*6)*3
    quad(V(mark.x-14,tip),V(mark.x+14,tip),V(mark.x,tip+18),V(mark.x,tip+18),ink)
    quad(V(mark.x-10,tip+2),V(mark.x+10,tip+2),V(mark.x,tip+15),V(mark.x,tip+15),gold)
    local ball=world(g.x,g.z,g.h)
    local size=14*scale(g.z)
    if g.flight>0 then
        local tail=world(g.x-g.dx*.16,g.z-g.dz*.16,g.h+.15)
        line(tail,tail+(ball-tail)*.78,size*1.45,if g.power then 0xb240ffeb else 0x90ffffff)
        line(tail,tail+(ball-tail)*.78,5,cream)
    end
    if g.flash>0 or g.goal>0 then
        local pos=if g.goal>0 then ball else world(g.burstX,g.burstZ,if g.power then 2 else .4)
        local t=if g.goal>0 then 1-(g.goal/2.5) else 1-g.flash/(if g.power then .58 else .27)
        for j=1,28 do
            local a=j*2.399
            local radius=(if g.goal>0 then 650 elseif g.power then 238 else 93)*(j%5+4)/8
            local dir=V(cos(a)*1.35,sin(a))
            line(pos+dir*(radius*t),pos+dir*(radius*(.32+t*.68)),(1-t)*8+.2,({gold,cream,0xff29ffce})[j%3+1])
        end
    end
    local function card(x:number,y:number,w:number,h:number,c:number)
        quad(V(x+4,y+4),V(x+w+5,y+2),V(x+w,y+h+5),V(x,y+h+7),0x85141d32)
        quad(V(x+4,y),V(x+w,y-2),V(x+w-4,y+h),V(x,y+h+2),c)
    end
    card(28,26,60,55,teal)
    card(88,26,60,55,red)
    for j=0,3 do
        local x=42+29*j
        line(V(x,19),V(x,32),7,ink)
        line(V(x,19),V(x,32),3,cream)
    end
    label(58,69,tostring(g.red),41,cream,44)
    label(118,69,tostring(g.blue),41,cream,44)
    local sec=math.ceil(g.time)
    card(156,34,102,39,cream)
    label(207,64,if g.practice then 'FREE' else string.format("%02d:%02d",math.floor(sec/60),sec%60),27,ink,82)
    card(22,661,143,38,ink)
    label(94,688,'ESC    MENU',21,cream,119)
    card(1101,23,150,39,cream)
    label(1176,51,if g.night then 'N    NIGHT' else 'N    DAYLIGHT',22,ink,126)
    if g.goal>0 or g.time<=0 then
        local title=if g.goal>0 then 'GOAL!' elseif g.red==g.blue then 'DRAW' elseif g.red>g.blue then 'YOU WIN' else 'TIDE WINS'
        label(640,158,title,107,ink)
        label(637,150,title,107,gold)
        if g.goal<=0 then label(640,206,'ENTER  /  TAP TO REPLAY',24,cream) end
    elseif not g.playing then
        card(493,608,294,34,ink)
        label(640,632,'TAP THE PITCH OR USE ARROWS',21,cream,270)
    end
    card(275,661,537,38,cream)
    label(545,688,if g.owner>4 then 'ARROWS  MOVE    HOLD S  PRESS    C  SWITCH    SPACE  BURST' else 'ARROWS  MOVE    W  THROUGH    A  LOB    SPACE  BURST',21,ink,510)
    for i=0,2 do
        card(817+i*145,661,133,38,if i==2 then gold else cream)
        label(883+i*145,688,if g.owner>4 then "PRESS" else ({'S   PASS','HOLD D  SHOOT','B   BIKE'})[i+1],22,ink,111)
    end
end

return {draw=draw}
