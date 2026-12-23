/* Independent MPFR+GMP verification of ALL 18 rows of first_negative_table.csv
   using arccos(11/14)/(2*pi) with outward rounding and exact block Euclid verification. */
#include <stdio.h>
#include <stdlib.h>
#include <limits.h>
#include <gmp.h>
#include <mpfr.h>

enum { BITS = 2750000, LAST = 764710 };
typedef unsigned long word;
typedef __uint128_t wide;
typedef struct { mpz_t x, y; } pair;

static wide prefix(mpz_t buffer, const mpz_t v, size_t shift) {
    wide result = 0;
    mpz_fdiv_q_2exp(buffer, v, shift);
    if (mpz_sizeinbase(buffer, 2) > 128) exit(2);
    mpz_export(&result, NULL, 1, sizeof(result), 0, 0, buffer);
    return result;
}
static void init(pair *r, word x, word y) { mpz_init_set_ui(r->x, x); mpz_init_set_ui(r->y, y); }
static void clear(pair *r) { mpz_clears(r->x, r->y, NULL); }

static void endpoint(pair *r, mpfr_rnd_t rnd) {
    mpfr_rnd_t opp = rnd == MPFR_RNDD ? MPFR_RNDU : MPFR_RNDD;
    mpfr_t z, pi;
    mpfr_inits2(BITS + 64, z, pi, (mpfr_ptr)0);
    mpfr_set_ui(z, 11, opp);
    mpfr_div_ui(z, z, 14, opp);
    mpfr_acos(z, z, rnd);
    mpfr_const_pi(pi, opp);
    mpfr_div(z, z, pi, rnd);
    mpfr_mul_2ui(z, z, BITS - 1, rnd);
    init(r, 1, 0);
    mpz_mul_2exp(r->x, r->x, BITS);
    mpfr_get_z(r->y, z, rnd);
    mpfr_clears(z, pi, (mpfr_ptr)0);
}

static void step(pair *r, word a, word b, word c, word d, int sign) {
    mpz_t u, v;
    mpz_inits(u, v, NULL);
    mpz_mul_ui(u, r->x, a); mpz_mul_ui(v, r->y, d);
    if (sign == 0) {
        mpz_addmul_ui(u, r->y, b); mpz_addmul_ui(v, r->x, c);
    } else {
        mpz_submul_ui(u, r->y, b); mpz_submul_ui(v, r->x, c);
        if (sign < 0) { mpz_neg(u, u); mpz_neg(v, v); }
        if (mpz_sgn(v) <= 0 || mpz_cmp(u, v) <= 0) {
            fprintf(stderr, "Block Euclidean check failed\n"); exit(2);
        }
    }
    mpz_swap(u, r->x); mpz_swap(v, r->y); mpz_clears(u, v, NULL);
}

static word scaled_constant(mpfr_rnd_t dir) {
    mpfr_t x, y;
    mpfr_inits2(200, x, y, (mpfr_ptr)0);
    mpfr_const_pi(x, dir);
    mpfr_sqrt_ui(y, 3, dir);
    mpfr_mul(x, x, y, dir); mpfr_mul_ui(x, x, 10000000000000000UL, dir);
    word z = mpfr_get_ui(x, dir);
    mpfr_clears(x, y, (mpfr_ptr)0);
    return z;
}

/* Compute exact floor(T_j) at even index j where lo->y = 2^BITS (q_j alpha_lo - p_j)
   and hi->y = 2^BITS (q_j alpha_hi - p_j). Uses rigorous tan(pi Delta) bounds. */
