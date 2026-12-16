#include <iostream>
#include <cmath>
using namespace std;
struct Point {
    double x, y;
    int label;
};
double distance(Point a, Point b) {
    return sqrt(pow(a.x - b.x, 2) + pow(a.y - b.y, 2));
}
int main() {
    int n, k;
    cout << "Enter number of training points: ";
    cin >> n;
    Point arr[n];
    cout << "Enter x, y and class (0 or 1):\n";
    for (int i = 0; i < n; i++) {
        cin >> arr[i].x >> arr[i].y >> arr[i].label;
    }
    Point query;
    cout << "Enter the coordinates of the new point: ";
    cin >> query.x >> query.y;
    cout << "Enter value of K: ";
    cin >> k;
    if (k <= 0 || k > n) {
        cout << "Invalid value of K";
        return 0;
    }
    double dist[n];
    for (int i = 0; i < n; i++) {
        dist[i] = distance(arr[i], query);
    }
    int votes0 = 0, votes1 = 0;
    for (int i = 0; i < k; i++) {
        int minIndex = i;
        for (int j = i + 1; j < n; j++) {
            if (dist[j] < dist[minIndex]) {
                minIndex = j;
            }
        }
        swap(dist[i], dist[minIndex]);
        swap(arr[i], arr[minIndex]);
        if (arr[i].label == 0)
            votes0++;
        else
            votes1++;
    }
    cout << "\nNearest Neighbours:\n";
    for (int i = 0; i < k; i++) {
        cout << arr[i].x << " " << arr[i].y
             << " Class: " << arr[i].label << endl;
    }
    if (votes0 > votes1)
        cout << "\nPredicted Class: 0";
    else if (votes1 > votes0)
        cout << "\nPredicted Class: 1";
    else
        cout << "\nTie between the classes";
    return 0;
}
