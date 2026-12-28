#include "rive/sidecar.hpp"
#include <cassert>
#include <cstdio>
#include <utility>

struct Appearance
{
    int radius = 0;
    static inline int live = 0;
    static inline int copies = 0;
    Appearance() { ++live; }
    Appearance(const Appearance& source) : radius(source.radius)
    {
        ++live;
        ++copies;
    }
    ~Appearance() { --live; }
};

int main()
{
    using Settings = rive::SharedSidecar<Appearance>;
    {
        Settings source;
        assert(!source.get() && Appearance::live == 0);
        source.ensureAllocated()->radius = 6;
        Settings first(source);
        Settings second;
        second = source;
        assert(first.get() == second.get() && Appearance::live == 1);
        first.ensureAllocated()->radius = 10;
        assert(Appearance::copies == 1 && Appearance::live == 2);
        assert(source.get()->radius == 6 && second.get()->radius == 6);
        assert(first.get()->radius == 10 && first.get() != second.get());
        first.ensureAllocated()->radius = 12;
        Settings third(std::move(first));
        assert(!first.get() && third.get()->radius == 12);
        second.reset();
        source.ensureAllocated()->radius = 8;
        assert(Appearance::copies == 1);
    }
    assert(Appearance::live == 0);
    std::printf("wrapper=%zu bytes, copies=%d, live=%d\n",
                sizeof(Settings), Appearance::copies, Appearance::live);
}
