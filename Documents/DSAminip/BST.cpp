#include "BST.h"

BST::BST() {

    root = NULL;
}

BSTNode* BST::insert(BSTNode* node,
                     Driver d) {

    if(node == NULL)
        return new BSTNode(d);

    // SORT BY TRIPS COMPLETED

    if(d.trips < node->data.trips)
        node->left = insert(node->left, d);

    else
        node->right = insert(node->right, d);

    return node;
}

void BST::inorder(BSTNode* node) {

    if(node == NULL)
        return;

    inorder(node->right);

    cout << "\nDriver Name: "
         << node->data.name
         << endl;

    cout << "Rating: "
         << node->data.rating
         << endl;

    cout << "Trips Completed: "
         << node->data.trips
         << endl;

    inorder(node->left);
}

void BST::addDriver(Driver d) {

    root = insert(root, d);
}

void BST::showDrivers() {

    cout << "\n===== DRIVER ANALYTICS =====\n";

    inorder(root);
}