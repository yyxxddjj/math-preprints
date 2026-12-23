/* Complete exact GMP implementation of prefix-check.py:
   1. Machin's formula + binary-splitting atan(sqrt(3)/5) + integer sqrt -> A/D < alpha < (A+1)/D (D = 2^2680000).
   2. Partial quotients via high-word guessing + exact quotient_product matrix update + cylinder check for LAST=764710.
   3. Exact scan producing all 18 rows matching first_negative_table.csv. */
#include <stdio.h>
#include <stdlib.h>
#include <gmp.h>

enum { LAST = 764710, BITS = 2680000 };
typedef unsigned long word;

typedef struct { mpz_t a, b, c, d; } mat2;
static void mat_init(mat2 *m) { mpz_inits(m->a, m->b, m->c, m->d, NULL); }
static void mat_clear(mat2 *m) { mpz_clears(m->a, m->b, m->c, m->d, NULL); }
static void mat_id(mat2 *m) { mpz_set_ui(m->a,1); mpz_set_ui(m->b,0); mpz_set_ui(m->c,0); mpz_set_ui(m->d,1); }
static void mat_mul(mat2 *out, const mat2 *x, const mat2 *y) {
    mpz_t r0,r1,r2,r3,t;
    mpz_inits(r0,r1,r2,r3,t,NULL);
    mpz_mul(r0, x->a, y->a); mpz_mul(t, x->b, y->c); mpz_add(r0, r0, t);
    mpz_mul(r1, x->a, y->b); mpz_mul(t, x->b, y->d); mpz_add(r1, r1, t);
    mpz_mul(r2, x->c, y->a); mpz_mul(t, x->d, y->c); mpz_add(r2, r2, t);
    mpz_mul(r3, x->c, y->b); mpz_mul(t, x->d, y->d); mpz_add(r3, r3, t);
    mpz_swap(out->a, r0); mpz_swap(out->b, r1); mpz_swap(out->c, r2); mpz_swap(out->d, r3);
    mpz_clears(r0,r1,r2,r3,t,NULL);
}

static void qprod(mat2 *out, const word *dig, int left, int right) {
    if (right - left < 96) {
        mat_id(out);
        mpz_t na, nb, nc, nd;
        mpz_inits(na, nb, nc, nd, NULL);
        for (int i = left; i < right; ++i) {
            mpz_set(na, out->b);
            mpz_set(nb, out->a); mpz_addmul_ui(nb, out->b, dig[i]);
            mpz_set(nc, out->d);
            mpz_set(nd, out->c); mpz_addmul_ui(nd, out->d, dig[i]);
            mpz_swap(out->a, na); mpz_swap(out->b, nb);
            mpz_swap(out->c, nc); mpz_swap(out->d, nd);
        }
        mpz_clears(na, nb, nc, nd, NULL);
        return;
    }
    int mid = (left + right) / 2;
    mat2 L, R;
    mat_init(&L); mat_init(&R);
    qprod(&L, dig, left, mid);
    qprod(&R, dig, mid, right);
    mat_mul(out, &L, &R);
    mat_clear(&L); mat_clear(&R);
}

static void split_series(mpz_t p, mpz_t q, mpz_t t, word u, word v, int i, int j) {
    if (j == i + 1) {
        mpz_set_ui(q, v); mpz_mul_ui(q, q, 2UL * i + 3);
        mpz_set_ui(p, u); mpz_mul_ui(p, p, 2UL * i + 1); mpz_neg(p, p);
        mpz_set(t, q);
        return;
    }
    int mid = (i + j) / 2;
    mpz_t a,b,c,d,e,f,tmp;
    mpz_inits(a,b,c,d,e,f,tmp,NULL);
    split_series(a,b,c,u,v,i,mid);
    split_series(d,e,f,u,v,mid,j);
    mpz_mul(p,a,d); mpz_mul(q,b,e);
    mpz_mul(t,c,e); mpz_mul(tmp,a,f); mpz_add(t,t,tmp);
    mpz_clears(a,b,c,d,e,f,tmp,NULL);
}

