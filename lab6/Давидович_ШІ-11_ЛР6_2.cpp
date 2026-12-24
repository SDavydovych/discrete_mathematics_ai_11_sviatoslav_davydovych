#include <bits/stdc++.h>

using namespace std;
using ll = long long;

ll factorial(int n){
    ll res = 1;
    for (int i = 2; i<=n; i++){
        res*=i;
    }
    return res;
}
ll countComb(int n, int k){
    return factorial(n)/(factorial(k)*factorial(n-k));
}

int main(){
    ll N = 6;
    ll x, y;
    cout << "x = ";cin >> x;
    cout << "y = ";cin >> y;

    ll res = 0;
    for (int i = 0; i<=N; i++){
        ll j = N-i;
        res+=countComb(N, i)*pow(x, i)*pow(-y, j);
    }
    ll directRes = (ll)pow((x-y), N);
    cout << "| Обчислення за прямою формулою | " << directRes << " |\n";
    cout << "|-------------------------------|-"<< setfill('-') << setw(to_string(directRes).length()) << "" << "-|\n";
    cout << "| Обчислення через розклад      | " << res << " |\n";

    setfill(' ');
    cout << "x^6 + ";
    for (int i = 1; i<N; i++){
        ll j = N-i;
        cout << countComb(N, i) << "x^" << j << "*y^" << i << " + ";
    }
    cout << "y^6";
    return 0;
}