#include <iostream>
#include <algorithm>
using namespace std;
int main() {
    int n;
    cout << "Enter number of elements: ";
    cin >> n;
    double arr[n];
    cout << "Enter elements:\n";
    for (int i = 0; i < n; i++) {
        cin >> arr[i];
    }
    sort(arr, arr + n);
    double minimum = arr[0];
    double maximum = arr[n - 1];
    double q1, q2, q3;
    if (n % 2 == 0)
        q2 = (arr[n / 2 - 1] + arr[n / 2]) / 2.0;
    else
        q2 = arr[n / 2];
    int mid = n / 2;
    if (mid % 2 == 0)
        q1 = (arr[mid / 2 - 1] + arr[mid / 2]) / 2.0;
    else
        q1 = arr[mid / 2];
    int start = (n + 1) / 2;
    int upperSize = n - start;
    if (upperSize % 2 == 0)
        q3 = (arr[start + upperSize / 2 - 1] +
              arr[start + upperSize / 2]) / 2.0;
    else
        q3 = arr[start + upperSize / 2];
    double iqr = q3 - q1;
    double lowerFence = q1 - 1.5 * iqr;
    double upperFence = q3 + 1.5 * iqr;
    cout << "\nFive Number Summary:\n";
    cout << "Minimum = " << minimum << endl;
    cout << "Q1 = " << q1 << endl;
    cout << "Median = " << q2 << endl;
    cout << "Q3 = " << q3 << endl;
    cout << "Maximum = " << maximum << endl;
    cout << "\nIQR = " << iqr << endl;
    cout << "Lower Fence = " << lowerFence << endl;
    cout << "Upper Fence = " << upperFence << endl;
    cout << "\nOutliers:\n";
    bool found = false;
    for (int i = 0; i < n; i++) {
        if (arr[i] < lowerFence || arr[i] > upperFence) {
            cout << arr[i] << " ";
            found = true;
        }
    }
    if (!found)
        cout << "No outliers";
    return 0;
}
