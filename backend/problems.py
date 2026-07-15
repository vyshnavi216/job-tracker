"""
Skill-mapped DSA problem list with accurate LeetCode numbers.
No LLM involved — consistent results every time.
"""

# ── Topic → Problems ────────────────────────────────────────────────────────

TOPIC_PROBLEMS = {
    "Arrays": [
        {"lc_number": "1",   "name": "Two Sum",                              "difficulty": "Easy",   "url": "https://leetcode.com/problems/two-sum/"},
        {"lc_number": "121", "name": "Best Time to Buy and Sell Stock",      "difficulty": "Easy",   "url": "https://leetcode.com/problems/best-time-to-buy-and-sell-stock/"},
        {"lc_number": "217", "name": "Contains Duplicate",                   "difficulty": "Easy",   "url": "https://leetcode.com/problems/contains-duplicate/"},
        {"lc_number": "169", "name": "Majority Element",                     "difficulty": "Easy",   "url": "https://leetcode.com/problems/majority-element/"},
        {"lc_number": "283", "name": "Move Zeroes",                          "difficulty": "Easy",   "url": "https://leetcode.com/problems/move-zeroes/"},
        {"lc_number": "53",  "name": "Maximum Subarray (Kadane's)",          "difficulty": "Medium", "url": "https://leetcode.com/problems/maximum-subarray/"},
        {"lc_number": "238", "name": "Product of Array Except Self",         "difficulty": "Medium", "url": "https://leetcode.com/problems/product-of-array-except-self/"},
        {"lc_number": "152", "name": "Maximum Product Subarray",             "difficulty": "Medium", "url": "https://leetcode.com/problems/maximum-product-subarray/"},
        {"lc_number": "15",  "name": "3Sum",                                 "difficulty": "Medium", "url": "https://leetcode.com/problems/3sum/"},
        {"lc_number": "11",  "name": "Container With Most Water",            "difficulty": "Medium", "url": "https://leetcode.com/problems/container-with-most-water/"},
        {"lc_number": "56",  "name": "Merge Intervals",                      "difficulty": "Medium", "url": "https://leetcode.com/problems/merge-intervals/"},
        {"lc_number": "48",  "name": "Rotate Image",                         "difficulty": "Medium", "url": "https://leetcode.com/problems/rotate-image/"},
        {"lc_number": "73",  "name": "Set Matrix Zeroes",                    "difficulty": "Medium", "url": "https://leetcode.com/problems/set-matrix-zeroes/"},
        {"lc_number": "54",  "name": "Spiral Matrix",                        "difficulty": "Medium", "url": "https://leetcode.com/problems/spiral-matrix/"},
        {"lc_number": "75",  "name": "Sort Colors (Dutch Flag)",             "difficulty": "Medium", "url": "https://leetcode.com/problems/sort-colors/"},
        {"lc_number": "31",  "name": "Next Permutation",                     "difficulty": "Medium", "url": "https://leetcode.com/problems/next-permutation/"},
        {"lc_number": "128", "name": "Longest Consecutive Sequence",         "difficulty": "Medium", "url": "https://leetcode.com/problems/longest-consecutive-sequence/"},
        {"lc_number": "42",  "name": "Trapping Rain Water",                  "difficulty": "Hard",   "url": "https://leetcode.com/problems/trapping-rain-water/"},
    ],

    "Strings": [
        {"lc_number": "242", "name": "Valid Anagram",                                    "difficulty": "Easy",   "url": "https://leetcode.com/problems/valid-anagram/"},
        {"lc_number": "125", "name": "Valid Palindrome",                                 "difficulty": "Easy",   "url": "https://leetcode.com/problems/valid-palindrome/"},
        {"lc_number": "13",  "name": "Roman to Integer",                                 "difficulty": "Easy",   "url": "https://leetcode.com/problems/roman-to-integer/"},
        {"lc_number": "3",   "name": "Longest Substring Without Repeating Characters",   "difficulty": "Medium", "url": "https://leetcode.com/problems/longest-substring-without-repeating-characters/"},
        {"lc_number": "424", "name": "Longest Repeating Character Replacement",          "difficulty": "Medium", "url": "https://leetcode.com/problems/longest-repeating-character-replacement/"},
        {"lc_number": "49",  "name": "Group Anagrams",                                   "difficulty": "Medium", "url": "https://leetcode.com/problems/group-anagrams/"},
        {"lc_number": "5",   "name": "Longest Palindromic Substring",                    "difficulty": "Medium", "url": "https://leetcode.com/problems/longest-palindromic-substring/"},
        {"lc_number": "647", "name": "Palindromic Substrings",                           "difficulty": "Medium", "url": "https://leetcode.com/problems/palindromic-substrings/"},
        {"lc_number": "394", "name": "Decode String",                                    "difficulty": "Medium", "url": "https://leetcode.com/problems/decode-string/"},
        {"lc_number": "76",  "name": "Minimum Window Substring",                         "difficulty": "Hard",   "url": "https://leetcode.com/problems/minimum-window-substring/"},
    ],

    "Linked Lists": [
        {"lc_number": "206", "name": "Reverse Linked List",              "difficulty": "Easy",   "url": "https://leetcode.com/problems/reverse-linked-list/"},
        {"lc_number": "21",  "name": "Merge Two Sorted Lists",           "difficulty": "Easy",   "url": "https://leetcode.com/problems/merge-two-sorted-lists/"},
        {"lc_number": "141", "name": "Linked List Cycle",                "difficulty": "Easy",   "url": "https://leetcode.com/problems/linked-list-cycle/"},
        {"lc_number": "876", "name": "Middle of the Linked List",        "difficulty": "Easy",   "url": "https://leetcode.com/problems/middle-of-the-linked-list/"},
        {"lc_number": "234", "name": "Palindrome Linked List",           "difficulty": "Easy",   "url": "https://leetcode.com/problems/palindrome-linked-list/"},
        {"lc_number": "19",  "name": "Remove Nth Node From End of List", "difficulty": "Medium", "url": "https://leetcode.com/problems/remove-nth-node-from-end-of-list/"},
        {"lc_number": "143", "name": "Reorder List",                     "difficulty": "Medium", "url": "https://leetcode.com/problems/reorder-list/"},
        {"lc_number": "287", "name": "Find the Duplicate Number",        "difficulty": "Medium", "url": "https://leetcode.com/problems/find-the-duplicate-number/"},
        {"lc_number": "146", "name": "LRU Cache",                        "difficulty": "Medium", "url": "https://leetcode.com/problems/lru-cache/"},
        {"lc_number": "23",  "name": "Merge K Sorted Lists",             "difficulty": "Hard",   "url": "https://leetcode.com/problems/merge-k-sorted-lists/"},
    ],

    "Stack & Queue": [
        {"lc_number": "20",  "name": "Valid Parentheses",                    "difficulty": "Easy",   "url": "https://leetcode.com/problems/valid-parentheses/"},
        {"lc_number": "496", "name": "Next Greater Element I",               "difficulty": "Easy",   "url": "https://leetcode.com/problems/next-greater-element-i/"},
        {"lc_number": "155", "name": "Min Stack",                            "difficulty": "Medium", "url": "https://leetcode.com/problems/min-stack/"},
        {"lc_number": "150", "name": "Evaluate Reverse Polish Notation",     "difficulty": "Medium", "url": "https://leetcode.com/problems/evaluate-reverse-polish-notation/"},
        {"lc_number": "22",  "name": "Generate Parentheses",                 "difficulty": "Medium", "url": "https://leetcode.com/problems/generate-parentheses/"},
        {"lc_number": "739", "name": "Daily Temperatures",                   "difficulty": "Medium", "url": "https://leetcode.com/problems/daily-temperatures/"},
        {"lc_number": "394", "name": "Decode String",                        "difficulty": "Medium", "url": "https://leetcode.com/problems/decode-string/"},
        {"lc_number": "84",  "name": "Largest Rectangle in Histogram",       "difficulty": "Hard",   "url": "https://leetcode.com/problems/largest-rectangle-in-histogram/"},
    ],

    "Trees": [
        {"lc_number": "104", "name": "Maximum Depth of Binary Tree",                              "difficulty": "Easy",   "url": "https://leetcode.com/problems/maximum-depth-of-binary-tree/"},
        {"lc_number": "100", "name": "Same Tree",                                                 "difficulty": "Easy",   "url": "https://leetcode.com/problems/same-tree/"},
        {"lc_number": "226", "name": "Invert Binary Tree",                                        "difficulty": "Easy",   "url": "https://leetcode.com/problems/invert-binary-tree/"},
        {"lc_number": "543", "name": "Diameter of Binary Tree",                                   "difficulty": "Easy",   "url": "https://leetcode.com/problems/diameter-of-binary-tree/"},
        {"lc_number": "110", "name": "Balanced Binary Tree",                                      "difficulty": "Easy",   "url": "https://leetcode.com/problems/balanced-binary-tree/"},
        {"lc_number": "112", "name": "Path Sum",                                                  "difficulty": "Easy",   "url": "https://leetcode.com/problems/path-sum/"},
        {"lc_number": "102", "name": "Binary Tree Level Order Traversal",                         "difficulty": "Medium", "url": "https://leetcode.com/problems/binary-tree-level-order-traversal/"},
        {"lc_number": "98",  "name": "Validate Binary Search Tree",                               "difficulty": "Medium", "url": "https://leetcode.com/problems/validate-binary-search-tree/"},
        {"lc_number": "230", "name": "Kth Smallest Element in a BST",                            "difficulty": "Medium", "url": "https://leetcode.com/problems/kth-smallest-element-in-a-bst/"},
        {"lc_number": "235", "name": "Lowest Common Ancestor of BST",                            "difficulty": "Medium", "url": "https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/"},
        {"lc_number": "199", "name": "Binary Tree Right Side View",                               "difficulty": "Medium", "url": "https://leetcode.com/problems/binary-tree-right-side-view/"},
        {"lc_number": "105", "name": "Construct Binary Tree from Preorder and Inorder Traversal", "difficulty": "Medium", "url": "https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/"},
        {"lc_number": "124", "name": "Binary Tree Maximum Path Sum",                              "difficulty": "Hard",   "url": "https://leetcode.com/problems/binary-tree-maximum-path-sum/"},
        {"lc_number": "297", "name": "Serialize and Deserialize Binary Tree",                     "difficulty": "Hard",   "url": "https://leetcode.com/problems/serialize-and-deserialize-binary-tree/"},
    ],

    "Graphs": [
        {"lc_number": "733", "name": "Flood Fill",                    "difficulty": "Easy",   "url": "https://leetcode.com/problems/flood-fill/"},
        {"lc_number": "200", "name": "Number of Islands",             "difficulty": "Medium", "url": "https://leetcode.com/problems/number-of-islands/"},
        {"lc_number": "133", "name": "Clone Graph",                   "difficulty": "Medium", "url": "https://leetcode.com/problems/clone-graph/"},
        {"lc_number": "207", "name": "Course Schedule",               "difficulty": "Medium", "url": "https://leetcode.com/problems/course-schedule/"},
        {"lc_number": "210", "name": "Course Schedule II",            "difficulty": "Medium", "url": "https://leetcode.com/problems/course-schedule-ii/"},
        {"lc_number": "417", "name": "Pacific Atlantic Water Flow",   "difficulty": "Medium", "url": "https://leetcode.com/problems/pacific-atlantic-water-flow/"},
        {"lc_number": "994", "name": "Rotting Oranges",               "difficulty": "Medium", "url": "https://leetcode.com/problems/rotting-oranges/"},
        {"lc_number": "785", "name": "Is Graph Bipartite?",           "difficulty": "Medium", "url": "https://leetcode.com/problems/is-graph-bipartite/"},
        {"lc_number": "547", "name": "Number of Provinces",           "difficulty": "Medium", "url": "https://leetcode.com/problems/number-of-provinces/"},
        {"lc_number": "127", "name": "Word Ladder",                   "difficulty": "Hard",   "url": "https://leetcode.com/problems/word-ladder/"},
    ],

    "Dynamic Programming": [
        {"lc_number": "70",   "name": "Climbing Stairs",                 "difficulty": "Easy",   "url": "https://leetcode.com/problems/climbing-stairs/"},
        {"lc_number": "198",  "name": "House Robber",                    "difficulty": "Medium", "url": "https://leetcode.com/problems/house-robber/"},
        {"lc_number": "213",  "name": "House Robber II",                 "difficulty": "Medium", "url": "https://leetcode.com/problems/house-robber-ii/"},
        {"lc_number": "55",   "name": "Jump Game",                       "difficulty": "Medium", "url": "https://leetcode.com/problems/jump-game/"},
        {"lc_number": "45",   "name": "Jump Game II",                    "difficulty": "Medium", "url": "https://leetcode.com/problems/jump-game-ii/"},
        {"lc_number": "62",   "name": "Unique Paths",                    "difficulty": "Medium", "url": "https://leetcode.com/problems/unique-paths/"},
        {"lc_number": "91",   "name": "Decode Ways",                     "difficulty": "Medium", "url": "https://leetcode.com/problems/decode-ways/"},
        {"lc_number": "139",  "name": "Word Break",                      "difficulty": "Medium", "url": "https://leetcode.com/problems/word-break/"},
        {"lc_number": "300",  "name": "Longest Increasing Subsequence",  "difficulty": "Medium", "url": "https://leetcode.com/problems/longest-increasing-subsequence/"},
        {"lc_number": "322",  "name": "Coin Change",                     "difficulty": "Medium", "url": "https://leetcode.com/problems/coin-change/"},
        {"lc_number": "416",  "name": "Partition Equal Subset Sum",      "difficulty": "Medium", "url": "https://leetcode.com/problems/partition-equal-subset-sum/"},
        {"lc_number": "494",  "name": "Target Sum",                      "difficulty": "Medium", "url": "https://leetcode.com/problems/target-sum/"},
        {"lc_number": "1143", "name": "Longest Common Subsequence",      "difficulty": "Medium", "url": "https://leetcode.com/problems/longest-common-subsequence/"},
        {"lc_number": "72",   "name": "Edit Distance",                   "difficulty": "Hard",   "url": "https://leetcode.com/problems/edit-distance/"},
    ],

    "Binary Search": [
        {"lc_number": "704", "name": "Binary Search",                          "difficulty": "Easy",   "url": "https://leetcode.com/problems/binary-search/"},
        {"lc_number": "74",  "name": "Search a 2D Matrix",                     "difficulty": "Medium", "url": "https://leetcode.com/problems/search-a-2d-matrix/"},
        {"lc_number": "153", "name": "Find Minimum in Rotated Sorted Array",   "difficulty": "Medium", "url": "https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/"},
        {"lc_number": "33",  "name": "Search in Rotated Sorted Array",         "difficulty": "Medium", "url": "https://leetcode.com/problems/search-in-rotated-sorted-array/"},
        {"lc_number": "162", "name": "Find Peak Element",                      "difficulty": "Medium", "url": "https://leetcode.com/problems/find-peak-element/"},
        {"lc_number": "875", "name": "Koko Eating Bananas",                    "difficulty": "Medium", "url": "https://leetcode.com/problems/koko-eating-bananas/"},
        {"lc_number": "981", "name": "Time Based Key-Value Store",             "difficulty": "Medium", "url": "https://leetcode.com/problems/time-based-key-value-store/"},
        {"lc_number": "4",   "name": "Median of Two Sorted Arrays",            "difficulty": "Hard",   "url": "https://leetcode.com/problems/median-of-two-sorted-arrays/"},
    ],

    "Heaps & Priority Queue": [
        {"lc_number": "1046", "name": "Last Stone Weight",              "difficulty": "Easy",   "url": "https://leetcode.com/problems/last-stone-weight/"},
        {"lc_number": "215",  "name": "Kth Largest Element in Array",   "difficulty": "Medium", "url": "https://leetcode.com/problems/kth-largest-element-in-an-array/"},
        {"lc_number": "347",  "name": "Top K Frequent Elements",        "difficulty": "Medium", "url": "https://leetcode.com/problems/top-k-frequent-elements/"},
        {"lc_number": "973",  "name": "K Closest Points to Origin",     "difficulty": "Medium", "url": "https://leetcode.com/problems/k-closest-points-to-origin/"},
        {"lc_number": "621",  "name": "Task Scheduler",                 "difficulty": "Medium", "url": "https://leetcode.com/problems/task-scheduler/"},
        {"lc_number": "295",  "name": "Find Median from Data Stream",   "difficulty": "Hard",   "url": "https://leetcode.com/problems/find-median-from-data-stream/"},
    ],

    "Backtracking": [
        {"lc_number": "78",  "name": "Subsets",                              "difficulty": "Medium", "url": "https://leetcode.com/problems/subsets/"},
        {"lc_number": "39",  "name": "Combination Sum",                      "difficulty": "Medium", "url": "https://leetcode.com/problems/combination-sum/"},
        {"lc_number": "40",  "name": "Combination Sum II",                   "difficulty": "Medium", "url": "https://leetcode.com/problems/combination-sum-ii/"},
        {"lc_number": "46",  "name": "Permutations",                         "difficulty": "Medium", "url": "https://leetcode.com/problems/permutations/"},
        {"lc_number": "17",  "name": "Letter Combinations of Phone Number",  "difficulty": "Medium", "url": "https://leetcode.com/problems/letter-combinations-of-a-phone-number/"},
        {"lc_number": "79",  "name": "Word Search",                          "difficulty": "Medium", "url": "https://leetcode.com/problems/word-search/"},
        {"lc_number": "131", "name": "Palindrome Partitioning",              "difficulty": "Medium", "url": "https://leetcode.com/problems/palindrome-partitioning/"},
        {"lc_number": "51",  "name": "N-Queens",                             "difficulty": "Hard",   "url": "https://leetcode.com/problems/n-queens/"},
        {"lc_number": "37",  "name": "Sudoku Solver",                        "difficulty": "Hard",   "url": "https://leetcode.com/problems/sudoku-solver/"},
    ],

    "Sliding Window & Two Pointers": [
        {"lc_number": "26",  "name": "Remove Duplicates from Sorted Array",          "difficulty": "Easy",   "url": "https://leetcode.com/problems/remove-duplicates-from-sorted-array/"},
        {"lc_number": "167", "name": "Two Sum II - Input Array Is Sorted",           "difficulty": "Medium", "url": "https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/"},
        {"lc_number": "3",   "name": "Longest Substring Without Repeating Chars",    "difficulty": "Medium", "url": "https://leetcode.com/problems/longest-substring-without-repeating-characters/"},
        {"lc_number": "424", "name": "Longest Repeating Character Replacement",      "difficulty": "Medium", "url": "https://leetcode.com/problems/longest-repeating-character-replacement/"},
        {"lc_number": "567", "name": "Permutation in String",                        "difficulty": "Medium", "url": "https://leetcode.com/problems/permutation-in-string/"},
        {"lc_number": "239", "name": "Sliding Window Maximum",                       "difficulty": "Hard",   "url": "https://leetcode.com/problems/sliding-window-maximum/"},
        {"lc_number": "76",  "name": "Minimum Window Substring",                     "difficulty": "Hard",   "url": "https://leetcode.com/problems/minimum-window-substring/"},
    ],

    "Greedy": [
        {"lc_number": "455", "name": "Assign Cookies",           "difficulty": "Easy",   "url": "https://leetcode.com/problems/assign-cookies/"},
        {"lc_number": "55",  "name": "Jump Game",                "difficulty": "Medium", "url": "https://leetcode.com/problems/jump-game/"},
        {"lc_number": "45",  "name": "Jump Game II",             "difficulty": "Medium", "url": "https://leetcode.com/problems/jump-game-ii/"},
        {"lc_number": "134", "name": "Gas Station",              "difficulty": "Medium", "url": "https://leetcode.com/problems/gas-station/"},
        {"lc_number": "435", "name": "Non-overlapping Intervals","difficulty": "Medium", "url": "https://leetcode.com/problems/non-overlapping-intervals/"},
        {"lc_number": "763", "name": "Partition Labels",         "difficulty": "Medium", "url": "https://leetcode.com/problems/partition-labels/"},
    ],

    "Bit Manipulation": [
        {"lc_number": "136", "name": "Single Number",     "difficulty": "Easy", "url": "https://leetcode.com/problems/single-number/"},
        {"lc_number": "191", "name": "Number of 1 Bits", "difficulty": "Easy", "url": "https://leetcode.com/problems/number-of-1-bits/"},
        {"lc_number": "190", "name": "Reverse Bits",     "difficulty": "Easy", "url": "https://leetcode.com/problems/reverse-bits/"},
        {"lc_number": "268", "name": "Missing Number",   "difficulty": "Easy", "url": "https://leetcode.com/problems/missing-number/"},
        {"lc_number": "338", "name": "Counting Bits",    "difficulty": "Easy", "url": "https://leetcode.com/problems/counting-bits/"},
        {"lc_number": "231", "name": "Power of Two",     "difficulty": "Easy", "url": "https://leetcode.com/problems/power-of-two/"},
    ],

    "Tries": [
        {"lc_number": "208", "name": "Implement Trie (Prefix Tree)", "difficulty": "Medium", "url": "https://leetcode.com/problems/implement-trie-prefix-tree/"},
        {"lc_number": "211", "name": "Design Add and Search Words",  "difficulty": "Medium", "url": "https://leetcode.com/problems/design-add-and-search-words-data-structure/"},
        {"lc_number": "212", "name": "Word Search II",               "difficulty": "Hard",   "url": "https://leetcode.com/problems/word-search-ii/"},
    ],
}


