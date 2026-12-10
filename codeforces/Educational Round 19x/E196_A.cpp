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
  int a, b;
  cin >> a >> b;
  if (a * b < 0) {
    cout << ab(ab(a) - ab(b)) - (ab(a) != ab(b)) << endl;
  } else if (a * b == 0) {
    if (a == b)
      cout << 0 << endl;
    else
      cout << max(ab(a), ab(b)) - min(ab(a), ab(b)) - 1 << endl;

  } else {
    cout << max(ab(a), ab(b)) - min(ab(a), ab(b)) << endl;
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
