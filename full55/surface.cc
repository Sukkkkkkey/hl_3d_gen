// Decode a 256^3 binvox RLE into packed columns and keep 6-neighbour surface voxels.
// Binvox storage order is X, Z, Y (fastest). Output is ordinary X, Y, Z.
#include <cstdint>
#include <algorithm>
#include <vector>
#include <random>
extern "C" int surface(const uint8_t* data,int len,uint8_t* out,int samples,uint32_t seed){
    using Word=uint64_t;
    static thread_local std::vector<Word> v(256*256*4);
    static thread_local std::vector<int> boundary;
    std::fill(v.begin(),v.end(),0);
    int pos=0,first=1<<24,last=0;
    if(len%2)return -1;
    for(int i=0;i<len;i+=2){
        int hi=pos+data[i+1];
        if(hi>1<<24 || data[i]>1)return -2;
        if(data[i]){
            first=std::min(first,pos);
            last=hi;
            while(pos<hi){
                int n=std::min(hi-pos,64-(pos%64));
                v[pos/64]|=(~Word(0)>>(64-n))<<(pos%64);
                pos+=n;
            }
        }
        pos=hi;
    }
    if(pos!=1<<24)return -3;
    boundary.clear();
    for(int i=first/64;i<(last+63)/64;i++){
        Word b=v[i];
        if(!b) continue;
        int z=(i>>2)&255;
        if(i>=1024 && i<255*1024 && z && z<255){
            Word down=(b<<1)|((i%4)?v[i-1]>>63:0);
            Word up=(b>>1)|((i%4!=3)?v[i+1]<<63:0);
            b&=~(down&up&v[i-4]&v[i+4]&v[i-1024]&v[i+1024]);
        }
        while(b){
            boundary.push_back(64*i+__builtin_ctzll(b));
            b&=b-1;
        }
    }
    if(boundary.empty())return 0;
    std::mt19937 rng(seed);
    for(int j=0;j<samples;j++){
        auto a=boundary[(uint64_t(rng())*boundary.size())>>32];
        *out++=a>>16;
        *out++=a;
        *out++=a>>8;
    }
    return int(boundary.size());
}