# ── Skill keyword → Topics ──────────────────────────────────────────────────

SKILL_TO_TOPICS = {
    "data structures and algorithms": list(TOPIC_PROBLEMS.keys()),
    "data structures":    ["Arrays", "Linked Lists", "Stack & Queue", "Trees", "Heaps & Priority Queue", "Tries"],
    "algorithms":         ["Dynamic Programming", "Binary Search", "Backtracking", "Greedy", "Graphs", "Sliding Window & Two Pointers"],
    "dynamic programming":["Dynamic Programming"],
    "graphs":             ["Graphs"],
    "trees":              ["Trees"],
    "arrays":             ["Arrays"],
    "strings":            ["Strings", "Sliding Window & Two Pointers"],
    "linked lists":       ["Linked Lists"],
    "sorting":            ["Arrays", "Heaps & Priority Queue"],
    "binary search":      ["Binary Search"],
    "backtracking":       ["Backtracking"],
    "greedy":             ["Greedy"],
    "heaps":              ["Heaps & Priority Queue"],
    "stack":              ["Stack & Queue"],
    "queues":             ["Stack & Queue"],
    "recursion":          ["Backtracking", "Trees", "Graphs"],
    "bit manipulation":   ["Bit Manipulation"],
    "tries":              ["Tries"],
    "sliding window":     ["Sliding Window & Two Pointers"],
    "two pointers":       ["Sliding Window & Two Pointers"],
    "problem solving":    ["Arrays", "Dynamic Programming", "Graphs", "Backtracking"],
    "python":             ["Arrays", "Strings", "Dynamic Programming"],
    "java":               ["Arrays", "Strings", "Dynamic Programming"],
    "object oriented programming": ["Arrays", "Strings", "Linked Lists"],
}


