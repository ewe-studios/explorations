local M=require('Match')
local Field=require('Field')

-- Produce reproducible poses for the independent renderer.
return function(): Tests
    return function(test:Tester)
        test.case('native renderer fixtures',function(expect)
            local g=M.new()
            local function pose(label:string)
                local data=buffer.create(304)
                Field.pack(g,data)
                for row=0,3 do
                    local hex=''
                    for i=row*76,row*76+75 do
                        hex..=string.format('%02x',buffer.readu8(data,i))
                    end
                    print('MATCH_FRAME '..label..' '..row..' '..hex)
                end
            end
            pose('day')
            M.key(g,262,true)
            M.advance(g,.62)
            pose('drive')
            M.key(g,264,true)
            M.key(g,32,true)
            M.advance(g,.37)
            expect(g.owner).is(4)
            pose('cut')
            M.key(g,78,true)
            M.key(g,66,true)
            M.advance(g,.68)
            pose('strike')
            M.advance(g,.63)
            expect(g.red).is(1)
            pose('net')
            M.advance(g,1)
            pose('celebrate')
            g=M.new()
            M.menu(g)
            M.advance(g,1)
            pose('street')
            M.advance(g,4)
            pose('stroll')
            M.key(g,78,true)
            M.advance(g,4)
            pose('street-night')
        end)
    end
end
