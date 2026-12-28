local M=require('Match')
local Field=require('Field')
return function(): Tests
    return function(test:Tester)
        test.case('one pass from kickoff to a packed ball',function(expect)
            local g=M.new()
            M.key(g,83,true)
            expect(g.owner).is(0)
            expect(g.receiver).is(2)
            local half=g.duration/2
            M.advance(g,half)
            local data=buffer.create(304)
            Field.pack(g,data)
            print('PASS_HALF',g.x,g.h,g.z,g.duration,g.active)
            expect(math.abs(buffer.readf32(data,16)+2.4)<.001).is(true)
            expect(math.abs(buffer.readf32(data,20)-.67)<.001).is(true)
            expect(math.abs(buffer.readf32(data,24)+2.5)<.001).is(true)
            M.advance(g,half+.001)
            expect(g.owner).is(2)
            expect(g.active).is(2)
        end)
    end
end
