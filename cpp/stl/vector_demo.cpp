#include <iostream>
#include <vector>

using namespace std;

int main() {

    vector<int> nums = {1, 2, 3};

    for(int n : nums) {
        cout << n << endl;
    }

    return 0;
}