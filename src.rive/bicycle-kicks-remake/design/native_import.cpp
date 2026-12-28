#include "rive/file.hpp"
#include "rive/node.hpp"
#include "rive/animation/linear_animation_instance.hpp"
#include "utils/no_op_factory.hpp"
#include <fstream>
#include <cassert>
#include <cmath>
#include <iostream>
#include <vector>
int main(int argc,char** argv)
{
    assert(argc==2);
    std::ifstream stream(argv[1],std::ios::binary);
    std::vector<uint8_t> bytes{std::istreambuf_iterator<char>(stream),{}};
    assert(bytes.size()==10031746);
    rive::NoOpFactory factory;
    for (bool lazy : {false,true})
    {
        rive::ImportResult result;
        rive::FileImportOptions options;
        options.deferDecoding=lazy;
        auto file=rive::File::import({bytes.data(),bytes.size()},&factory,
                                     &result,nullptr,nullptr,true,options);
        assert(file && result==rive::ImportResult::success);
        assert(file->artboardCount()==4);
        int i=0;
        for (auto name : {"Bicycle Kicks","Home modes","Impact poses","Pass pennant"})
        {
            assert(file->artboardNameAt(i++)==name);
            std::cout<<name<<std::endl;
        }
        auto board=file->artboardAt(2);
        assert(board);
        auto clip=board->animationAt(0);
        assert(clip && clip->name()=="Strike");
        clip->time(36/60.0f);
        clip->apply();
        auto letter=board->find<rive::Node>("Letter");
        assert(letter && std::fabs(letter->x()-775)<.01f);
        std::cout<<"lazy="<<lazy<<" deferred="<<file->deferredArtboardStats().deferredBytes
                 <<" x="<<letter->x()<<std::endl;
    }
}
