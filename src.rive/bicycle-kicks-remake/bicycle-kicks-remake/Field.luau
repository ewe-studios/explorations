local F={}
function F.fit(w:number,h:number):(number,number,number)
    local s=math.min(w/1280,h/720)
    return s,(w-1280*s)*.5,(h-720*s)*.5
end

function F.localPoint(w:number,h:number,p:Vector):Vector?
    local s,x,y=F.fit(w,h)
    if s<=0 then return nil end
    local q=Vector.xy((p.x-x)/s,(p.y-y)/s)
    if q.x<0 or q.y<0 or q.x>1280 or q.y>720 then return nil end
    return q
end
local function mesh(c:Context,name:string,faces:string)
    local v=assert(c:blob(name))
    local f=assert(c:blob(faces))
    return {
        vb=GPUBuffer.new({size=v.size,usage='vertex',data=v.data,immutable=true}),
        ib=GPUBuffer.new({size=f.size,usage='index',data=f.data,immutable=true}),
        count=f.size/2,
    }
end

function F.init(g:any,c:Context)
    local target=c:gpuCanvas({width=1280,height=720})
    local depth=GPUTexture.new({width=1280,height=720,format='depth32float',renderTarget=true})
    local function pipeline(name:string)
    local shader=assert(c:shader(name))
    return GPUPipeline.new({
        vertex={module=shader,entryPoint='vs'},fragment={module=shader,entryPoint='fs'},
        vertexLayout={{stride=48,attributes={
            {format='float32x4',slot=0,offset=0},
            {format='float32x4',slot=1,offset=16},
            {format='float32x4',slot=2,offset=32},
        }}},
        colorTargets={{format=target.format}},
        depthStencil={format='depth32float',compare='less-equal',write=true},cullMode='none',
    })
    end
    local kids=mesh(c,'Kids','Faces')
    local walk=assert(c:blob('Walk'))
    g.field={
        target=target,depth=depth,depthView=depth:view(),pipeline=pipeline('Stadium'),avenue=pipeline('Avenue'),
        day=assert(c:image('Day')),night=assert(c:image('Night')),
        ground=mesh(c,'Ground','Objects'),kids=kids,street=mesh(c,'Street','Blocks'),
        walk={vb=kids.vb,ib=GPUBuffer.new({size=walk.size,usage='index',data=walk.data,immutable=true}),count=walk.size/2},
        params=GPUBuffer.new({size=304,usage='uniform'}),data=buffer.create(304),
    }
end

function F.pack(g:any,data:buffer)
    local function row(i:number,x:number,y:number,z:number,w:number)
        buffer.writef32(data,i*16,x)
        buffer.writef32(data,i*16+4,y)
        buffer.writef32(data,i*16+8,z)
        buffer.writef32(data,i*16+12,w)
    end
    if g.intro then
        row(0,10-1.6*g.clock,0,0,g.dark)
        row(2,g.clock,0,0,0)
        return
    end
    row(0,g.cam,g.depth,g.zoom,g.dark)
    row(1,g.x,g.h,g.z,g.flash)
    row(2,g.clock,g.active-1,g.goal,g.wind)
    for i=1,8 do
        local p=g.players[i]
        local flip=0
        if g.wind>0 and i==g.owner then flip=1-g.wind/.7
        elseif p.recovery>0 then flip=2-p.recovery/.56 end
        local cheer=if i==g.last and g.goal>0 then math.sin((2.5-g.goal)*math.pi/2.5) else 0
        local swing=if p.shot>0 then math.sin((1-p.shot/.34)*math.pi) else 0
        row(i+2,p.x,p.z,p.face,p.run)
        row(i+10,flip,cheer,p.stride,swing)
    end
end

function F.draw(g:any,r:Renderer)
    local f=g.field
    if not f then return end
    local pipeline=if g.intro then f.avenue else f.pipeline
    if f.current~=pipeline then
        if f.day.width==0 or f.night.width==0 then return end
        f.group=GPUBindGroup.new({
            layout=pipeline:getBindGroupLayout(0),
            ubos={{slot=0,buffer=f.params}},
            textures={{slot=1,view=f.day:view()},{slot=2,view=f.night:view()}},
            samplers={{slot=3,sampler=GPUSampler.new({min='linear',mag='linear'})}},
        })
        f.current=pipeline
    end
    F.pack(g,f.data)
    f.params:write(f.data)
    local pass:GPURenderPass=f.target:beginRenderPass({
        color={{loadOp='clear',storeOp='store',clearColor={.04,.09,.14,1}}},
        depthStencil={view=f.depthView,depthLoadOp='clear',depthClearValue=1,depthStoreOp='discard'},
    })
    pass:setPipeline(pipeline)
    pass:setBindGroup(0,f.group)
    local meshes=if g.intro then {f.street,f.walk} else {f.ground,f.kids}
    for _,m in ipairs(meshes) do
        pass:setVertexBuffer(0,m.vb)
        pass:setIndexBuffer(m.ib,'uint16')
        pass:drawIndexed(m.count,if m==f.kids then 16 elseif m==f.walk then 6 else 1)
    end
    pass:finish()
    r:drawImage(f.target.image,ImageSampler('clamp','clamp','bilinear'),'srcOver',1)
end
return F
