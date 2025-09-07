#include<iostream>
#include<optional>
#include<vector>
#include<unordered_set>
#include<queue>

using namespace std;
// Definition for a singly-linked list.
struct ListNode {
    int val;
    ListNode *next;
    ListNode() : val(0), next(nullptr) {}
    ListNode(int x) : val(x), next(nullptr) {}
    ListNode(int x, ListNode *next) : val(x), next(next) {}
};

void printList(ListNode* head) {
    ListNode* current = head;
    while (current != nullptr) {
        std::cout << current->val << " -> ";
        current = current->next;
    }
    std::cout << "nullptr" << std::endl;
}

ListNode* createListFromVector(const std::vector<int>& vec) {
    
    if (vec.empty()) {
        return nullptr;
    }

    ListNode* head = new ListNode(vec[0]);
    ListNode* current = head;

    for (size_t i = 1; i < vec.size(); ++i) {
        current->next = new ListNode(vec[i]);
        current = current->next;
    }

    return head;
}

int main() {
    vector<int> myVector = {1, 2, 3, 4, 5};
    ListNode* myLinkedList = createListFromVector(myVector);
    printList(myLinkedList);
}