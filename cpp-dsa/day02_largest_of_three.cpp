#include <iostream>
using namespace std;

int main() {
int a , b , c;
cin >> a >> b >> c;
if (a > b && a > c) {
    cout << a << " is largest" << endl;

}
else if (b > a && b > c){
    cout << b << "  is largest" << endl;
}
else if (c > a && c >b){
    cout << c << " is largest" << endl;
}
else {
  cout << "all numbers are equal" << endl;
}
}

