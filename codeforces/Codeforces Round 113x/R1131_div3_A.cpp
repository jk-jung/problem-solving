#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <cstring>
#include <iostream>
#include <map>
#include <numeric>
#include <queue>
#include <set>
#include <stack>
#include <vector>

using namespace std;

typedef long long ll;
typedef pair<int, int> pi;
typedef vector<int> vi;

#define mp make_pair
#define pb push_back
#define F first
#define S second
#define ab(x) (((x) < 0) ? -(x) : (x))

map<char, int> c(string s) {
  map<char, int> r;
  for (char x : s)
    r[x]++;
  return r;
}
void solve() {
  int n, m;
  string a, b;
  cin >> n >> m >> a >> b;
  auto A = c(a);
  auto B = c(b);

  for (auto [x, y] : B)
    A[x] -= y;

  string r;
  for (auto [x, y] : A) {
    if (y == 0)
      continue;
    if (y != 1) {
      cout << "NO\n";
      return;
    }
    r += x;
  }
  cout << ("isx" == r ? "YES\n" : "NO\n");
}

int main() {
  ios_base::sync_with_stdio(false);
  cin.tie(nullptr);
  cout.tie(nullptr);

  int test_case;
  cin >> test_case;
  while (test_case--)
    solve();
}