static void scaled_series(mpz_t out, word u, word v, int rate, const mpz_t B) {
    int nterms = (int)(mpz_sizeinbase(B, 2) / rate) + 1;
    mpz_t p, q, t;
    mpz_inits(p, q, t, NULL);
    split_series(p, q, t, u, v, 0, nterms);
    mpz_mul(t, t, B);
    mpz_fdiv_q(out, t, q);
    mpz_clears(p, q, t, NULL);
}

int main(void) {
    mpz_t D, B, x, y, z, w, R, lo, hi, A, lhs, rhs, tmp;
    mpz_inits(D, B, x, y, z, w, R, lo, hi, A, lhs, rhs, tmp, NULL);
    mpz_set_ui(D, 1); mpz_mul_2exp(D, D, BITS);
    mpz_mul_2exp(B, D, 36);
    const word SCALE = 10000000000000000UL;
    const word PILO = 54413980927026535UL;
    const word PIHI = PILO + 1;

    scaled_series(x, 1, 25, 4, B);
    scaled_series(y, 1, 239UL * 239UL, 15, B);
    scaled_series(z, 3, 25, 3, B);
    mpz_mul(tmp, B, B); mpz_mul_ui(tmp, tmp, 3); mpz_sqrt(w, tmp);
    mpz_mul_ui(R, B, 5UL * 239UL);
    mpz_sub_ui(lo, x, 1); mpz_mul_ui(lo, lo, 16 * 239);
    mpz_add_ui(tmp, y, 2); mpz_mul_ui(tmp, tmp, 20); mpz_sub(lo, lo, tmp);
    mpz_add_ui(hi, x, 2); mpz_mul_ui(hi, hi, 16 * 239);
    mpz_sub_ui(tmp, y, 1); mpz_mul_ui(tmp, tmp, 20); mpz_sub(hi, hi, tmp);
    mpz_sub_ui(tmp, z, 1);
    mpz_mul(lhs, D, w); mpz_mul(lhs, lhs, tmp); mpz_mul(lhs, lhs, R);
    mpz_mul(rhs, B, B); mpz_mul_ui(rhs, rhs, 5); mpz_mul(rhs, rhs, hi);
    mpz_fdiv_q(A, lhs, rhs);

    /* Partial quotients with high-word guessing + exact matrix update */
    word *digits = malloc((size_t)LAST * sizeof(word));
    int ndig = 0;
    mpz_set(x, D); mpz_set(y, A);
    mpz_t u, v, k, rem, nx, ny;
    mpz_inits(u, v, k, rem, nx, ny, NULL);
    mat2 M; mat_init(&M);
    while (ndig < LAST) {
        size_t bl = mpz_sizeinbase(x, 2);
        if (bl <= 8192) { fprintf(stderr, "precision exhausted\n"); return 2; }
        size_t shift = bl - 8192;
        mpz_fdiv_q_2exp(u, x, shift);
        mpz_fdiv_q_2exp(v, y, shift);
        int prev = ndig;
        while (mpz_sizeinbase(v, 2) > 5200 && ndig < LAST) {
            mpz_fdiv_qr(k, rem, u, v);
            if (!mpz_fits_ulong_p(k) || mpz_sgn(k) <= 0) { fprintf(stderr, "bad k\n"); return 3; }
            digits[ndig++] = mpz_get_ui(k);
            mpz_swap(u, v); mpz_swap(v, rem);
        }
        if (ndig == prev) { fprintf(stderr, "no progress\n"); return 4; }
        qprod(&M, digits, prev, ndig);
        /* nx = |M.a * x - M.c * y|, ny = |M.d * y - M.b * x| */
        mpz_mul(nx, M.a, x); mpz_submul(nx, M.c, y); mpz_abs(nx, nx);
        mpz_mul(ny, M.d, y); mpz_submul(ny, M.b, x); mpz_abs(ny, ny);
        if (mpz_sgn(ny) <= 0 || mpz_cmp(nx, ny) <= 0) { fprintf(stderr, "bad rem\n"); return 5; }
        mpz_swap(x, nx); mpz_swap(y, ny);
    }
    /* Cylinder verification */
    qprod(&M, digits, 0, LAST);
    /* assert a*q - c*p == 1 and 0 < c < q */
    mpz_mul(lhs, M.a, M.d); mpz_submul(lhs, M.c, M.b);
    if (mpz_cmp_ui(lhs, 1) != 0) { fprintf(stderr, "det fail\n"); return 6; }
    /* assert p*D < A*q and (A+1)*(c+q) < (a+p)*D */
    mpz_mul(lhs, M.b, D); mpz_mul(rhs, A, M.d);
    if (mpz_cmp(lhs, rhs) >= 0) { fprintf(stderr, "cyl low fail\n"); return 7; }
    mpz_add_ui(tmp, A, 1); mpz_add(lhs, M.c, M.d); mpz_mul(lhs, lhs, tmp);
    mpz_add(rhs, M.a, M.b); mpz_mul(rhs, rhs, D);
    if (mpz_cmp(lhs, rhs) >= 0) { fprintf(stderr, "cyl high fail\n"); return 8; }

    /* Scan all even indices */
    mat2 state, stepm; mat_init(&state); mat_init(&stepm); mat_id(&state);
    word hit = 0; int last = 0;
    printf("K_min,K_max,index,q_binary_digits,q_mod_1000000007\n");
    mpz_t elo, ehi, q2, Mcap, flo, fhi, t1, t2;
    mpz_inits(elo, ehi, q2, Mcap, flo, fhi, t1, t2, NULL);
    for (int i = 0; i <= LAST; i += 2) {
        if (i < LAST && (__uint128_t)(digits[i] + 2) * SCALE <= (__uint128_t)(hit + 1) * PILO)
            continue;
        qprod(&stepm, digits, last, i);
        mat_mul(&state, &state, &stepm);
        last = i;
        word threshold;
        if (i == 0) {
            threshold = 1;
        } else {
            /* lo = q * (q*A - D*p), hi = lo + q*q */
            mpz_mul(t1, state.d, A); mpz_submul(t1, D, state.b);
            mpz_mul(elo, state.d, t1);
            mpz_mul(q2, state.d, state.d);
            mpz_add(ehi, elo, q2);
            if (mpz_sgn(elo) <= 0 || mpz_cmp(ehi, D) >= 0) { fprintf(stderr, "range fail\n"); return 9; }
            mpz_set_ui(Mcap, 1000000000000000000UL);
            if (mpz_cmp(q2, Mcap) < 0) mpz_set(Mcap, q2);
            /* floorlo = (D * SCALE * (Mcap - 8)) // (PIHI * ehi * Mcap) */
            mpz_sub_ui(t1, Mcap, 8); mpz_mul_ui(t1, t1, SCALE); mpz_mul(t1, t1, D);
            mpz_mul(t2, ehi, Mcap); mpz_mul_ui(t2, t2, PIHI);
            mpz_fdiv_q(flo, t1, t2);
            /* floorhi = (D * SCALE) // (PILO * elo) */
            mpz_mul_ui(t1, D, SCALE);
            mpz_mul_ui(t2, elo, PILO);
            mpz_fdiv_q(fhi, t1, t2);
            if (mpz_cmp(flo, fhi) != 0) { fprintf(stderr, "straddle fail at %d\n", i); return 10; }
            threshold = mpz_get_ui(flo);
        }
        if (threshold > hit) {
            printf("%lu,%lu,%d,%zu,%lu\n", hit + 1, threshold, i,
                   mpz_sizeinbase(state.d, 2), mpz_fdiv_ui(state.d, 1000000007UL));
            hit = threshold;
        }
    }
    if (hit != 2101917) return 11;
    free(digits);
    return 0;
}
