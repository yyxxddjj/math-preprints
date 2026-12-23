/* Independent MPFR+GMP verification of the top two regimes (j = 562646 and j = 764710)
   of the norm-7 order-6 family u_n(K) = 14^n [K n (1 - Re(rho^n)) - Im(rho^n)/sqrt(3)],
   rho = (11 + 5i sqrt(3))/14, using outward-rounded arccos(11/14)/(2*pi) and exact
   block-Euclidean integer updates on both endpoints.

   Build: cc -O2 verify_top2_mpfr.c -lmpfr -lgmp -o verify_top2_mpfr
   Note: Finite certificate up to q_764710 only; makes no claim about later quotients. */
#include <stdio.h>
#include <stdlib.h>
#include <limits.h>
#include <gmp.h>
#include <mpfr.h>

enum { BITS = 2750000 };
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

static void init(pair *r, word x, word y) {
    mpz_init_set_ui(r->x, x);
    mpz_init_set_ui(r->y, y);
}
static void clear(pair *r) { mpz_clears(r->x, r->y, NULL); }

/* Let D = 2^BITS. Lower and upper endpoints are integers divided by D.
   Because arccos is decreasing, lower rounding uses upper rounding for 11/14 and pi. */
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

/* Apply a block of candidate Euclidean steps as an exact unimodular matrix.
   Checking that the final pair is strictly positive and strictly decreasing certifies
   every quotient in the block by reverse induction. */
static void step(pair *r, word a, word b, word c, word d, int sign) {
    mpz_t u, v;
    mpz_inits(u, v, NULL);
    mpz_mul_ui(u, r->x, a);
    mpz_mul_ui(v, r->y, d);
    if (sign == 0) {
        mpz_addmul_ui(u, r->y, b);
        mpz_addmul_ui(v, r->x, c);
    } else {
        mpz_submul_ui(u, r->y, b);
        mpz_submul_ui(v, r->x, c);
        if (sign < 0) { mpz_neg(u, u); mpz_neg(v, v); }
        if (mpz_sgn(v) <= 0 || mpz_cmp(u, v) <= 0) {
            fputs("Endpoint failed exact block-Euclidean certification\n", stderr);
            exit(2);
        }
    }
    mpz_swap(u, r->x);
    mpz_swap(v, r->y);
    mpz_clears(u, v, NULL);
}

/* Enclose 10^16 * pi * sqrt(3) using outward MPFR rounding. */
static word scaled_constant(mpfr_rnd_t dir) {
    mpfr_t x, y;
    mpfr_inits2(200, x, y, (mpfr_ptr)0);
    mpfr_const_pi(x, dir);
    mpfr_sqrt_ui(y, 3, dir);
    mpfr_mul(x, x, y, dir);
    mpfr_mul_ui(x, x, 10000000000000000UL, dir);
    word z = mpfr_get_ui(x, dir);
    mpfr_clears(x, y, (mpfr_ptr)0);
    return z;
}

/* At even index j, y = 2^BITS * (q_j*alpha - p_j). For q_j >= 2^49, cos(pi*Delta_j) > 1 - 10^-12. */
static void certify(const pair *lo, const pair *hi, const pair *q,
                    int index, word best) {
    const word factor = 1000000000000000000UL;
    mpz_t v;
    mpz_init(v);
    mpz_mul(v, lo->y, q->y);
    mpz_mul_ui(v, v, factor);
    mpz_fdiv_q_2exp(v, v, BITS);
    if (!mpz_fits_ulong_p(v)) exit(2);
    word l = mpz_get_ui(v);
    mpz_mul(v, hi->y, q->y);
    mpz_mul_ui(v, v, factor);
    mpz_cdiv_q_2exp(v, v, BITS);
    if (!mpz_fits_ulong_p(v)) exit(2);
    word h = mpz_get_ui(v);
    mpz_clear(v);
    size_t bits = mpz_sizeinbase(q->y, 2);
    if (l == 0 || l > h || bits < 50 || (index % 2) != 0) exit(2);
    const word pl = scaled_constant(MPFR_RNDD), ph = scaled_constant(MPFR_RNDU);
    if (pl != 54413980927026535UL || ph != pl + 1) exit(3);
    const word div = 10000000000000000UL;
    wide scale = (wide)div * factor;
    word kmin = (word)(((wide)(best + 2) * div) / pl + 1);
    word kmax = (word)((scale - scale / 1000000000000UL) / ((wide)h * ph));
    word ceilingtest = (word)(scale / ((wide)l * pl));
    if (kmax != ceilingtest || kmax < kmin) exit(4);
    printf("index=%d max=%lu q_bits=%zu q_mod=%lu error_1e18=[%lu, %lu] K=[%lu, %lu]\n",
           index, best, bits, mpz_fdiv_ui(q->y, 1000000007UL), l, h, kmin, kmax);
}

int main(void) {
    _Static_assert(sizeof(word) * CHAR_BIT >= 64, "Requires 64-bit unsigned long");
    pair lo, hi, q;
    mpz_t t;
    mpz_init(t);
    endpoint(&lo, MPFR_RNDD);
    endpoint(&hi, MPFR_RNDU);
    if (mpz_cmp(lo.y, hi.y) >= 0) return 2;
    init(&q, 0, 1);
    word best = 0;
    int j = 0;
    int stops[] = {562646, 764710};
    for (int i = 0; i < 2; i++) {
        int LAST = stops[i];
        while (j < LAST) {
            size_t s = mpz_sizeinbase(lo.x, 2);
            if (s <= 128) return 2;
            wide u = prefix(t, lo.x, s - 126), v = prefix(t, lo.y, s - 126);
            word a = 1, b = 0, c = 0, d = 1;
            int cnt = 0;
            while (j < LAST && v > 0) {
                wide term = u / v;
                if (term == 0 || term > (((word)1 << 38) - b) / d) break;
                word k = (word)term;
                word e = a + k * c, f = b + k * d;
                wide rem = u % v;
                a = c; b = d; c = e; d = f; u = v; v = rem;
                ++cnt; ++j;
                if ((j % 2) == 1 && k > best) best = k;
            }
            if (!cnt) return 2;
            int sign = cnt % 2 ? -1 : 1;
            step(&lo, a, b, c, d, sign);
            step(&hi, a, b, c, d, sign);
            step(&q, a, b, c, d, 0);
        }
        certify(&lo, &hi, &q, j, best);
    }
    clear(&lo); clear(&hi); clear(&q); mpz_clear(t); mpfr_free_cache();
    return 0;
}
