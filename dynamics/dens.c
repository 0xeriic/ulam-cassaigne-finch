#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <inttypes.h>
typedef int64_t i64;
int main(int argc, char **argv) {
    i64 a = atoll(argv[1]), b = atoll(argv[2]), N0 = atoll(argv[3]), p = atoll(argv[4]), T = atoll(argv[5]);
    i64 Wd = atoll(argv[6]); i64 wo = 0, wn = 0, wc = 0;
    unsigned char *in = calloc(N0 + 1, 1);
    i64 E[64]; int ne = 0; i64 cap = 1 << 20, no = 0; i64 *odd = malloc(sizeof(i64) * cap);
    i64 init[2] = {a, b};
    for (int i = 0; i < 2; i++) { in[init[i]] = 1; if (init[i] & 1) odd[no++] = init[i]; else E[ne++] = init[i]; }
    for (i64 n = b + 1; n <= N0; n++) {
        int c = 0;
        if (n & 1) { for (int i = 0; i < ne && c < 2; i++) if (E[i] < n && in[n - E[i]]) c++; }
        else {
            for (int i = 0; i < ne && c < 2; i++) for (int k = i + 1; k < ne && c < 2; k++) if (E[i] + E[k] == n) c++;
            for (i64 k = 0; k < no && c < 2; k++) { if (2 * odd[k] >= n) break; if (in[n - odd[k]]) c++; }
        }
        if (c == 1) { in[n] = 1; if (n & 1) { if (no >= cap) { cap *= 2; odd = realloc(odd, sizeof(i64) * cap); } odd[no++] = n; } else { if (ne >= 64) return 2; E[ne++] = n; } }
    }
    i64 M = 0, Eh[64]; for (int i = 0; i < ne; i++) { if (E[i] > M) M = E[i]; Eh[i] = E[i] / 2; }
    i64 W = M / 2, sz = 1; while (sz < W + 2) sz <<= 1; i64 mask = sz - 1;
    unsigned char *buf = calloc(sz, 1);
    i64 j0 = W + 1; if (j0 < (b + 1) / 2 + 1) j0 = (b + 1) / 2 + 1;
    for (i64 jj = j0 - W; jj < j0; jj++) buf[jj & mask] = in[2 * jj + 1];
    i64 jp = (p - 1) / 2, lam = T / 2, jend = jp + 2 * lam;
    i64 last = -1, nl_cyc = 0, hist[8] = {0}, ones = 0;
    
    for (i64 j = j0; j < jend; j++) {
        int c = 0;
        for (int i = 0; i < ne; i++) c += buf[(j - Eh[i]) & mask];
        unsigned char nb = (c == 1);
        if (c >= 3 && (c & 1)) { last = j; if (j >= jp && j < jp + lam) nl_cyc++; }
        if (j >= jp && j < jp + lam) { hist[c]++; ones += nb;  }
        buf[j & mask] = nb; wo += nb; wn += (c >= 3 && (c & 1)); if (++wc == Wd) { printf("W %" PRId64 " %.4f %.5f\n", 2 * j + 1, (double)wo / Wd, (double)wn / Wd); wo = wn = wc = 0; }
    }
    
    printf("b=%" PRId64 " nE=%d E=", b, ne);
    for (int i = 0; i < ne; i++) printf("%" PRId64 "%s", E[i], i + 1 < ne ? "," : "");
    printf(" lastNL_u=%" PRId64 " p=%" PRId64 " nl_in_cycle=%" PRId64 " hist=", last < 0 ? -1 : 2 * last + 1, p, nl_cyc);
    for (int c = 0; c <= ne; c++) printf("%" PRId64 "%s", hist[c], c < ne ? "/" : "");
    printf(" ones=%" PRId64 " lam=%" PRId64 "\n", ones, lam);
    return 0;
}
