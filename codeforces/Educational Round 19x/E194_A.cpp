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

void solve() {
  int n;
  cin >> n;
  vi v(n);
  int t = 0;
  for (int &x : v)
    cin >> x;
  for (int i = 1; i < n - 1; i++)
    t += v[i] == 0;
  int r = 0;
  if (v[0]) {
    if (t)
      t--, r++;
    else {
      cout << "-1\n";
      return;
    }
  }
  if (v[n - 1]) {
    if (t)
      t--, r++;
    else {
      cout << "-1\n";
      return;
    }
  }
  cout << r << endl;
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
