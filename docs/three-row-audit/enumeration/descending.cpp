// Standalone unsigned pairing stage. Compile in a private working directory with
// clang++ -std=c++17 -O3 descending.cpp -o descending
// ./descending > descending_graph.txt
// The graph contains only relations reachable from the critical upper cells.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <set>
#include <deque>
using Mask=std::uint64_t;
using Vertices=std::uint32_t;
std::vector<Vertices> endpoints;
std::vector<Mask> live;
std::vector<Mask> upward[47]; // lower masks of size 10, ordered by integer value
constexpr Mask discarded=Mask(1)<<63;
int size_of_face(Mask m){return __builtin_popcountll(m);}
void list_faces(int k,Vertices used,Mask mask){
    if(k<0){live.push_back(mask);return;}
    list_faces(k-1,used,mask);
    if(!(used & endpoints[k]))
        list_faces(k-1, used | endpoints[k], mask | (Mask(1)<<k));
}
int main(){
    for(int vertex=0;vertex<30;vertex++){
        Vertices bit=Vertices(1)<<vertex;
        if(vertex<20) endpoints.push_back(bit | (bit<<10));
        if(vertex%10<9) endpoints.push_back(bit | (bit<<1));
    }
    assert(endpoints.size()==47);
    live.reserve(48000000);
    list_faces(46,0,0);
    std::fprintf(stderr,"enumerated %zu faces\n",live.size());
    assert(std::is_sorted(live.begin(),live.end()));
    const auto all=live.size();
    // Compare two sorted subsequences within each common high-bit prefix.
    // Both pointers advance monotonically. Compact only after the whole pass.
    for(int k=46;k>=0;k--){
        Mask bit=Mask(1)<<k;
        size_t begin=0, count=live.size();
        while(begin<count){
            const auto prefix=live[begin]>>(k+1);
            size_t limit=begin;
            while(limit<count && (live[limit]>>(k+1))==prefix)limit++;
            size_t split=begin;
            while(split<limit && !(live[split]&bit))split++;
            size_t x=begin, y=split;
            while(x<split && y<limit){
                Mask raised=live[x]|bit;
                if(raised<live[y])x++;
                else if(raised>live[y])y++;
                else{
                    if(size_of_face(live[x])==10)upward[k].push_back(live[x]);
                    live[x++]=discarded;
                    live[y++]=discarded;
                }
            }
            begin=limit;
        }
        live.erase(std::remove(live.begin(),live.end(),discarded),live.end());
        assert(std::is_sorted(upward[k].begin(),upward[k].end()));
        std::fprintf(stderr,"edge %d, remaining %zu\n",k,live.size());
    }
    std::vector<Mask> cols, rows;
    for(auto m:live){
        assert(size_of_face(m)==10 || size_of_face(m)==11);
        (size_of_face(m)==10?cols:rows).push_back(m);
    }
    std::fprintf(stderr,"critical %zu %zu paired %zu\n",cols.size(),rows.size(),(all-live.size())/2);
    assert(std::is_sorted(cols.begin(),cols.end()) && std::is_sorted(rows.begin(),rows.end()));
    std::vector<Mask>().swap(live);
    std::set<Mask> visited;
    std::deque<Mask> frontier;
    auto seed=[&](Mask u,Mask skip){
        for(Mask bits=u^skip; bits; bits &= (bits-1)){
            Mask f=u^(bits & -bits);
            if(visited.insert(f).second)frontier.push_back(f);
        }
    };
    for(auto c:cols) std::printf("C %llu\n",(unsigned long long)c);
    for(auto r:rows){
        std::printf("R %llu\n",(unsigned long long)r);
        seed(r,0);
    }
    size_t equations=0;
    while(!frontier.empty()){
        Mask f=frontier.front();frontier.pop_front();
        if(std::binary_search(cols.begin(),cols.end(),f))continue;
        int k=46;
        for(; k>=0; --k)if(!(f&(Mask(1)<<k)) && std::binary_search(upward[k].begin(),upward[k].end(),f))break;
        if(k<0)std::printf("D %llu\n",(unsigned long long)f);
        else{
            Mask bit=Mask(1)<<k;
            std::printf("U %llu %d\n",(unsigned long long)f,k);
            seed(f|bit,bit);
            equations++;
        }
    }
    std::fprintf(stderr,"reachable %zu upward %zu\n",visited.size(),equations);
}
