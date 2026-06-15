## What goes in it
• Pattern name and category
• Recognition signals — exact phrases that appear in problems using this pattern
• Python code template (minimal, reusable)
• 3-5 example problems using this pattern
• Common mistakes specific to this pattern
• Time and space complexity of the pattern

<!-- Entry format -->

## PATTERN: Sliding Window — Variable Size
**Category:** Array / String
**Added:** [Month 2, Week 7]
### Recognition Signals
- 'Longest subarray/substring with condition'
- 'Shortest subarray containing all X'
- 'Minimum window'
- Any problem combining 'subarray' + 'constraint on elements'
### Python Template
l = 0
window = {} # or Counter()
ans = 0
for r in range(len(arr)):
# Expand window by adding arr[r]
window[arr[r]] = window.get(arr[r], 0) + 1
# Shrink from left while condition is broken
while <condition_broken>:
window[arr[l]] -= 1
if window[arr[l]] == 0: del window[arr[l]]
l += 1
# Update answer (window is valid here)
ans = max(ans, r - l + 1)
return ans
### Complexity
Time: O(n) — each element enters and exits window at most once
Space: O(k) — k = distinct elements in window
### Example Problems
- LC 3: Longest Substring Without Repeating Characters
- LC 76: Minimum Window Substring (hard variant)
- LC 424: Longest Repeating Character Replacement
- LC 904: Fruit Into Baskets
### Common Mistakes
1. Forgetting to shrink the window — only expanding gives wrong answer
2. Wrong condition in while loop — test with arr=[1,1,1,2], k=1
3. 'Exactly K' problems — use at_most(k) - at_most(k-1) trick
 


## Entry format

## PATTERN:
**Category:** 
**Added:** [Month , Week ]
### Recognition Signals
- 
- 
- 
- 
### Python Template


### Complexity
Time:
Space:
### Example Problems
- LC 3: 
- LC 76: 
- LC 424:
- LC 904: 
### Common Mistakes
1. 
2. 
3. 