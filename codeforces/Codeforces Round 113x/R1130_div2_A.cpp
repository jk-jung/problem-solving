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

int n, k;
int f(vi v) {
  set<int> a;
  for (int i = 0; i < n - k + 1; i++) {
    a.insert(v[i]);
  }
  for (int i = 0;; i++) {
    if (!a.count(i))
      return i;
  }
}
void solve() {
  cin >> n >> k;
  vi v(n);
  for (int &x : v)
    cin >> x;

  pair<int, pi> r = mp(f(v), pi(1 << 30, -1));
  for (int i = 0; i < n; i++) {
    for (int j = i + 1; j < n; j++) {
      swap(v[i], v[j]);
      r = max(r, mp(f(v), pi(i, j)));
      swap(v[i], v[j]);
    }
  }
  if (r.S.F == (1 << 30)) {
    cout << "-1\n";
  } else {
    cout << r.S.F + 1 << " " << r.S.S + 1 << endl;
  }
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
