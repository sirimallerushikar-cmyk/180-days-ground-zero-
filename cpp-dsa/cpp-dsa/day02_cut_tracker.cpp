#include <iostream>
using namespace std;

int main() {
int weight;
cin >> weight;

if (weight <=70) {
  cout << "goal reached"<< endl;
}
else if (weight > 70 && weight <= 80) {
  cout << "finally under the 80 kgs "<< endl;
}
else {
  cout << "keep grinding"<< endl;
}
}
