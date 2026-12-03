// Independent F_7 check in the basis 1,zeta,...,zeta^5. Build and run with
// c++ -O2 -std=c++17 cube-pfaffian.cpp -o /tmp/cube-pfaffian && /tmp/cube-pfaffian
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>

using Word = std::array<int, 8>;
using Form = std::array<std::array<int, 18>, 18>;
constexpr int inverse[] = {0,1,4,5,2,3,6};
constexpr int columns = 352;
int mod(int x) { int r = x % 7; return r < 0 ? r + 7 : r; }

uint32_t state = 314159265;
uint32_t draw() {
    state ^= state << 13;
    state ^= state >> 17;
    state ^= state << 5;
    return state;
}

Form random_divisor() {
    Form form{};
    for (int i = 0; i < 3; ++i) for (int j = i; j < 3; ++j) {
        std::array<int, 7> lambda{};
        for (int k = 0; k < 6; ++k) {
            lambda[k] = draw() % 7;
            lambda[6] -= lambda[k]; // zeta^6 = -(1+...+zeta^5)
        }
        for (int a = 0; a < 6; ++a) for (int b = 0; b < 6; ++b) {
            if (i == j && a >= b) continue;
            int value = lambda[mod(a-b)];
            if (i == j) value -= lambda[mod(b-a)];
            int u = 6*i+a, v = 6*j+b;
            form[u][v] = mod(value);
            form[v][u] = mod(-value);
        }
    }
    return form;
}

// Pfaffian elimination by successive alternating Schur complements.
int pfaffian(const Form& form, const Word& word) {
    int mat[8][8]{};
    for (int i=0;i<8;++i) for (int j=0;j<8;++j) mat[i][j]=form[word[i]][word[j]];
    int result=1;
    for (int i=0;i<8;i+=2) {
        int j=i+1;
        while (j<8 && !mat[i][j]) ++j;
        if (j==8) return 0;
        if (j!=i+1) {
            std::swap(mat[j],mat[i+1]);
            for (auto &row : mat) std::swap(row[j],row[i+1]);
            result=-result;
        }
        int pivot=mat[i][i+1];
        result=mod(result*pivot);
        for (int a=i+2;a<8;++a) for (int b=a+1;b<8;++b) {
            mat[a][b]=mod(mat[a][b]+inverse[pivot]*(mat[i+1][a]*mat[i][b]-mat[i][a]*mat[i+1][b]));
            mat[b][a]=mod(-mat[a][b]);
        }
    }
    return result;
}

int main() {
    std::array<Form,columns> forms;
    for (auto &form : forms) form=random_divisor();
    std::vector<Word> words;
    for (int a=0;a<6;++a) for (int b=a+1;b<6;++b) for (int c=b+1;c<6;++c)
    for (int d=6;d<12;++d) for (int e=d+1;e<12;++e) for (int f=e+1;f<12;++f)
    for (int g=12;g<18;++g) for (int h=g+1;h<18;++h) words.push_back({a,b,c,d,e,f,g,h});
    for (size_t n=words.size();n>1;--n) std::swap(words[n-1],words[draw()%n]);
    std::array<std::array<int,columns>,columns> echelon{};
    int rank=0, pivots_product=1, examined=0;
    std::vector<int> pivot_order;
    for (const auto &word : words) {
        ++examined;
        std::array<int,columns> row;
        for (int j=0;j<columns;++j) row[j]=pfaffian(forms[j],word);
        for (int i=0;i<columns;++i) {
            int pivot=row[i];
            if (!pivot) continue;
            if (!echelon[i][i]) {
                pivots_product=mod(pivots_product*pivot);
                // Retain the sign of sorting the eventual pivot columns.
                for (int prev : pivot_order) if (prev>i) pivots_product=mod(-pivots_product);
                pivot_order.push_back(i);
                for (int j=i;j<columns;++j) echelon[i][j]=mod(row[j]*inverse[pivot]);
                ++rank;
                break;
            }
            for (int j=i;j<columns;++j) row[j]=mod(row[j]-pivot*echelon[i][j]);
        }
        if (rank==288) break;
    }
    std::cout << "prime=7 columns=" << columns << " rows_examined=" << examined
              << " rank=" << rank << " minor_with_sorted_columns=" << pivots_product << "\n";
    return rank==288 ? 0 : 1;
}
