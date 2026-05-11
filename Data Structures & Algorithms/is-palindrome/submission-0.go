func isPalindrome(s string) bool {
	is_palindrome := true
	var nonAlphanumericRegex = regexp.MustCompile(`[^a-zA-Z0-9]+`)
	s = nonAlphanumericRegex.ReplaceAllString(s, "")
	for i, v := range(s) {
		if unicode.ToLower(v) != unicode.ToLower(rune(s[len(s)-1-i])) {
			is_palindrome = false
		}
	}
	return is_palindrome
}
