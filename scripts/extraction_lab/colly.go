package main

import (
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"os"
	"regexp"
	"sort"
	"strings"

	"github.com/gocolly/colly/v2"
)

func main() {
	body, err := os.ReadFile(".cache/extraction-options/input.html")
	if err != nil { panic(err) }
	expected, err := os.ReadFile(".cache/extraction-options/expected-ids.txt")
	if err != nil { panic(err) }
	// Only serve the already permitted public HTML on an ephemeral loopback port.
	server := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "text/html; charset=utf-8")
		w.Write(body)
	}))
	defer server.Close()
	collector := colly.NewCollector(colly.MaxDepth(1), colly.MaxBodySize(2_000_000))
	pattern := regexp.MustCompile(`^/jobs/([1-9][0-9]*)-[a-z0-9-]+$`)
	seen := map[string]bool{}
	collector.OnHTML("a[href]", func(e *colly.HTMLElement) {
		if m := pattern.FindStringSubmatch(e.Attr("href")); m != nil { seen[m[1]] = true }
	})
	if err := collector.Visit(server.URL); err != nil { panic(err) }
	ids := []string{}
	for id := range seen { ids = append(ids, id) }
	sort.Strings(ids)
	matches := strings.Join(ids, "\n")+"\n" == string(expected) && len(ids)>0
	status := "FAIL"
	if matches { status = "PASS" }
	result, _ := json.Marshal(map[string]any{"tool":"colly", "status":status, "job_links":len(ids), "matches_native_roster":matches, "scope":"Colly visits loopback serving identical freshly fetched native HTML; not a live external Go crawl or coverage claim", "platform_coverage_granted":false})
	if err := os.WriteFile(".cache/extraction-options/colly.json", append(result, '\n'), 0600); err != nil { panic(err) }
	os.Stdout.Write(append(result, '\n'))
	if !matches { os.Exit(1) }
}