def _p(num, name, diff, slug):
    return {"lc_number": num, "name": name, "difficulty": diff,
            "url": f"https://leetcode.com/problems/{slug}/"}

COMPANY_PROBLEMS = {
    "google": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("42",  "Trapping Rain Water",                   "Hard",   "trapping-rain-water"),
        _p("56",  "Merge Intervals",                       "Medium", "merge-intervals"),
        _p("76",  "Minimum Window Substring",              "Hard",   "minimum-window-substring"),
        _p("127", "Word Ladder",                           "Hard",   "word-ladder"),
        _p("146", "LRU Cache",                             "Medium", "lru-cache"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("207", "Course Schedule",                       "Medium", "course-schedule"),
        _p("238", "Product of Array Except Self",          "Medium", "product-of-array-except-self"),
        _p("297", "Serialize and Deserialize Binary Tree", "Hard",   "serialize-and-deserialize-binary-tree"),
        _p("300", "Longest Increasing Subsequence",        "Medium", "longest-increasing-subsequence"),
        _p("315", "Count of Smaller Numbers After Self",   "Hard",   "count-of-smaller-numbers-after-self"),
        _p("380", "Insert Delete GetRandom O(1)",          "Medium", "insert-delete-getrandom-o1"),
        _p("410", "Split Array Largest Sum",               "Hard",   "split-array-largest-sum"),
        _p("460", "LFU Cache",                             "Hard",   "lfu-cache"),
        _p("735", "Asteroid Collision",                    "Medium", "asteroid-collision"),
    ],
    "amazon": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("2",   "Add Two Numbers",                       "Medium", "add-two-numbers"),
        _p("23",  "Merge K Sorted Lists",                  "Hard",   "merge-k-sorted-lists"),
        _p("42",  "Trapping Rain Water",                   "Hard",   "trapping-rain-water"),
        _p("49",  "Group Anagrams",                        "Medium", "group-anagrams"),
        _p("128", "Longest Consecutive Sequence",          "Medium", "longest-consecutive-sequence"),
        _p("146", "LRU Cache",                             "Medium", "lru-cache"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("207", "Course Schedule",                       "Medium", "course-schedule"),
        _p("238", "Product of Array Except Self",          "Medium", "product-of-array-except-self"),
        _p("297", "Serialize and Deserialize Binary Tree", "Hard",   "serialize-and-deserialize-binary-tree"),
        _p("380", "Insert Delete GetRandom O(1)",          "Medium", "insert-delete-getrandom-o1"),
        _p("937", "Reorder Data in Log Files",             "Medium", "reorder-data-in-log-files"),
        _p("973", "K Closest Points to Origin",            "Medium", "k-closest-points-to-origin"),
        _p("994", "Rotting Oranges",                       "Medium", "rotting-oranges"),
        _p("460", "LFU Cache",                             "Hard",   "lfu-cache"),
    ],
    "meta": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("15",  "3Sum",                                  "Medium", "3sum"),
        _p("23",  "Merge K Sorted Lists",                  "Hard",   "merge-k-sorted-lists"),
        _p("56",  "Merge Intervals",                       "Medium", "merge-intervals"),
        _p("76",  "Minimum Window Substring",              "Hard",   "minimum-window-substring"),
        _p("146", "LRU Cache",                             "Medium", "lru-cache"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("238", "Product of Array Except Self",          "Medium", "product-of-array-except-self"),
        _p("297", "Serialize and Deserialize Binary Tree", "Hard",   "serialize-and-deserialize-binary-tree"),
        _p("301", "Remove Invalid Parentheses",            "Hard",   "remove-invalid-parentheses"),
        _p("380", "Insert Delete GetRandom O(1)",          "Medium", "insert-delete-getrandom-o1"),
        _p("543", "Diameter of Binary Tree",               "Easy",   "diameter-of-binary-tree"),
        _p("560", "Subarray Sum Equals K",                 "Medium", "subarray-sum-equals-k"),
        _p("680", "Valid Palindrome II",                   "Easy",   "valid-palindrome-ii"),
        _p("721", "Accounts Merge",                        "Medium", "accounts-merge"),
        _p("986", "Interval List Intersections",           "Medium", "interval-list-intersections"),
    ],
    "microsoft": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("2",   "Add Two Numbers",                       "Medium", "add-two-numbers"),
        _p("3",   "Longest Substring Without Repeating",   "Medium", "longest-substring-without-repeating-characters"),
        _p("21",  "Merge Two Sorted Lists",                "Easy",   "merge-two-sorted-lists"),
        _p("42",  "Trapping Rain Water",                   "Hard",   "trapping-rain-water"),
        _p("56",  "Merge Intervals",                       "Medium", "merge-intervals"),
        _p("98",  "Validate Binary Search Tree",           "Medium", "validate-binary-search-tree"),
        _p("146", "LRU Cache",                             "Medium", "lru-cache"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("206", "Reverse Linked List",                   "Easy",   "reverse-linked-list"),
        _p("297", "Serialize and Deserialize Binary Tree", "Hard",   "serialize-and-deserialize-binary-tree"),
        _p("300", "Longest Increasing Subsequence",        "Medium", "longest-increasing-subsequence"),
        _p("322", "Coin Change",                           "Medium", "coin-change"),
        _p("394", "Decode String",                         "Medium", "decode-string"),
        _p("547", "Number of Provinces",                   "Medium", "number-of-provinces"),
    ],
    "apple": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("3",   "Longest Substring Without Repeating",   "Medium", "longest-substring-without-repeating-characters"),
        _p("20",  "Valid Parentheses",                     "Easy",   "valid-parentheses"),
        _p("42",  "Trapping Rain Water",                   "Hard",   "trapping-rain-water"),
        _p("98",  "Validate Binary Search Tree",           "Medium", "validate-binary-search-tree"),
        _p("146", "LRU Cache",                             "Medium", "lru-cache"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("206", "Reverse Linked List",                   "Easy",   "reverse-linked-list"),
        _p("297", "Serialize and Deserialize Binary Tree", "Hard",   "serialize-and-deserialize-binary-tree"),
        _p("380", "Insert Delete GetRandom O(1)",          "Medium", "insert-delete-getrandom-o1"),
        _p("973", "K Closest Points to Origin",            "Medium", "k-closest-points-to-origin"),
    ],
    "adobe": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("21",  "Merge Two Sorted Lists",                "Easy",   "merge-two-sorted-lists"),
        _p("42",  "Trapping Rain Water",                   "Hard",   "trapping-rain-water"),
        _p("56",  "Merge Intervals",                       "Medium", "merge-intervals"),
        _p("98",  "Validate Binary Search Tree",           "Medium", "validate-binary-search-tree"),
        _p("146", "LRU Cache",                             "Medium", "lru-cache"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("206", "Reverse Linked List",                   "Easy",   "reverse-linked-list"),
        _p("297", "Serialize and Deserialize Binary Tree", "Hard",   "serialize-and-deserialize-binary-tree"),
        _p("322", "Coin Change",                           "Medium", "coin-change"),
        _p("347", "Top K Frequent Elements",               "Medium", "top-k-frequent-elements"),
        _p("380", "Insert Delete GetRandom O(1)",          "Medium", "insert-delete-getrandom-o1"),
        _p("560", "Subarray Sum Equals K",                 "Medium", "subarray-sum-equals-k"),
    ],
    "uber": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("42",  "Trapping Rain Water",                   "Hard",   "trapping-rain-water"),
        _p("146", "LRU Cache",                             "Medium", "lru-cache"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("297", "Serialize and Deserialize Binary Tree", "Hard",   "serialize-and-deserialize-binary-tree"),
        _p("380", "Insert Delete GetRandom O(1)",          "Medium", "insert-delete-getrandom-o1"),
        _p("539", "Minimum Time Difference",               "Medium", "minimum-time-difference"),
        _p("973", "K Closest Points to Origin",            "Medium", "k-closest-points-to-origin"),
    ],
    "linkedin": [
        _p("127", "Word Ladder",                           "Hard",   "word-ladder"),
        _p("146", "LRU Cache",                             "Medium", "lru-cache"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("238", "Product of Array Except Self",          "Medium", "product-of-array-except-self"),
        _p("347", "Top K Frequent Elements",               "Medium", "top-k-frequent-elements"),
        _p("380", "Insert Delete GetRandom O(1)",          "Medium", "insert-delete-getrandom-o1"),
        _p("560", "Subarray Sum Equals K",                 "Medium", "subarray-sum-equals-k"),
    ],
    "goldman sachs": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("42",  "Trapping Rain Water",                   "Hard",   "trapping-rain-water"),
        _p("76",  "Minimum Window Substring",              "Hard",   "minimum-window-substring"),
        _p("146", "LRU Cache",                             "Medium", "lru-cache"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("297", "Serialize and Deserialize Binary Tree", "Hard",   "serialize-and-deserialize-binary-tree"),
        _p("300", "Longest Increasing Subsequence",        "Medium", "longest-increasing-subsequence"),
        _p("322", "Coin Change",                           "Medium", "coin-change"),
    ],
    "flipkart": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("42",  "Trapping Rain Water",                   "Hard",   "trapping-rain-water"),
        _p("53",  "Maximum Subarray",                      "Medium", "maximum-subarray"),
        _p("146", "LRU Cache",                             "Medium", "lru-cache"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("206", "Reverse Linked List",                   "Easy",   "reverse-linked-list"),
        _p("297", "Serialize and Deserialize Binary Tree", "Hard",   "serialize-and-deserialize-binary-tree"),
        _p("347", "Top K Frequent Elements",               "Medium", "top-k-frequent-elements"),
        _p("380", "Insert Delete GetRandom O(1)",          "Medium", "insert-delete-getrandom-o1"),
        _p("560", "Subarray Sum Equals K",                 "Medium", "subarray-sum-equals-k"),
    ],
    "swiggy": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("56",  "Merge Intervals",                       "Medium", "merge-intervals"),
        _p("146", "LRU Cache",                             "Medium", "lru-cache"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("238", "Product of Array Except Self",          "Medium", "product-of-array-except-self"),
        _p("297", "Serialize and Deserialize Binary Tree", "Hard",   "serialize-and-deserialize-binary-tree"),
        _p("347", "Top K Frequent Elements",               "Medium", "top-k-frequent-elements"),
    ],
    "zomato": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("42",  "Trapping Rain Water",                   "Hard",   "trapping-rain-water"),
        _p("146", "LRU Cache",                             "Medium", "lru-cache"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("297", "Serialize and Deserialize Binary Tree", "Hard",   "serialize-and-deserialize-binary-tree"),
        _p("560", "Subarray Sum Equals K",                 "Medium", "subarray-sum-equals-k"),
    ],
    "razorpay": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("42",  "Trapping Rain Water",                   "Hard",   "trapping-rain-water"),
        _p("146", "LRU Cache",                             "Medium", "lru-cache"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("347", "Top K Frequent Elements",               "Medium", "top-k-frequent-elements"),
        _p("380", "Insert Delete GetRandom O(1)",          "Medium", "insert-delete-getrandom-o1"),
    ],
    "tcs": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("9",   "Palindrome Number",                     "Easy",   "palindrome-number"),
        _p("13",  "Roman to Integer",                      "Easy",   "roman-to-integer"),
        _p("14",  "Longest Common Prefix",                 "Easy",   "longest-common-prefix"),
        _p("20",  "Valid Parentheses",                     "Easy",   "valid-parentheses"),
        _p("26",  "Remove Duplicates from Sorted Array",   "Easy",   "remove-duplicates-from-sorted-array"),
        _p("53",  "Maximum Subarray",                      "Medium", "maximum-subarray"),
        _p("66",  "Plus One",                              "Easy",   "plus-one"),
        _p("88",  "Merge Sorted Array",                    "Easy",   "merge-sorted-array"),
        _p("121", "Best Time to Buy and Sell Stock",       "Easy",   "best-time-to-buy-and-sell-stock"),
        _p("125", "Valid Palindrome",                      "Easy",   "valid-palindrome"),
        _p("136", "Single Number",                         "Easy",   "single-number"),
        _p("206", "Reverse Linked List",                   "Easy",   "reverse-linked-list"),
        _p("217", "Contains Duplicate",                    "Easy",   "contains-duplicate"),
        _p("242", "Valid Anagram",                         "Easy",   "valid-anagram"),
        _p("283", "Move Zeroes",                           "Easy",   "move-zeroes"),
        _p("344", "Reverse String",                        "Easy",   "reverse-string"),
    ],
    "infosys": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("20",  "Valid Parentheses",                     "Easy",   "valid-parentheses"),
        _p("53",  "Maximum Subarray",                      "Medium", "maximum-subarray"),
        _p("121", "Best Time to Buy and Sell Stock",       "Easy",   "best-time-to-buy-and-sell-stock"),
        _p("125", "Valid Palindrome",                      "Easy",   "valid-palindrome"),
        _p("136", "Single Number",                         "Easy",   "single-number"),
        _p("141", "Linked List Cycle",                     "Easy",   "linked-list-cycle"),
        _p("155", "Min Stack",                             "Medium", "min-stack"),
        _p("169", "Majority Element",                      "Easy",   "majority-element"),
        _p("206", "Reverse Linked List",                   "Easy",   "reverse-linked-list"),
        _p("217", "Contains Duplicate",                    "Easy",   "contains-duplicate"),
        _p("226", "Invert Binary Tree",                    "Easy",   "invert-binary-tree"),
        _p("234", "Palindrome Linked List",                "Easy",   "palindrome-linked-list"),
        _p("242", "Valid Anagram",                         "Easy",   "valid-anagram"),
        _p("283", "Move Zeroes",                           "Easy",   "move-zeroes"),
        _p("322", "Coin Change",                           "Medium", "coin-change"),
        _p("338", "Counting Bits",                         "Easy",   "counting-bits"),
    ],
    "wipro": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("9",   "Palindrome Number",                     "Easy",   "palindrome-number"),
        _p("13",  "Roman to Integer",                      "Easy",   "roman-to-integer"),
        _p("20",  "Valid Parentheses",                     "Easy",   "valid-parentheses"),
        _p("53",  "Maximum Subarray",                      "Medium", "maximum-subarray"),
        _p("121", "Best Time to Buy and Sell Stock",       "Easy",   "best-time-to-buy-and-sell-stock"),
        _p("125", "Valid Palindrome",                      "Easy",   "valid-palindrome"),
        _p("136", "Single Number",                         "Easy",   "single-number"),
        _p("206", "Reverse Linked List",                   "Easy",   "reverse-linked-list"),
        _p("217", "Contains Duplicate",                    "Easy",   "contains-duplicate"),
        _p("242", "Valid Anagram",                         "Easy",   "valid-anagram"),
        _p("283", "Move Zeroes",                           "Easy",   "move-zeroes"),
    ],
    "cognizant": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("9",   "Palindrome Number",                     "Easy",   "palindrome-number"),
        _p("20",  "Valid Parentheses",                     "Easy",   "valid-parentheses"),
        _p("53",  "Maximum Subarray",                      "Medium", "maximum-subarray"),
        _p("121", "Best Time to Buy and Sell Stock",       "Easy",   "best-time-to-buy-and-sell-stock"),
        _p("125", "Valid Palindrome",                      "Easy",   "valid-palindrome"),
        _p("136", "Single Number",                         "Easy",   "single-number"),
        _p("206", "Reverse Linked List",                   "Easy",   "reverse-linked-list"),
        _p("217", "Contains Duplicate",                    "Easy",   "contains-duplicate"),
        _p("242", "Valid Anagram",                         "Easy",   "valid-anagram"),
    ],
    "hcl": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("20",  "Valid Parentheses",                     "Easy",   "valid-parentheses"),
        _p("53",  "Maximum Subarray",                      "Medium", "maximum-subarray"),
        _p("121", "Best Time to Buy and Sell Stock",       "Easy",   "best-time-to-buy-and-sell-stock"),
        _p("125", "Valid Palindrome",                      "Easy",   "valid-palindrome"),
        _p("136", "Single Number",                         "Easy",   "single-number"),
        _p("206", "Reverse Linked List",                   "Easy",   "reverse-linked-list"),
        _p("217", "Contains Duplicate",                    "Easy",   "contains-duplicate"),
        _p("283", "Move Zeroes",                           "Easy",   "move-zeroes"),
    ],
    "accenture": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("9",   "Palindrome Number",                     "Easy",   "palindrome-number"),
        _p("20",  "Valid Parentheses",                     "Easy",   "valid-parentheses"),
        _p("53",  "Maximum Subarray",                      "Medium", "maximum-subarray"),
        _p("121", "Best Time to Buy and Sell Stock",       "Easy",   "best-time-to-buy-and-sell-stock"),
        _p("125", "Valid Palindrome",                      "Easy",   "valid-palindrome"),
        _p("136", "Single Number",                         "Easy",   "single-number"),
        _p("206", "Reverse Linked List",                   "Easy",   "reverse-linked-list"),
        _p("217", "Contains Duplicate",                    "Easy",   "contains-duplicate"),
    ],
    "samsung": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("42",  "Trapping Rain Water",                   "Hard",   "trapping-rain-water"),
        _p("56",  "Merge Intervals",                       "Medium", "merge-intervals"),
        _p("146", "LRU Cache",                             "Medium", "lru-cache"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("206", "Reverse Linked List",                   "Easy",   "reverse-linked-list"),
        _p("297", "Serialize and Deserialize Binary Tree", "Hard",   "serialize-and-deserialize-binary-tree"),
        _p("300", "Longest Increasing Subsequence",        "Medium", "longest-increasing-subsequence"),
    ],
    "walmart": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("42",  "Trapping Rain Water",                   "Hard",   "trapping-rain-water"),
        _p("146", "LRU Cache",                             "Medium", "lru-cache"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("238", "Product of Array Except Self",          "Medium", "product-of-array-except-self"),
        _p("347", "Top K Frequent Elements",               "Medium", "top-k-frequent-elements"),
    ],
    "oracle": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("42",  "Trapping Rain Water",                   "Hard",   "trapping-rain-water"),
        _p("56",  "Merge Intervals",                       "Medium", "merge-intervals"),
        _p("146", "LRU Cache",                             "Medium", "lru-cache"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("206", "Reverse Linked List",                   "Easy",   "reverse-linked-list"),
        _p("297", "Serialize and Deserialize Binary Tree", "Hard",   "serialize-and-deserialize-binary-tree"),
        _p("300", "Longest Increasing Subsequence",        "Medium", "longest-increasing-subsequence"),
        _p("322", "Coin Change",                           "Medium", "coin-change"),
    ],
    "paytm": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("146", "LRU Cache",                             "Medium", "lru-cache"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("206", "Reverse Linked List",                   "Easy",   "reverse-linked-list"),
        _p("347", "Top K Frequent Elements",               "Medium", "top-k-frequent-elements"),
        _p("380", "Insert Delete GetRandom O(1)",          "Medium", "insert-delete-getrandom-o1"),
    ],
    "ge healthcare": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("21",  "Merge Two Sorted Lists",                "Easy",   "merge-two-sorted-lists"),
        _p("53",  "Maximum Subarray",                      "Medium", "maximum-subarray"),
        _p("121", "Best Time to Buy and Sell Stock",       "Easy",   "best-time-to-buy-and-sell-stock"),
        _p("141", "Linked List Cycle",                     "Easy",   "linked-list-cycle"),
        _p("155", "Min Stack",                             "Medium", "min-stack"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("206", "Reverse Linked List",                   "Easy",   "reverse-linked-list"),
        _p("226", "Invert Binary Tree",                    "Easy",   "invert-binary-tree"),
        _p("238", "Product of Array Except Self",          "Medium", "product-of-array-except-self"),
        _p("297", "Serialize and Deserialize Binary Tree", "Hard",   "serialize-and-deserialize-binary-tree"),
        _p("322", "Coin Change",                           "Medium", "coin-change"),
        _p("347", "Top K Frequent Elements",               "Medium", "top-k-frequent-elements"),
    ],
    "siemens": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("42",  "Trapping Rain Water",                   "Hard",   "trapping-rain-water"),
        _p("53",  "Maximum Subarray",                      "Medium", "maximum-subarray"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("206", "Reverse Linked List",                   "Easy",   "reverse-linked-list"),
        _p("297", "Serialize and Deserialize Binary Tree", "Hard",   "serialize-and-deserialize-binary-tree"),
        _p("300", "Longest Increasing Subsequence",        "Medium", "longest-increasing-subsequence"),
        _p("322", "Coin Change",                           "Medium", "coin-change"),
    ],
    "ibm": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("20",  "Valid Parentheses",                     "Easy",   "valid-parentheses"),
        _p("53",  "Maximum Subarray",                      "Medium", "maximum-subarray"),
        _p("146", "LRU Cache",                             "Medium", "lru-cache"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("206", "Reverse Linked List",                   "Easy",   "reverse-linked-list"),
        _p("297", "Serialize and Deserialize Binary Tree", "Hard",   "serialize-and-deserialize-binary-tree"),
        _p("300", "Longest Increasing Subsequence",        "Medium", "longest-increasing-subsequence"),
        _p("322", "Coin Change",                           "Medium", "coin-change"),
    ],
    "capgemini": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("9",   "Palindrome Number",                     "Easy",   "palindrome-number"),
        _p("20",  "Valid Parentheses",                     "Easy",   "valid-parentheses"),
        _p("53",  "Maximum Subarray",                      "Medium", "maximum-subarray"),
        _p("121", "Best Time to Buy and Sell Stock",       "Easy",   "best-time-to-buy-and-sell-stock"),
        _p("125", "Valid Palindrome",                      "Easy",   "valid-palindrome"),
        _p("136", "Single Number",                         "Easy",   "single-number"),
        _p("206", "Reverse Linked List",                   "Easy",   "reverse-linked-list"),
        _p("217", "Contains Duplicate",                    "Easy",   "contains-duplicate"),
        _p("242", "Valid Anagram",                         "Easy",   "valid-anagram"),
    ],
    "sap": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("42",  "Trapping Rain Water",                   "Hard",   "trapping-rain-water"),
        _p("56",  "Merge Intervals",                       "Medium", "merge-intervals"),
        _p("146", "LRU Cache",                             "Medium", "lru-cache"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("206", "Reverse Linked List",                   "Easy",   "reverse-linked-list"),
        _p("322", "Coin Change",                           "Medium", "coin-change"),
        _p("347", "Top K Frequent Elements",               "Medium", "top-k-frequent-elements"),
    ],
    "atlassian": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("42",  "Trapping Rain Water",                   "Hard",   "trapping-rain-water"),
        _p("56",  "Merge Intervals",                       "Medium", "merge-intervals"),
        _p("146", "LRU Cache",                             "Medium", "lru-cache"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("207", "Course Schedule",                       "Medium", "course-schedule"),
        _p("238", "Product of Array Except Self",          "Medium", "product-of-array-except-self"),
        _p("297", "Serialize and Deserialize Binary Tree", "Hard",   "serialize-and-deserialize-binary-tree"),
        _p("380", "Insert Delete GetRandom O(1)",          "Medium", "insert-delete-getrandom-o1"),
    ],
    "salesforce": [
        _p("1",   "Two Sum",                               "Easy",   "two-sum"),
        _p("42",  "Trapping Rain Water",                   "Hard",   "trapping-rain-water"),
        _p("56",  "Merge Intervals",                       "Medium", "merge-intervals"),
        _p("146", "LRU Cache",                             "Medium", "lru-cache"),
        _p("200", "Number of Islands",                     "Medium", "number-of-islands"),
        _p("238", "Product of Array Except Self",          "Medium", "product-of-array-except-self"),
        _p("297", "Serialize and Deserialize Binary Tree", "Hard",   "serialize-and-deserialize-binary-tree"),
        _p("380", "Insert Delete GetRandom O(1)",          "Medium", "insert-delete-getrandom-o1"),
        _p("560", "Subarray Sum Equals K",                 "Medium", "subarray-sum-equals-k"),
    ],
}

