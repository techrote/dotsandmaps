#include "cybersand/world.hpp"
#include "cybersand/material_rules.hpp"
#include <array>
#include <iostream>
#include <limits>
using namespace cybersand;
struct Meter {
    int cells=0, lowest=0, energy=0;
};
Meter meter(World& w, Material m, int left, int right, int top, int bottom) {
    Meter s;
    for(int y=top;y<bottom;++y)for(int x=left;x<right;++x)
        if(w.stored_material(x,y)==m){++s.cells;s.lowest=y;s.energy+=w.stored_state_a(x,y);}
    return s;
}
int main() {
    World w;
    w.reserve_region({0,0,512,128});
    w.set_simulation_region(RectI64{0,0,512,128});
    constexpr std::array<Material,8> mats{Material::Plant,Material::Wood,Material::OakLog,
        Material::MossWall,Material::Sand,Material::Dust,Material::Brine,Material::Water};
    for(int lane=0;lane<8;++lane) {
        const int a=lane*64;
        for(int y=16;y<102;++y){w.set(a+1,y,Material::Wall);w.set(a+62,y,Material::Wall);}
        for(int x=a+1;x<=a+62;++x)w.set(x,101,Material::Wall);
        if(lane>=4)for(int y=27;y<34;++y)for(int x=a+22;x<a+39;++x)w.set(x,y,mats[lane]);
        else w.set(a+29,lane==0?100:28,mats[lane]); // first plant roots atop wall
    }
    w.set(29,33,Material::Plant); // identical growth budget, suspended in air
    // A dedicated lane outside that motion fixture tests heating and Lava motion.
    World hot;
    hot.reserve_region({0,0,128,128});
    hot.set_simulation_region(RectI64{0,0,128,128});
    for(int x=1;x<=62;++x)hot.set(x,101,Material::Wall);
    for(int y=16;y<102;++y){hot.set(1,y,Material::Wall);hot.set(62,y,Material::Wall);}
    for(int y=28;y<37;++y)for(int x=28;x<43;++x)hot.set(x,y,Material::Lava);
    // Separate tightly-cupped Lava cell maintains contact over many ticks.
    for (int x=103;x<=107;++x) hot.set(x,100,Material::Wall);
    hot.set(107,99,Material::Wall);
    hot.set(106,99,Material::Lava);
    hot.set(104,99,Material::Wall);
    hot.set(105,99,Material::Plant);
    // Stringent capability check uses actual native collision bitplane.
    std::array<std::uint64_t,8> mask28{};
    std::array<std::uint64_t,8> mask100{};
    w.copy_hard_surface_bits({0,28,512,1},mask28);
    w.copy_hard_surface_bits({0,100,512,1},mask100);
    std::cout<<"hard_surface mask (Plant Wood OakLog MossWall Sand Dust Brine Water):";
    for(int j=0;j<8;++j)std::cout<<' '<<(( (j==0?mask100:mask28)[j]>>29)&1UL);
    std::cout<<" (Lava predicate "<<MaterialRules::is_hard_surface(Material::Lava)<<")\n";
    if((mask100[0]>>29)&1UL) return 2;
    for(int j=1;j<8;++j)if(((mask28[j]>>29)&1UL)!=(j<=3)) return 3;
    std::array<Meter,9> lines{};
    bool initial_lava=false, final_lava=false, ignited=false;
    std::cout<<"tick rooted(count,energy) free(count,energy) Wood OakLog MossWall Sand(count,lowest) Dust(count,lowest) Brine(count,lowest) Water(count,lowest) Lava(count,lowest) hotPlant(burn,id)\n";
    for(int t=0;t<=256;++t) {
        ignited |= hot.stored_state_b(105,99)>0;
        if(t==0||t==1||t==4||t==16||t==64||t==128||t==256) {
            const auto root=meter(w,Material::Plant,1,63,67,101);
            const auto free=meter(w,Material::Plant,1,63,17,67);
            std::cout<<t<<" ("<<root.cells<<','<<root.energy<<") ("<<free.cells<<','<<free.energy<<')';
            for(int i=1;i<8;++i) {
                lines[i]=meter(w,mats[i],i*64+1,i*64+63,16,101);
                if(i<4)std::cout<<' '<<lines[i].cells;
                else std::cout<<" ("<<lines[i].cells<<','<<lines[i].lowest<<')';
            }
            const auto lava=meter(hot,Material::Lava,1,63,16,101);
            std::cout<<" ("<<lava.cells<<','<<lava.lowest<<") ("<<int(hot.stored_state_b(105,99))
                <<','<<int(hot.stored_material(105,99))<<")\n";
            if(t==0)initial_lava=lava.lowest==36;
            if(t==256) {
                final_lava=lava.lowest==100;
                if(root.cells<=1||free.cells<=1||root.cells+root.energy!=33||free.cells+free.energy!=33) return 4;
                if(w.stored_material(29,100)!=Material::Plant||w.stored_material(29,33)!=Material::Plant) return 5;
                for(int i=4;i<8;++i)if(lines[i].lowest!=100) return 6;
            }
        }
        if(t<256) {(void)w.tick();(void)hot.tick();}
    }
    std::cout<<"hot_contact_ignited="<<ignited<<"\n";
    return !(initial_lava && final_lava && ignited);
}
