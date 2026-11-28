import org.jsoup.Jsoup;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.TreeSet;
import java.util.regex.Pattern;

public class JsoupProbe {
  public static void main(String[] args) throws Exception {
    var base = Path.of(".cache/extraction-options");
    var document = Jsoup.parse(base.resolve("input.html").toFile(), "UTF-8");
    var pattern = Pattern.compile("^/jobs/([1-9][0-9]*)-[a-z0-9-]+$");
    var ids = new TreeSet<String>();
    for (var anchor : document.select("a[href]")) {
      var match = pattern.matcher(anchor.attr("href"));
      if (match.matches()) ids.add(match.group(1));
    }
    var expected = new TreeSet<>(Files.readAllLines(base.resolve("expected-ids.txt")));
    boolean matches = ids.equals(expected) && !ids.isEmpty();
    var result = String.format("{\"tool\":\"jsoup\",\"status\":\"%s\",\"job_links\":%d,\"matches_native_roster\":%s,\"scope\":\"Parse identical freshly fetched native HTML; no live Java crawler or coverage claim\",\"platform_coverage_granted\":false}", matches ? "PASS" : "FAIL", ids.size(), matches);
    Files.writeString(base.resolve("jsoup.json"), result + "\n");
    System.out.println(result);
    if (!matches) System.exit(1);
  }
}
