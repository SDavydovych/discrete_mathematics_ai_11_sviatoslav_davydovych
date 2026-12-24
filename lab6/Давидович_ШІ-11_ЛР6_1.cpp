#include <bits/stdc++.h>

using namespace std;

ofstream outFile("Combinations.txt");

void printInfo(int *comb, int r);

long long factorial(int n){
    long long res = 1;
    for (long long i = 1; i<=n; i++){
        res*=i;
    }
    return res;
}

void next_p(int *comb, int r){
    int i = r-1;
    while (i>0 && comb[i]<comb[i-1]) i--;
    i--;
    int j = r-1;
    while (comb[j]<comb[i]) j--;
    swap(comb[i], comb[j]);
    reverse(comb+i+1, comb+r);
}

void printComb(int *comb, int r){
    outFile << "{";
    for (int i = 0; i<r; i++){
        outFile << comb[i] << ((i==r-1) ? "} " : ", ");
    }
}

void printAllCombinations(int* comb, int r){
    int temp[r];
    copy(comb, comb+r, temp);
    long long sequenceCount = factorial(r);
    
    printInfo(comb, r);
    printComb(comb, r);
    for (long long j = 0; j<sequenceCount-1; j++){
        next_p(temp, r);
        printComb(temp, r);
        if((j+1)%4==3) outFile <<"\n";
    }
    outFile << "\n";
}

void printInfo(int *comb, int r){
    outFile << "r = " << r << "; S = {";
    for (int i = 0; i<r; i++){
        outFile << comb[i] << ((i==r-1) ? "}:\n" : ", ");
    }
}

int main(){
    if (!outFile.is_open()) return 1;

    int n;
    cout << "Введіть число n: ";
    cin >> n;
    if (n>=10) {cout << "Завелике число"; return 0;}

    int r = 1;

    outFile << "Побудова сполук без повторень:\n";
    while (r<=n){
        int comb[r];
        for (int i = 1; i<=r; i++){
            comb[i-1] = i;
        }
        printAllCombinations(comb, r);
        while (comb[0]!=n-r+1 || comb[r-1]!=n){
            int pos = r-1;
            while (comb[pos]==n-r+1+pos) pos--;
            int floor = comb[pos];
            while(pos<r){
                comb[pos++]=++floor;
            }
            printAllCombinations(comb, r);
        }
        outFile << "\n";
        r++;
    }

    return 0;
}