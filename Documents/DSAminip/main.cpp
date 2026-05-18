#include <iostream>
#include "graph.h"
#include "BFS.h"
#include "Dijkstra.h"
#include "BST.h"
#include "fraud.h"
#include "surgepricing.h"
#include "analytics.h"
#include "FileHandler.h"
#include "LinkedList.h"
#include "PriorityQueue.h"
#include "DP.h"

using namespace std;

int main() {

    // ================= GRAPH =================

    addEdge("Airport", "Mall", 5);

    addEdge("Mall", "Station", 3);

    addEdge("Station", "Office", 4);

    addEdge("Airport", "Office", 10);

    addEdge("Mall", "Hospital", 2);

    addEdge("Hospital", "VetClinic", 3);

    addEdge("VetClinic", "Cafe", 4);

    addEdge("Cafe", "University", 5);

    addEdge("Office", "University", 6);

    addEdge("Station", "Cafe", 2);

    // ================= BST =================

    BST drivers;

    drivers.addDriver({"Rahul", 5, 120});

    drivers.addDriver({"Priya", 4, 95});

    drivers.addDriver({"Aman", 3, 60});

    drivers.addDriver({"Sneha", 5, 150});

    drivers.addDriver({"Arjun", 4, 110});

    drivers.addDriver({"Karan", 3, 70});

    // ================= LINKED LIST =================

    LinkedList rides;

    rides.addRide("Rahul",
                  "Airport",
                  "Mall",
                  250);

    rides.addRide("Priya",
                  "Station",
                  "Office",
                  180);

    rides.addRide("Sneha",
                  "Hospital",
                  "Cafe",
                  320);

    rides.addRide("Arjun",
                  "VetClinic",
                  "University",
                  275);

    rides.addRide("Karan",
                  "Mall",
                  "Hospital",
                  150);

    // ================= PRIORITY QUEUE =================

    RideQueue requests;

    int choice;

    do {

        cout << "\n===== URBAN MOBILITY SYSTEM =====" << endl;

        cout << "1. Show City Graph" << endl;

        cout << "2. BFS Nearby Locations" << endl;

        cout << "3. Shortest Route" << endl;

        cout << "4. Driver Analytics" << endl;

        cout << "5. Surge Pricing" << endl;

        cout << "6. Fraud Detection" << endl;

        cout << "7. Save Ride Record" << endl;

        cout << "8. Show Drivers" << endl;

        cout << "9. Show Ride Records" << endl;

        cout << "10. DP Fibonacci" << endl;

        cout << "11. Add Ride Request" << endl;

        cout << "12. Process Ride Request" << endl;

        cout << "0. Exit" << endl;

        cout << "\nEnter Choice: ";

        cin >> choice;

        // ================= GRAPH =================

        if(choice == 1) {

            showGraph();
        }

        // ================= BFS =================

        else if(choice == 2) {

            string start;

            cout << "Enter Starting Location: ";

            cin >> start;

            BFS(start);
        }

        // ================= DIJKSTRA =================

        else if(choice == 3) {

            string source;

            cout << "Enter Source Location: ";

            cin >> source;

            dijkstra(source);
        }

        // ================= ANALYTICS =================

        else if(choice == 4) {

            analytics();
        }

        // ================= SURGE PRICING =================

        else if(choice == 5) {

            double demand, supply;

            cout << "Enter Demand: ";

            cin >> demand;

            cout << "Enter Supply: ";

            cin >> supply;

            surgePricing(demand, supply);
        }

        // ================= FRAUD DETECTION =================

        else if(choice == 6) {

            double amount;

            cout << "Enter Ride Amount: ";

            cin >> amount;

            detectFraud(amount);
        }

        // ================= TXT FILE =================

        else if(choice == 7) {

            string name, from, to;

            double amount;

            cout << "Rider Name: ";

            cin >> name;

            cout << "From: ";

            cin >> from;

            cout << "To: ";

            cin >> to;

            cout << "Amount: ";

            cin >> amount;

            saveRideRecord(name,
                           from,
                           to,
                           amount);
        }

        // ================= BST =================

        else if(choice == 8) {

            drivers.showDrivers();
        }

        // ================= LINKED LIST =================

        else if(choice == 9) {

            rides.showRides();
        }

        // ================= DP =================

        else if(choice == 11) {

    string rider, from, to;

    int priority;

    // ================= RIDER LIST =================

    cout << "\n===== AVAILABLE RIDERS =====\n";

    cout << "1. Rahul\n";
    cout << "2. Priya\n";
    cout << "3. Aman\n";
    cout << "4. Sneha\n";
    cout << "5. Arjun\n";
    cout << "6. Karan\n";

    cout << "\nEnter Rider Name: ";

    cin >> rider;

    // ================= LOCATION LIST =================

    cout << "\n===== AVAILABLE LOCATIONS =====\n";

    cout << "Airport\n";
    cout << "Mall\n";
    cout << "Station\n";
    cout << "Office\n";
    cout << "Hospital\n";
    cout << "VetClinic\n";
    cout << "Cafe\n";
    cout << "University\n";

    // ================= SOURCE =================

    cout << "\nEnter From Location: ";

    cin >> from;

    // ================= DESTINATION =================

    cout << "Enter Destination Location: ";

    cin >> to;

    // ================= PRIORITY =================

    cout << "Priority (Higher number = Higher Priority): ";

    cin >> priority;

    requests.addRequest(rider,
                        from,
                        to,
                        priority);

    cout << "\nRide Request Added Successfully!\n";
}

        // ================= PRIORITY QUEUE =================

        else if(choice == 11) {

            string rider, from, to;

            int priority;

            cout << "Rider Name: ";

            cin >> rider;

            cout << "From: ";

            cin >> from;

            cout << "To: ";

            cin >> to;

            cout << "Priority (Higher number = Higher Priority): ";

            cin >> priority;

            requests.addRequest(rider,
                                from,
                                to,
                                priority);
        }

        else if(choice == 12) {

            requests.processRequest();
        }

        else if(choice == 0) {

            cout << "Exiting Program..." << endl;
        }

        else {

            cout << "Invalid Choice" << endl;
        }

    } while(choice != 0);

    return 0;
}