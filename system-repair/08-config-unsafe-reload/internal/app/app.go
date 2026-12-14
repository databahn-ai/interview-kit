package app

// Payload is "LLLLBBBB" — limit and burst as 4-digit fields.
var Payload string

func Reload(limit, burst int) {
	Payload = format(limit, burst)
}

func format(limit, burst int) string {
	return pad(limit) + pad(burst)
}

func pad(n int) string {
	s := "0000" + itoa(n)
	return s[len(s)-4:]
}

func itoa(n int) string {
	if n == 0 {
		return "0"
	}
	var d []byte
	for n > 0 {
		d = append([]byte{byte('0' + n%10)}, d...)
		n /= 10
	}
	return string(d)
}

func Valid() bool {
	if len(Payload) != 8 {
		return false
	}
	lim := atoi(Payload[:4])
	burst := atoi(Payload[4:])
	return lim+burst == 1000
}

func atoi(s string) int {
	n := 0
	for _, c := range s {
		n = n*10 + int(c-'0')
	}
	return n
}