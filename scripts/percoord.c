/* Exhaustive bounded search for spectra on the faithful torus with a prescribed X-charge pattern.
   n variables (N = n+4), k fermions with odd X-charges t[0..k-1]; charges m[a][i] in [-B,B].
   Per coordinate i the k-vector r = (m[a][i])_a must satisfy
     (L1) sum r = n+1          (gravity)
     (L2) sum T_a r_a = 0      (T_a = (t_a^2-1)/8;  from sum t^2 m = sum m)
     (Q)  sum t_a r_a^2 = n+3
     (C)  sum r_a^3 = n+7
   n such vectors r^1..r^n are then combined subject to
     sum_a t_a r^i_a r^j_a = 1,  sum_a (r^i_a)^2 r^j_a = 1 (i != j),  sum_a r^i_a r^j_a r^k_a = 0,  sum_i r^i_a = 2 t_a.
   These are exactly: cubic anomaly N p3 + 3 p1 p2, gravitational anomaly (n+1)(1..1), and X-charges t_a.
   usage: percoord n k B  < patterns   (one pattern of k integers per line)                              */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define KMAX 16
#define NMAX 8
static int n, k, B;
static long t[KMAX], T[KMAX];
static int perm[KMAX];           /* reordered index -> original index */
static signed char *cand = NULL; static long ncand = 0, capcand = 0;
static int cur[KMAX];
static int twoLinear;            /* 1 if two independent linear equations are used */
static long maxcand = 4000000;

static void store(void) {
    if (ncand >= maxcand) return;
    if (ncand == capcand) { capcand = capcand ? 2 * capcand : 1024; cand = realloc(cand, capcand * KMAX); }
    for (int a = 0; a < k; a++) cand[ncand * KMAX + a] = (signed char)cur[a];
    ncand++;
}
static void rec(int d, long s1, long sT, long sQ, long sC) {
    int nfree = twoLinear ? k - 2 : k - 1;
    if (d == nfree) {
        if (twoLinear) {
            int p = k - 2, q = k - 1;
            long s = (n + 1) - s1, w = -sT;
            long num = w - T[p] * s, den = T[q] - T[p];
            if (num % den) return;
            long rq = num / den, rp = s - rq;
            if (rq < -B || rq > B || rp < -B || rp > B) return;
            if (sQ + t[p] * rp * rp + t[q] * rq * rq != n + 3) return;
            if (sC + rp * rp * rp + rq * rq * rq != n + 7) return;
            cur[p] = (int)rp; cur[q] = (int)rq; store();
        } else {
            int q = k - 1; long rq = (n + 1) - s1;
            if (rq < -B || rq > B) return;
            if (sT + T[q] * rq != 0) return;
            if (sQ + t[q] * rq * rq != n + 3) return;
            if (sC + rq * rq * rq != n + 7) return;
            cur[q] = (int)rq; store();
        }
        return;
    }
    for (int r = -B; r <= B; r++) {
        cur[d] = r;
        rec(d + 1, s1 + r, sT + T[d] * r, sQ + t[d] * r * r, sC + (long)r * r * r);
    }
}
static int sel[NMAX]; static long nsol = 0; static char *compat = NULL;
static void dfs(int depth, long start) {
    if (depth == n) {
        for (int a = 0; a < k; a++) { long s = 0; for (int i = 0; i < n; i++) s += cand[(long)sel[i] * KMAX + a]; if (s != 2 * t[a]) return; }
        nsol++;
        if (nsol <= 3) {
            printf("    SOLUTION (charges m_a, X-charge):");
            for (int a = 0; a < k; a++) { printf(" ("); for (int i = 0; i < n; i++) printf("%d%s", cand[(long)sel[i] * KMAX + a], i + 1 < n ? "," : ""); printf(";t=%ld)", t[a]); }
            printf("\n");
        }
        return;
    }
    for (long c = start; c < ncand; c++) {
        int ok = 1;
        for (int i = 0; i < depth && ok; i++) if (!compat[(long)sel[i] * ncand + c]) ok = 0;
        for (int i = 0; i < depth && ok; i++) for (int j = i + 1; j < depth && ok; j++) {
            long s = 0; for (int a = 0; a < k; a++) s += (long)cand[(long)sel[i] * KMAX + a] * cand[(long)sel[j] * KMAX + a] * cand[c * KMAX + a];
            if (s) ok = 0;
        }
        if (!ok) continue;
        sel[depth] = (int)c; dfs(depth + 1, c + 1);
    }
}
int main(int argc, char **argv) {
    n = atoi(argv[1]); k = atoi(argv[2]); B = atoi(argv[3]);
    long tin[KMAX]; long totalsol = 0, npat = 0, maxc = 0;
    while (1) {
        int got = 0; for (int a = 0; a < k; a++) if (scanf("%ld", &tin[a]) == 1) got++;
        if (got < k) break;
        npat++;
        /* choose two fermions with different T to be eliminated; put them last */
        long Tin[KMAX]; for (int a = 0; a < k; a++) Tin[a] = (tin[a] * tin[a] - 1) / 8;
        int p = -1, q = -1;
        for (int a = 0; a < k && p < 0; a++) for (int b = a + 1; b < k; b++) if (Tin[a] != Tin[b]) { p = a; q = b; break; }
        twoLinear = (p >= 0);
        int pos = 0;
        for (int a = 0; a < k; a++) if (!twoLinear || (a != p && a != q)) perm[pos++] = a;
        if (twoLinear) { perm[pos++] = p; perm[pos++] = q; }
        for (int a = 0; a < k; a++) { t[a] = tin[perm[a]]; T[a] = Tin[perm[a]]; }
        ncand = 0; rec(0, 0, 0, 0, 0);
        if (ncand > maxc) maxc = ncand;
        nsol = 0;
        if (ncand >= n) {
            compat = realloc(compat, ncand * ncand);
            for (long i = 0; i < ncand; i++) for (long j = 0; j < ncand; j++) {
                long s2 = 0, s3 = 0;
                for (int a = 0; a < k; a++) { long x = cand[i * KMAX + a], y = cand[j * KMAX + a]; s2 += t[a] * x * y; s3 += x * x * y; }
                compat[i * ncand + j] = (i != j && s2 == 1 && s3 == 1);
            }
            for (long i = 0; i < ncand; i++) for (long j = i + 1; j < ncand; j++) { char c = compat[i * ncand + j] && compat[j * ncand + i]; compat[i * ncand + j] = compat[j * ncand + i] = c; }
            dfs(0, 0);
        }
        if (nsol || argc > 4) {
            printf("pattern"); for (int a = 0; a < k; a++) printf(" %ld", tin[a]);
            printf(" : per-coordinate candidates %ld%s, solutions %ld\n", ncand, ncand >= maxcand ? " (CAPPED)" : "", nsol);
        }
        totalsol += nsol; fflush(stdout);
    }
    printf("n=%d (N=%d) k=%d fermions, |charge|<=%d: %ld patterns searched, max candidates per pattern %ld, total solutions (up to permutation of coordinates) %ld\n", n, n + 4, k, B, npat, maxc, totalsol);
    return 0;
}
