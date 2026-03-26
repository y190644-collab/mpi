#include <stdio.h>
#include <arm_neon.h>
#include <cstring>
inline void cpy_nt_2_line_128_target_cachebypass(const void *f, void *t)
{
    //性能无差拒1
    double a0,a1,a2,a3,a4,a5,a6,a7;
    __asm__ __volatile__(
        "ldnp %[r0], %[r1], [%[pjtsource]]\n\t"  \
        "ldnp %[r2], %[r3], [%[pjtsource],16]\n\t" \
        "ldnp %[r4], %[r5], [%[pjtsource],32]\n\t" \
        "ldnp %[r6], %[r7], [%[pjtsource],48]\n\t" \
        "stnp %[r0], %[r1], [%[pjtdest]]\n\t" \
        "stnp %[r2], %[r3], [%[pjtdest],16]\n\t" \
        "stnp %[r4], %[r5], [%[pjtdest],32]\n\t" \
        "stnp %[r6], %[r7], [%[pjtdest],48]"
        : [r0]"+r"(a0), [r1]"+r"(a1), [r2]"+r"(a2), [r3]"+r"(a3), [r4]"+r"(a4), [r5]"+r"(a5), [r6]"+r"(a6), [r7]"+r"(a7)
        : [pjtdest]"r"(t),[pjtsource]"r"(f)
        :"memory");
        // asm("mov %[result], %[value], ror #1" 
        // : [result] "=r" (a) 
        // : [value] "r" (b)
        // :"memory");

}
int pjt_target_cachebypass_memmove(void *dest, const void *source, int sz)
{
    if (sz > 64)
    {
        // memmove(dest, source, sz);
        // return 0;
        const char *f = (const char *)source;
        char *t = (char *)dest;
        char *endt = (char *)dest + sz;
        while ((size_t)((size_t)t & 0x1F) != 0 && t < endt)
        {
            *t = *f;
            t++;
            f++;
        }
        asm("dmb nshld"::);
        while (t + 64 < endt)
        {
            cpy_nt_2_line_128_target_cachebypass(f, t);
            t += 64;
            f += 64;
        }
        if (endt > t)
            memmove(t, f, endt - t);
        asm("dmb ST"::);
    }
    else
    {
        memmove(dest, source, sz);
    }
    return 0;
}

int main()
{
    int * source = new int[1<<20];
    int * dest = new int[1<<20];
    int * dest1 = new int[1<<20];
    for(int i = 0;i<(1<<20);i++)
    {
        source[i] = i;
    }
    pjt_target_cachebypass_memmove(dest,source,1<<22);
    memmove(dest1,source,1<<22);
    for(int i = 0;i<(1<<20);i++)
    {
        if(dest1[i] !=dest[i])
        {
            puts("error out");
        }
    }
            puts("check out");
return 0;
}