_COMPANY_ALIASES = {
    "facebook":               "meta",
    "fb":                     "meta",
    "google llc":             "google",
    "alphabet":               "google",
    "amazon web services":    "amazon",
    "aws":                    "amazon",
    "microsoft corporation":  "microsoft",
    "msft":                   "microsoft",
    "apple inc":              "apple",
    "goldman":                "goldman sachs",
    "gs":                     "goldman sachs",
    "walmart labs":           "walmart",
    "walmart global tech":    "walmart",
    "cred":                   "razorpay",
    "groww":                  "razorpay",
    "phonepe":                "flipkart",
    "myntra":                 "flipkart",
    "tata consultancy":       "tcs",
    "tata consultancy services": "tcs",
}


def _normalize(text: str) -> str:
    return text.lower().strip()


def get_company_problems(company: str) -> tuple:
    """Return (canonical_name, problems_list). Returns (None, []) if not found."""
    key = _normalize(company)
    key = _COMPANY_ALIASES.get(key, key)
    if key not in COMPANY_PROBLEMS:
        for k in COMPANY_PROBLEMS:
            if k in key or key in k:
                key = k
                break
    probs = COMPANY_PROBLEMS.get(key, [])
    canonical = key.title() if probs else None
    return canonical, probs


def get_problems_for_skills(missing_skills: list) -> dict:
    """Return gap-based problems grouped by topic. No LLM."""
    relevant_topics = set()
    for skill in missing_skills:
        skill_n = _normalize(skill)
        for key, topics in SKILL_TO_TOPICS.items():
            if key in skill_n or skill_n in key:
                relevant_topics.update(topics)
    if not relevant_topics:
        relevant_topics = {"Arrays", "Dynamic Programming", "Graphs", "Trees"}
    return {topic: TOPIC_PROBLEMS[topic] for topic in TOPIC_PROBLEMS if topic in relevant_topics}


def get_all_topics() -> list:
    return list(TOPIC_PROBLEMS.keys())

# These lines intentionally left blank — content follows in next patch


def get_all_problems_flat() -> list:
    """Return every problem from TOPIC_PROBLEMS as a flat list (for LLM selection)."""
    seen = set()
    result = []
    for probs in TOPIC_PROBLEMS.values():
        for p in probs:
            if p["lc_number"] not in seen:
                seen.add(p["lc_number"])
                result.append(p)
    return result
