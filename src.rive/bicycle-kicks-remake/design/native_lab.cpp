#include "rive/file.hpp"
#include "rive/node.hpp"
#include "rive/animation/linear_animation_instance.hpp"
#include "rive/animation/state_machine_instance.hpp"
#include "rive/animation/state_machine_input_instance.hpp"
#include "utils/no_op_factory.hpp"
#include "utils/no_op_renderer.hpp"
#include <cassert>
#include <cmath>
#include <fstream>
#include <iostream>
#include <vector>
using namespace rive;

struct Counter : NoOpRenderer
{
    int paths = 0, depth = 0;
    void drawPath(RenderPath*, RenderPaint*) override { ++paths; }
    void save() override { ++depth; }
    void restore() override { assert(depth > 0); --depth; }
};

std::vector<uint8_t> readBytes(const char* path)
{
    std::ifstream file(path, std::ios::binary);
    assert(file);
    return {std::istreambuf_iterator<char>(file), {}};
}

int main(int argc, char** argv)
{
    assert(argc == 2);
    NoOpFactory factory;
    auto bytes = readBytes(argv[1]);
    assert(bytes.size() == 10031746);
    bytes.erase(bytes.begin() + 202, bytes.begin() + 10030625);
    ImportResult status;
    auto broken = File::import({bytes.data(), 3}, &factory, &status);
    assert(!broken && status == ImportResult::malformed);
    for (bool lazy : {false, true})
    {
        FileImportOptions options;
        options.deferDecoding = lazy;
        auto file = File::import({bytes.data(), bytes.size()}, &factory,
                                 &status, nullptr, nullptr, false, options);
        assert(file && status == ImportResult::success);
        assert(file->artboardCount() == 2);
        auto copied = file->deferredArtboardStats().deferredBytes;
        std::cout << "lazy=" << lazy << " deferred bytes=" << copied << std::endl;
        assert((copied > 0) == lazy);
        assert(file->artboardNameAt(0) == "Impact poses");
        auto board = file->artboardAt(0);
        auto control = file->artboardAt(0);
        assert(board && control);
        auto letter = board->find<Node>("Letter");
        auto other = control->find<Node>("Letter");
        assert(letter && other && letter != other);
        float initial = other->x();
        assert(initial == 0.0f);
        std::cout << "initial x=" << initial << std::endl;
        auto clip = board->animationAt(0);
        assert(clip && clip->name() == "Strike");
        for (auto key : std::vector<std::pair<int,int>>{
                 {0,-390}, {1,-137}, {2,20}, {5,-6}, {8,0}, {31,-12}, {34,60}, {36,775}, {38,1490}})
        {
            clip->time(key.first / 60.0f);
            clip->apply();
            std::cout << key.first << " x=" << letter->x() << std::endl;
            assert(std::fabs(letter->x() - key.second) < 0.01f);
            assert(other->x() == initial);
        }
        for (size_t i = 0; i < file->artboardCount(); ++i)
        {
            auto instance = file->artboardAt(i);
            assert(instance);
            auto scene = instance->defaultScene();
            assert(scene);
            Counter counter;
            scene->advanceAndApply(1.0f / 60.0f);
            scene->draw(&counter);
            assert(counter.depth == 0 && counter.paths == 0);
            std::cout << instance->name() << " paths=" << counter.paths << std::endl;
        }
        assert(file->deferredArtboardStats().decodeFailures == 0);
    }
    auto shapes = readBytes("../rive-runtime/tests/unit_tests/assets/shapetest.riv");
    auto drawing = File::import({shapes.data(), shapes.size()}, &factory);
    assert(drawing);
    auto picture = drawing->artboardDefault();
    assert(picture);
    Counter positive;
    picture->advance(0.0f);
    picture->draw(&positive);
    std::cout << "Control paths=" << positive.paths << std::endl;
    assert(positive.paths > 0 && positive.depth == 0);
    auto data = readBytes("../rive-runtime/tests/unit_tests/assets/state_machine_triggers.riv");
    auto fixture = File::import({data.data(), data.size()}, &factory);
    assert(fixture);
    auto mainBoard = fixture->artboardNamed("main");
    assert(mainBoard);
    auto machine = mainBoard->stateMachineAt(0);
    assert(machine && !machine->getTrigger("missing"));
    machine->advanceAndApply(0.1f);
    machine->advanceAndApply(0.1f);
    assert(machine->stateChangedCount() == 0);
    auto trigger = machine->getTrigger("Trigger 1");
    assert(trigger);
    trigger->fire();
    machine->advanceAndApply(0.1f);
    assert(machine->stateChangedCount() > 0);
    std::cout << "Trigger changed state. All checks passed." << std::endl;
}