static word exact_threshold(const pair *lo, const pair *hi, const pair *q, int j, word pl, word ph) {
    if (j == 0) return 1; /* T_0 = 5/3 */
    const word scale = 10000000000000000UL; /* 10^16 */
    /* lo_prod = 2^BITS * q_j * (q_j alpha_lo - p_j) = q->y * lo->y */
    /* hi_prod = 2^BITS * q_j * (q_j alpha_hi - p_j) = q->y * hi->y */
    mpz_t lo_p, hi_p, num, den, q2, M, fl_lo, fl_hi;
    mpz_inits(lo_p, hi_p, num, den, q2, M, fl_lo, fl_hi, NULL);
    mpz_mul(lo_p, q->y, lo->y);
    mpz_mul(hi_p, q->y, hi->y);
    if (mpz_sgn(lo_p) <= 0 || mpz_cmp(lo_p, hi_p) > 0) exit(5);

    /* upper bound on T_j: 1/(sqrt(3) q_j tan(pi Delta)) < 1/(pi sqrt(3) q_j Delta)
       = 2^BITS * 10^16 / (pi*sqrt(3)*10^16 * lo_p / 2^BITS * 2^BITS) = (2^BITS * 10^16) / (pl * lo_p) */
    mpz_set_ui(num, scale);
    mpz_mul_2exp(num, num, BITS);
    mpz_mul_ui(den, lo_p, pl);
    mpz_fdiv_q(fl_hi, num, den);

    /* lower bound on T_j: cos(pi Delta) > 1 - (pi^2/2) Delta^2 > 1 - 5/q^2 > 1 - 8/q^2
       (since Delta < 1/q and pi^2/2 < 5). Let M = min(q^2, 10^18). */
    mpz_mul(q2, q->y, q->y);
    mpz_set_ui(M, 1000000000000000000UL);
    if (mpz_cmp(q2, M) < 0) mpz_set(M, q2);
    if (mpz_cmp_ui(M, 9) < 0) {
        /* For very small q (not reached except j=0,2,4 where q_2>=2), compute with MPFR directly */
        mpfr_t dlo, dhi, pi, s3, t1, t2;
        mpfr_inits2(256, dlo, dhi, pi, s3, t1, t2, (mpfr_ptr)0);
        mpfr_set_z(dlo, lo->y, MPFR_RNDD); mpfr_div_2ui(dlo, dlo, BITS, MPFR_RNDD);
        mpfr_set_z(dhi, hi->y, MPFR_RNDU); mpfr_div_2ui(dhi, dhi, BITS, MPFR_RNDU);
        mpfr_const_pi(pi, MPFR_RNDU); mpfr_mul(t1, dhi, pi, MPFR_RNDU); mpfr_tan(t1, t1, MPFR_RNDU);
        mpfr_sqrt_ui(s3, 3, MPFR_RNDU); mpfr_mul(t1, t1, s3, MPFR_RNDU);
        mpfr_mul_z(t1, t1, q->y, MPFR_RNDU); mpfr_ui_div(t1, 1, t1, MPFR_RNDD);
        mpfr_const_pi(pi, MPFR_RNDD); mpfr_mul(t2, dlo, pi, MPFR_RNDD); mpfr_tan(t2, t2, MPFR_RNDD);
        mpfr_sqrt_ui(s3, 3, MPFR_RNDD); mpfr_mul(t2, t2, s3, MPFR_RNDD);
        mpfr_mul_z(t2, t2, q->y, MPFR_RNDD); mpfr_ui_div(t2, 1, t2, MPFR_RNDU);
        mpfr_get_z(fl_lo, t1, MPFR_RNDD);
        mpfr_get_z(fl_hi, t2, MPFR_RNDD);
        mpfr_clears(dlo, dhi, pi, s3, t1, t2, (mpfr_ptr)0);
    } else {
        mpz_sub_ui(num, M, 8);
        mpz_mul_ui(num, num, scale);
        mpz_mul_2exp(num, num, BITS);
        mpz_mul(den, hi_p, M);
        mpz_mul_ui(den, den, ph);
        mpz_fdiv_q(fl_lo, num, den);
    }
    if (mpz_cmp(fl_lo, fl_hi) != 0) {
        fprintf(stderr, "Interval straddles integer at j=%d: [%lu, %lu]\n", j, mpz_get_ui(fl_lo), mpz_get_ui(fl_hi));
        exit(6);
    }
    word res = mpz_get_ui(fl_lo);
    mpz_clears(lo_p, hi_p, num, den, q2, M, fl_lo, fl_hi, NULL);
    return res;
}

int main(void) {
    pair lo, hi, q; mpz_t t;
    mpz_init(t); endpoint(&lo, MPFR_RNDD); endpoint(&hi, MPFR_RNDU);
    if (mpz_cmp(lo.y, hi.y) >= 0) return 2;
    init(&q, 0, 1);
    const word pl = scaled_constant(MPFR_RNDD), ph = scaled_constant(MPFR_RNDU);
    const word scale = 10000000000000000UL;

    word hit = 0;
    int j = 0;
    printf("K_min,K_max,index,q_binary_digits,q_mod_1000000007\n");
    /* Check j = 0 */
    {
        word th = exact_threshold(&lo, &hi, &q, 0, pl, ph);
        if (th > hit) {
            printf("%lu,%lu,%d,%zu,%lu\n", hit + 1, th, 0, mpz_sizeinbase(q.y, 2), mpz_fdiv_ui(q.y, 1000000007UL));
            hit = th;
        }
    }

    while (j < LAST) {
        size_t s = mpz_sizeinbase(lo.x, 2);
        if (s <= 128) return 2;
        wide u = prefix(t, lo.x, s - 126), v = prefix(t, lo.y, s - 126);
        word a = 1, b = 0, c = 0, d = 1;
        int cnt = 0;
        /* Stop block whenever an odd partial quotient a_{j+1} could beat hit, or at LAST */
        while (j < LAST && v > 0) {
            wide term = u / v;
            if (term == 0 || term > (((word)1 << 38) - b) / d) break;
            word k = (word)term;
            /* At even j, k is a_{j+1}. If (k+2)*10^16 > (hit+1)*pl, we must check j BEFORE stepping past it! */
            if ((j % 2) == 0 && (wide)(k + 2) * scale > (wide)(hit + 1) * pl) {
                if (cnt > 0) break; /* flush current block first so we sit right at even j */
                /* Now we are right at even j with cnt == 0: certify j! */
                word th = exact_threshold(&lo, &hi, &q, j, pl, ph);
                if (th > hit) {
                    printf("%lu,%lu,%d,%zu,%lu\n", hit + 1, th, j, mpz_sizeinbase(q.y, 2), mpz_fdiv_ui(q.y, 1000000007UL));
                    hit = th;
                }
                /* Now proceed to step with this k */
            }
            word e = a + k * c, f = b + k * d;
            wide rem = u % v;
            a = c; b = d; c = e; d = f; u = v; v = rem; ++cnt; ++j;
        }
        if (!cnt) return 2;
        int sign = cnt % 2 ? -1 : 1;
        step(&lo, a, b, c, d, sign);
        step(&hi, a, b, c, d, sign);
        step(&q, a, b, c, d, 0);
    }
    /* Check j = LAST */
    {
        word th = exact_threshold(&lo, &hi, &q, LAST, pl, ph);
        if (th > hit) {
            printf("%lu,%lu,%d,%zu,%lu\n", hit + 1, th, LAST, mpz_sizeinbase(q.y, 2), mpz_fdiv_ui(q.y, 1000000007UL));
            hit = th;
        }
    }
    clear(&lo); clear(&hi); clear(&q); mpz_clear(t); mpfr_free_cache();
    return 0;
}
