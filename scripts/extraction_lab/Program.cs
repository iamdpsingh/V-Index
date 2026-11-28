using System.Text.Json;
using System.Text.RegularExpressions;
using HtmlAgilityPack;

var root = Path.Combine(Environment.GetEnvironmentVariable("GITHUB_WORKSPACE")!, ".cache/extraction-options");
var doc = new HtmlDocument();
doc.Load(Path.Combine(root, "input.html"));
var pattern = new Regex(@"^/jobs/([1-9][0-9]*)-[a-z0-9-]+$");
var ids = new SortedSet<string>(StringComparer.Ordinal);
foreach (var node in doc.DocumentNode.SelectNodes("//a[@href]")) {
    var match = pattern.Match(node.GetAttributeValue("href", ""));
    if (match.Success) ids.Add(match.Groups[1].Value);
}
var expected = new SortedSet<string>(File.ReadAllLines(Path.Combine(root, "expected-ids.txt")), StringComparer.Ordinal);
var matches = ids.SetEquals(expected) && ids.Count > 0;
var result = JsonSerializer.Serialize(new {
    tool = "html-agility-pack", status = matches ? "PASS" : "FAIL", job_links = ids.Count,
    matches_native_roster = matches, platform_coverage_granted = false,
    scope = "Parse identical freshly fetched native HTML; not a live .NET crawler or coverage claim"
});
File.WriteAllText(Path.Combine(root, "html-agility-pack.json"), result + "\n");
Console.WriteLine(result);
if (!matches) Environment.Exit(1);
