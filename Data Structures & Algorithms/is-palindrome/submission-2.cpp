class Solution {
public:
    bool isPalindrome(string s) {
        size_t l = 0;
        size_t r = s.size() - 1;
        while (std::numeric_limits<size_t>::max() != r && l < r) {
            while (l < r && !isalnum(s[l])) l++;
            while (r > l && !isalnum(s[r])) r--;
            if (tolower(s[l++]) != tolower(s[r--])) return false;
        }
        return true;
    }
};