local M=require('Match')
local Field=require('Field')
return function(): Tests
    return function(test:Tester)
        test.case('motion capture',function(expect)
            for _,scene in ipairs({'street','match'}) do
                local g=M.new()
                local index=0
                M.menu(g)
                g.sound=function(name:string,gain:number)
                    print('SFX '..scene..' '..index..' '..name..' '..gain)
                end
                local data=buffer.create(304)
                for frame=0,(if scene=='street' then 287 else 143) do
                    index=frame
                    if scene=='match' then
                        if frame==0 then M.key(g,257,true)
                        elseif frame==7 then M.key(g,262,true)
                        elseif frame==22 then M.key(g,264,true); M.key(g,32,true)
                        elseif frame==30 then M.key(g,264,false)
                        elseif frame==35 then M.key(g,262,false)
                        elseif frame==40 then M.key(g,66,true) end
                    elseif frame==144 then M.key(g,78,true) end
                    Field.pack(g,data)
                    for row=0,3 do
                        local hex=''
                        for i=row*76,row*76+75 do
                            hex..=string.format('%02x',buffer.readu8(data,i))
                        end
                        print('POSE '..scene..' '..hex)
                    end
                    M.advance(g,1/24)
                end
            end
        end)
    end
end
