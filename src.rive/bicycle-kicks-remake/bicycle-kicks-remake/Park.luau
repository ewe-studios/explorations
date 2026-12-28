local M=require('Match')
local Field=require('Field')
local view=require('View')
local function draw(g:any,r:Renderer)
    local s,x,y=Field.fit(g.board.width,g.board.height)
    if s<=0 then return end
    r:save()
    r:transform(Mat2D.values(s,0,0,s,x,y))
    r:clipPath(g.screen)
    view.draw(g,r)
    r:restore()
end
local function down(g:any,e:PointerEvent)
    local p=Field.localPoint(g.board.width,g.board.height,e.position)
    if not p then return end
    g.drag=not g.intro and p.y<608 and p.y>90
    M.press(g,p.x,p.y)
    e:hit()
end
local function move(g:any,e:PointerEvent)
    local p=Field.localPoint(g.board.width,g.board.height,e.position)
    if not p then return end
    if g.intro and p.y>=600 and p.y<=684 and math.abs(p.x-640)<310 then
        g.practice=p.x>=640
    end
    if g.drag then
        M.press(g,p.x,math.clamp(p.y,91,607))
        e:hit()
    end
end
local function up(g:any,e:PointerEvent)
    g.drag=false
    e:hit()
end
local function key(g:any,e:KeyboardEvent):boolean
    if e.phase~='repeat' then M.key(g,e.key,e.phase=='down') end
    return true
end
local function init(g:any,c:Context):boolean
    g.board=assert(c:artboard())
    local screen=Path.new()
    screen:moveTo(Vector.xy(0,0))
    screen:lineTo(Vector.xy(1280,0))
    screen:lineTo(Vector.xy(1280,720))
    screen:lineTo(Vector.xy(0,720))
    screen:close()
    g.screen=screen
    g.font=c:font('Sport')
    g.title=c:font('Bangers')
    local bank:{[string]:AudioSource}={}
    for _,name in ipairs({'street','street2','street3','grass','grass2','grass3','parkAir','trap','kick','perfect','steal','save','goal','dash','bounce','net','select'}) do
        bank[name]=assert(c:audio(name))
    end
    g.sound=function(name:string,gain:number)
        local voice=Audio.play(bank[name])
        if voice then voice.volume=gain end
    end
    Field.init(g,c)
    M.menu(g)
    return true
end
local function advance(g:any,dt:number):boolean
    M.advance(g,dt)
    return true
end
return function(): Node<any>
    local g=M.new()
    g.init,g.advance,g.draw=init,advance,draw
    g.keyboardEvent=key
    g.pointerDown,g.pointerMove,g.pointerUp,g.pointerExit=down,move,up,up
    return g
end
