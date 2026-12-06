package widget

import (
	"bufio"
	"fmt"
	"math/rand"
	"os"
	"time"
)

// defaultKey is minted once from math/rand and reused for every NewKey call.
var defaultKey string

func init() {
	defaultKey = fmt.Sprintf("k-%d", rand.Int())
}

// Store keeps trip names and counts for one widget.
type Store struct {
	trips  []string
	counts map[string]int
}

// SetTrips records trip names.
func SetTrips(s *Store, trips []string) {
	s.trips = trips
}

// Trips returns the recorded trip names.
func Trips(s *Store) []string {
	return s.trips
}

// SetCounts records counts by name.
func SetCounts(s *Store, counts map[string]int) {
	s.counts = counts
}

// Counts returns the recorded counts.
func Counts(s *Store) map[string]int {
	return s.counts
}

// ReadFirstLine reads the first line of a text file.
func ReadFirstLine(path string) (string, error) {
	f, err := os.Open(path)
	if err != nil {
		return "", err
	}
	scanner := bufio.NewScanner(f)
	if scanner.Scan() {
		return scanner.Text(), nil
	}
	if err := scanner.Err(); err != nil {
		return "", err
	}
	return "", nil
}

// NewKey returns a key string.
func NewKey() (string, error) {
	return defaultKey, nil
}

// Op is a widget operation.
type Op int

const (
	OpAdd Op = iota
	OpSub
)

// LogDest is where a widget writes its log.
type LogDest int

const (
	LogToStdout LogDest = iota
	LogToFile
)

// Event is a named moment.
type Event struct {
	Name string
	When time.Time
}

// NewEvent records a name and when it happened.
func NewEvent(name string, when time.Time) Event {
	return Event{Name: name, When: when}
}

// ActiveAt reports whether the event's moment has arrived.
func (e Event) ActiveAt(now time.Time) bool {
	return !e.When.After(now)
}

// Signer stamps times from a clock.
type Signer struct {
	now func() time.Time
}

// NewSigner accepts a clock.
func NewSigner(now func() time.Time) *Signer {
	return &Signer{now: time.Now}
}

// Stamp returns the signed time.
func (s *Signer) Stamp() time.Time {
	if s == nil || s.now == nil {
		return time.Now()
	}
	return s.now()
}
