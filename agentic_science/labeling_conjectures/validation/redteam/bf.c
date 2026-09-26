/* Independent brute-force enumerator (red-team test harness, not production code).
 * usage: bf sem|odd|grac|alpha
 * stdin lines:  <graph> [TAB <root> TAB <pred list, comma separated, -1 = none>]
 *   <graph> = parent array (1-based, root parent 0) or graph6.
 * Output per line: <graph> TAB total=<#labelings> constrained=<#labelings meeting root/pred constraints or -1>
 * Only definition-level pruning is used (labels distinct & in range, edge values distinct & admissible,
 * sem: current sum spread <= m-1).  alpha: graceful + threshold checked at the leaf.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MX 64
static int n, m, adj[MX][MX], eu[MX*MX], ev[MX*MX];
static int mode; /* 0 sem 1 odd 2 grac 3 alpha */
static int lo, hi;
static int order[MX], pos[MX];
static int lab[MX], usedL[512], usedV[512];
static long long total, constrained;
static int haveC, croot, cpred[MX];
static int earlier[MX][MX], nearlier[MX]; /* neighbours earlier in order */

static int parse(char *s) {
    n = m = 0; memset(adj, 0, sizeof adj);
    if (s[0] >= '0' && s[0] <= '9') {
        int par[MX + 1]; char *p = s, *e;
        while (1) { long v = strtol(p, &e, 10); if (e == p) break; par[++n] = (int)v; p = e; if (n >= MX) return 0; }
        for (int i = 1; i <= n; i++) if (par[i]) { int a = i - 1, b = par[i] - 1; if (b < 0 || b >= n || a == b || adj[a][b]) return 0; adj[a][b] = adj[b][a] = 1; }
    } else {
        n = s[0] - 63; const char *p = s + 1; int x = 0, bits = 0;
        for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) {
            if (!bits) { if (!*p) return 0; x = *p++ - 63; bits = 6; }
            bits--; if ((x >> bits) & 1) adj[i][j] = adj[j][i] = 1;
        }
    }
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (adj[i][j]) { eu[m] = i; ev[m] = j; m++; }
    return 1;
}

static int edgeval(int a, int b) { return mode == 0 ? a + b : (a > b ? a - b : b - a); }

static int check_leaf(void) {
    if (mode == 3) {
        int maxlow = -1, minhigh = 1 << 30;
        for (int e = 0; e < m; e++) {
            int a = lab[eu[e]], b = lab[ev[e]], l = a < b ? a : b, h = a < b ? b : a;
            if (l > maxlow) maxlow = l; if (h < minhigh) minhigh = h;
        }
        if (!(maxlow < minhigh)) return 0;
    }
    return 1;
}

static int meets_constraints(void) {
    if (mode == 0 && lab[croot] > (1 + n) / 2) return 0;
    if (mode == 1 && (lab[croot] & 1)) return 0;
    if (mode == 2 && lab[croot] > m / 2) return 0;
    if (mode == 3) { /* root's side must be the low side */
        int maxlow = -1; for (int e = 0; e < m; e++) { int a = lab[eu[e]], b = lab[ev[e]]; int l = a < b ? a : b; if (l > maxlow) maxlow = l; }
        if (lab[croot] > maxlow) return 0;
    }
    for (int w = 0; w < n; w++) if (cpred[w] >= 0 && !(lab[cpred[w]] < lab[w])) return 0;
    return 1;
}

static int mn, mxs;
static void rec(int k) {
    if (k == n) {
        if (!check_leaf()) return;
        total++;
        if (haveC && meets_constraints()) constrained++;
        return;
    }
    int v = order[k];
    for (int x = lo; x <= hi; x++) {
        if (usedL[x]) continue;
        int vals[MX], nv = 0, ok = 1, smn = mn, smx = mxs;
        for (int t = 0; t < nearlier[v] && ok; t++) {
            int u = earlier[v][t], d = edgeval(x, lab[u]);
            if (usedV[d]) { ok = 0; break; }
            for (int q = 0; q < nv; q++) if (vals[q] == d) ok = 0;
            if (!ok) break;
            if (mode == 1 && !(d & 1)) { ok = 0; break; }
            if ((mode == 2 || mode == 3) && (d < 1 || d > m)) { ok = 0; break; }
            if (mode == 0) { if (d < smn) smn = d; if (d > smx) smx = d; if (smx - smn > m - 1) { ok = 0; break; } }
            vals[nv++] = d;
        }
        if (!ok) continue;
        lab[v] = x; usedL[x] = 1; for (int q = 0; q < nv; q++) usedV[vals[q]] = 1;
        int omn = mn, omx = mxs; mn = smn; mxs = smx;
        rec(k + 1);
        mn = omn; mxs = omx;
        usedL[x] = 0; for (int q = 0; q < nv; q++) usedV[vals[q]] = 0; lab[v] = -1;
    }
}

int main(int argc, char **argv) {
    if (argc < 2) return 2;
    mode = !strcmp(argv[1], "sem") ? 0 : !strcmp(argv[1], "odd") ? 1 : !strcmp(argv[1], "grac") ? 2 : 3;
    static char line[1 << 16];
    while (fgets(line, sizeof line, stdin)) {
        size_t L = strlen(line); while (L && (line[L-1] == '\n' || line[L-1] == '\r')) line[--L] = 0;
        if (!L) continue;
        char *f2 = strchr(line, '\t'); haveC = 0;
        if (f2) {
            *f2++ = 0; char *f3 = strchr(f2, '\t'); if (!f3) return 3; *f3++ = 0;
            croot = atoi(f2); haveC = 1;
            char *p = f3; for (int i = 0; i < MX; i++) cpred[i] = -1;
            for (int i = 0; *p; i++) { cpred[i] = (int)strtol(p, &p, 10); if (*p == ',') p++; }
        }
        if (!parse(line)) { fprintf(stderr, "bad %s\n", line); return 1; }
        if (mode == 0) { lo = 1; hi = n; } else if (mode == 1) { lo = 0; hi = 2 * m - 1; } else { lo = 0; hi = m; }
        /* BFS order from vertex 0 (independent of labeler's root choice) */
        int seen[MX] = {0}, h = 0, t = 0; order[t++] = 0; seen[0] = 1;
        while (h < t) { int v = order[h++]; for (int w = 0; w < n; w++) if (adj[v][w] && !seen[w]) { seen[w] = 1; order[t++] = w; } }
        if (t != n) { printf("%s\tdisconnected\n", line); continue; }
        for (int i = 0; i < n; i++) pos[order[i]] = i;
        for (int v = 0; v < n; v++) { nearlier[v] = 0; for (int w = 0; w < n; w++) if (adj[v][w] && pos[w] < pos[v]) earlier[v][nearlier[v]++] = w; }
        memset(usedL, 0, sizeof usedL); memset(usedV, 0, sizeof usedV);
        for (int i = 0; i < n; i++) lab[i] = -1;
        total = constrained = 0; mn = 1 << 30; mxs = -1;
        if (mode == 0 && m == 0) { total = 1; constrained = 1; }
        else rec(0);
        printf("%s\ttotal=%lld constrained=%lld\n", line, total, haveC ? constrained : -1LL);
        fflush(stdout);
    }
    return 0;
}
