// All graphs against all partial orders of sizes six and seven.
// Compile with clang++ or g++ -std=c++17 -O3. No input files are used.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>

#ifdef NDEBUG
#error Keep assertions enabled.
#endif

using Mask = unsigned;
using Wide = __int128;
using Count = std::int64_t;
using Perm = std::array<int, 7>;

struct Term {
    Mask support, odd;
    int sign;
    bool sixth;
};
struct Order {
    Perm position;
    Mask inversions;
};
struct Coefficients {
    std::int32_t c = 0, d = 0;
};

struct Search {
    int n;
    Mask limit = 1, edge[7][7]{};
    std::vector<Term> terms;
    std::vector<Order> orders;
    std::vector<unsigned char> seen;
    std::vector<Coefficients> sums;
    Count reps = 0, chain_reps = 0, zero = 0, failing_reps = 0;
    std::array<Count,22> negative{};

    explicit Search(int size) : n(size) {
        for (int i = 0; i < n; ++i)
            for (int j = i+1; j < n; ++j) {
                edge[i][j] = edge[j][i] = limit;
                limit *= 2;
            }
        seen.resize(limit);
        sums.resize(limit);
        Perm p{};
        std::iota(p.begin(), p.end(), 0);
        do {
            Mask inv = 0, support = 0, odd = 0;
            int moved = 0, descents = 0;
            for (int i = 0; i < n; ++i) {
                for (int j = i+1; j < n; ++j)
                    if (p[i] > p[j]) inv |= edge[i][j];
                if (i != p[i]) {
                    ++moved;
                    if (i > p[i]) ++descents;
                    support |= edge[i][p[i]];
                    odd ^= edge[i][p[i]];
                }
            }
            // Use p first as a rank function, then as a determinant permutation.
            orders.push_back({p,inv});
            if (moved == 4 || moved == 6) {
                int parity = (__builtin_popcount(inv) + descents) % 2;
                terms.push_back({support,odd,parity ? -1 : 1,moved == 6});
            }
        } while (std::next_permutation(p.begin(),p.begin()+n));
    }

    bool transitive(Mask P) const {
        for (int i = 0; i < n; ++i)
            for (int j = i+1; j < n; ++j) if (P & edge[i][j])
                for (int k = j+1; k < n; ++k)
                    if ((P & edge[j][k]) && !(P & edge[i][k])) return false;
        return true;
    }

    bool one_chain(Mask P) const {
        Mask vertices = 0;
        for (int i = 0; i < n; ++i)
            for (int j = i+1; j < n; ++j)
                if (P & edge[i][j]) vertices |= (1u << i) | (1u << j);
        int k = __builtin_popcount(vertices);
        return __builtin_popcount(P) == k*(k-1)/2;
    }

    void mark_relabellings(Mask P, const Perm& p) {
        Mask forward = 0, dual = 0;
        for (int i = 0; i < n; ++i)
            for (int j = i+1; j < n; ++j) if (P & edge[i][j]) {
                assert(p[i] < p[j]);
                forward |= edge[p[i]][p[j]];
                dual |= edge[n-1-p[j]][n-1-p[i]];
            }
        seen[forward] = seen[dual] = 1;
    }

    void evaluate(Mask P) {
        ++reps;
        bool chain = one_chain(P);
        if (chain) ++chain_reps;
        std::fill(sums.begin(), sums.end(), Coefficients{});
        Count a = 0;
        for (const auto& order : orders) if (!(order.inversions & P)) {
            ++a;
            mark_relabellings(P,order.position);
            for (const auto& t : terms) {
                bool flip = __builtin_parity(order.inversions & t.odd);
                auto& s = sums[t.support];
                (t.sixth ? s.d : s.c) += flip ? -t.sign : t.sign;
            }
        }
        assert(a > 0 && seen[P]);
        // Subset sums give c and d for every graph simultaneously.
        for (Mask bit = 1; bit < limit; bit *= 2)
            for (Mask base = 0; base < limit; base += 2*bit)
                for (Mask j = base; j < base+bit; ++j) {
                    sums[j+bit].c += sums[j].c;
                    sums[j+bit].d += sums[j].d;
                }

        bool failed = false;
        for (Mask G = 0; G < limit; ++G) {
            const Count m = __builtin_popcount(G);
            const Count c = sums[G].c, d = sums[G].d;
            assert(c >= 0 && d >= 0);
            const Count u = a*m*m - 3*c;
            const Count v = 2*a*m*m*m - 9*m*c + 27*d;
            const Wide test = Wide(4)*u*u*u - Wide(a)*v*v;
            if (test == 0) ++zero;
            if (test < 0) {
                ++negative[m];
                failed = true;
                assert(n == 7 && m >= 11 && !chain);
            }
        }
        if (failed) ++failing_reps;
    }

    void run() {
        for (Mask P = 0; P < limit; ++P)
            if (!seen[P] && transitive(P)) evaluate(P);
        Count bad = std::accumulate(negative.begin(),negative.end(),Count(0));
        std::cout << "n = " << n << ", representatives = " << reps
                  << ", including one-chain cases = " << chain_reps << '\n'
                  << "pairs = " << reps*limit << ", zero = " << zero
                  << ", negative = " << bad << ", failing orders = " << failing_reps << '\n';
        for (int m = 0; m <= 21; ++m) if (negative[m])
            std::cout << "  edges = " << m << ", negative = " << negative[m] << '\n';
    }
};

int main() {
    Search(6).run();
    Search(7).run();
}
