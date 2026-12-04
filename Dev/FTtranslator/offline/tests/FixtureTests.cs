// FixtureTests.cs - FTOffline.Tests
//
// Ron Lockwood
// SIL International
// 11/6/26
//
// Version 3.17.1 - 12/3/26 - Ron Lockwood
//  Added PythonStrForEveryCodePoint(), which checks PyStr and FullCase against Python for every code point.
//
// Version 3.17 - 11/6/26 - Ron Lockwood
//  Initial version. FTOffline's unit tests.
//
// OVERVIEW (AI generated, then edited)
//
// FTOffline is a port of the Python offline translator, so its tests hold it to the Python's output, made by make_fixtures.py: the FTT-Scratch texts in fixtures/ftt-scratch are translated
// from deploy/bundle and compared step by step through StageCheck (what ftoffline check does with a whole project), and the Text Out fixture, written to hit what TextOutRules.cs has to get
// right, is compared with textout.py's result and messages. The last tests pin down the Python string behaviour PyStr and FullCase reproduce, with the values Python 3.13 gives.
//
// PythonStrForEveryCodePoint() is the wide version of those: it runs PyStr and FullCase over every code point and compares with fixtures/unicode/python-str.json (make_unicode_fixture.py),
// so a .NET or Python upgrade that leaves their tables stale fails it, listing the code points that differ.
//
// CODE STRUCTURE
//
// FixtureTests: Fixture() finds a fixture folder; EveryStepMatchesPython() and TranslatesEndToEnd() use the FTT-Scratch fixtures; the TextOut*() tests use fixtures/textout; PythonCaseMappings()
// and PythonStringMethods() test PyStr and FullCase directly; PythonStrForEveryCodePoint() reads fixtures/unicode with ParseRanges() and ParseMapping().
//

using System.Reflection;
using System.Text;
using System.Text.Json;
using Xunit;

namespace FTtranslator.Offline.Tests;

public class FixtureTests
{
	static readonly UTF8Encoding Utf8 = new(false);

	static string Metadata(string key) => typeof(FixtureTests).Assembly.GetCustomAttributes<AssemblyMetadataAttribute>().First(a => a.Key == key).Value!;

	static string Fixture(string name) => Path.Combine(Metadata("FixturesDir"), name);

	static string Read(string fixture, string file) => File.ReadAllText(Path.Combine(Fixture(fixture), file), Utf8);

	[Fact]
	public void EveryStepMatchesPython()
	{
		using var translator = new OfflineTranslator(Metadata("BundleDir"));
		var report = new StringWriter();
		StageCheck check = StageCheck.Run(translator, Path.Combine(Fixture("ftt-scratch"), "stages"), report);

		Assert.True(check.AllIdentical, report.ToString());
		Assert.Equal(5, check.Texts);
	}

	[Fact]
	public void TranslatesEndToEnd()
	{
		using var translator = new OfflineTranslator(Metadata("BundleDir"));
		RunResult result = translator.Translate(Read("ftt-scratch", "texts/01-joue.txt"));

		// The Python translator's translation of the same text, from the recorded run record
		var recorded = System.Text.Json.Nodes.JsonNode.Parse(Read("ftt-scratch", "stages/01-joue.json"))!;

		Assert.True(result.Ok);
		Assert.Equal((string?)recorded["result"]!["translation"], result.Translation);
		Assert.Equal(new[] { "Import Text", "Parse Words", "Approve Guesses", "Extract Source Text", "Run Apertium", "Synthesize Text" }, result.Steps);

		// A second text starts from the bundle again and gives the same result
		Assert.Equal(result.Translation, translator.Translate(Read("ftt-scratch", "texts/01-joue.txt")).Translation);
	}

	[Fact]
	public void TextOutMatchesPython()
	{
		TextOutRules rules = TextOutRules.Parse(Read("textout", "rules.xml"));
		(string? text, string message, bool ok) = rules.Apply(Read("textout", "input.txt"));

		Assert.True(ok);
		Assert.Equal(Read("textout", "expected.txt"), text);
		Assert.Equal(Read("textout", "expected-message.txt"), message);
	}

	[Fact]
	public void TextOutFailureNamesTheRule()
	{
		TextOutRules rules = TextOutRules.Parse(Read("textout", "error.xml"));
		(string? text, string message, bool ok) = rules.Apply(Read("textout", "input.txt"));

		Assert.False(ok);
		Assert.Null(text);
		Assert.Equal(Read("textout", "error-message.txt"), message);
	}

	[Fact]
	public void PythonWordCharacters()
	{

		// Python's \w takes the ZWNJ and a Devanagari vowel sign (a spacing mark); .NET's alone takes neither
		Assert.Matches(TextOutRules.PythonPattern(@"^\w+$"), "mi\u200Cravad");
		Assert.Matches(TextOutRules.PythonPattern(@"^\w+$"), "का");
		Assert.DoesNotMatch(TextOutRules.PythonPattern(@"end\Z"), "end\n");

		// An escaped backslash before w is left alone
		Assert.Equal(@"\\w", TextOutRules.PythonPattern(@"\\w"));
	}

	[Fact]
	public void PythonCaseMappings()
	{
		Assert.Equal("STRASSE", FullCase.Upper("straße"));
		Assert.Equal("FINE", FullCase.Upper("ﬁne"));
		Assert.Equal("I", FullCase.Upper("ı"));
		Assert.Equal("i̇stanbul", FullCase.Lower("İstanbul"));
		Assert.Equal("οδος σοφος.", FullCase.Lower("ΟΔΟΣ ΣΟΦΟΣ."));
		Assert.Equal("ǅemal Straße", PyStr.Title("ǆemal straße"));
		Assert.Equal("They'Re", PyStr.Title("they're"));
		Assert.Equal("Ss", PyStr.Capitalize("ß"));
	}

	[Fact]
	public void PythonStringMethods()
	{
		Assert.Equal(new[] { "a", "b", "c", "d" }, PyStr.SplitLines("a\u001Cb\r\nc" + (char)0x2028 + "d\n"));
		Assert.Equal("x", PyStr.Strip("\u001F x \u001C"));
		Assert.Equal(new[] { "a", "b" }, PyStr.Split(" a　 b "));
		Assert.True(PyStr.IsUpper("ⅫABC"));
		Assert.False(PyStr.IsUpper("ǅ"));
		Assert.True(PyStr.IsLower("ʰa"));
		Assert.Equal("aXbXc", TextOutRules.ReplaceAll("abc", "", "X")[1..^1]);
	}

	// A range list in PyStr.cs's format ("XXXX-YYYY XXXX ...") as a set of code points
	static HashSet<int> ParseRanges(string ranges)
	{
		var set = new HashSet<int>();

		foreach (string part in ranges.Split(' ', StringSplitOptions.RemoveEmptyEntries))
		{
			string[] ends = part.Split('-');
			int first = Convert.ToInt32(ends[0], 16);
			int last = ends.Length > 1 ? Convert.ToInt32(ends[1], 16) : first;

			for (int cp = first; cp <= last; cp++)
			{
				set.Add(cp);
			}
		}

		return set;
	}

	// A case-mapping object from the fixture ({"00DF": "0053 0053", ...}) as code point to string
	static Dictionary<int, string> ParseMapping(JsonElement mapping)
	{
		var map = new Dictionary<int, string>();

		foreach (JsonProperty entry in mapping.EnumerateObject())
		{
			map[Convert.ToInt32(entry.Name, 16)] = string.Concat(entry.Value.GetString()!.Split(' ').Select(hex => char.ConvertFromUtf32(Convert.ToInt32(hex, 16))));
		}

		return map;
	}

	// PyStr and FullCase against what Python does for every code point (fixtures/unicode, made by make_unicode_fixture.py), so a newer .NET or a newer Python fixture shows any table that's stale
	[Fact]
	public void PythonStrForEveryCodePoint()
	{
		using JsonDocument doc = JsonDocument.Parse(Read("unicode", "python-str.json"));
		JsonElement root = doc.RootElement;
		string unicode = root.GetProperty("unicode").GetString()!;

		// A fixture from a Python with newer Unicode data means the tables need a look even if nothing below differs
		Assert.True(unicode == PyStr.UnicodeVersion, $"The fixture is from Python {root.GetProperty("python").GetString()} (Unicode {unicode}) but PyStr's tables are for Unicode {PyStr.UnicodeVersion}. Check the tables against it, then update PyStr.UnicodeVersion.");

		Dictionary<int, string> upper = ParseMapping(root.GetProperty("upper"));
		Dictionary<int, string> lower = ParseMapping(root.GetProperty("lower"));
		Dictionary<int, string> title = ParseMapping(root.GetProperty("title"));
		HashSet<int> isUpper = ParseRanges(root.GetProperty("isupper").GetString()!);
		HashSet<int> isLower = ParseRanges(root.GetProperty("islower").GetString()!);
		HashSet<int> isTitle = ParseRanges(root.GetProperty("istitle").GetString()!);
		HashSet<int> isSpace = ParseRanges(root.GetProperty("isspace").GetString()!);
		HashSet<int> cased = ParseRanges(root.GetProperty("cased").GetString()!);
		HashSet<int> lineBreak = ParseRanges(root.GetProperty("linebreak").GetString()!);
		var differences = new List<string>();

		// Note a difference; past the first 50 only the count matters
		void Check<T>(int cp, string what, T expected, T actual)
		{

			if (!EqualityComparer<T>.Default.Equals(expected, actual))
			{
				differences.Add($"U+{cp:X4} {what}: Python {expected}, C# {actual}");
			}
		}

		for (int cp = 0; cp <= 0x10FFFF; cp++)
		{

			// Surrogates can't stand alone in a .NET string; the fixture leaves them out too
			if (cp >= 0xD800 && cp <= 0xDFFF)
			{
				continue;
			}

			string s = char.ConvertFromUtf32(cp);
			Check(cp, "upper()", upper.GetValueOrDefault(cp, s), PyStr.Upper(s));
			Check(cp, "lower()", lower.GetValueOrDefault(cp, s), PyStr.Lower(s));
			Check(cp, "title()", title.GetValueOrDefault(cp, s), PyStr.Title(s));
			Check(cp, "capitalize()", title.GetValueOrDefault(cp, s), PyStr.Capitalize(s));
			Check(cp, "isupper()", isUpper.Contains(cp), PyStr.IsUpper(s));
			Check(cp, "islower()", isLower.Contains(cp), PyStr.IsLower(s));
			Check(cp, "Uppercase", isUpper.Contains(cp), PyStr.IsUppercase(cp));
			Check(cp, "Lowercase", isLower.Contains(cp), PyStr.IsLowercase(cp));

			// For one character istitle() is true for upper case and title case alike, which is how Synthesis.IsTitle() uses these two
			Check(cp, "istitle()", isTitle.Contains(cp), PyStr.IsUppercase(cp) || PyStr.IsTitlecase(cp));
			Check(cp, "Cased", cased.Contains(cp), PyStr.IsCased(cp));
			Check(cp, "isspace()", isSpace.Contains(cp), PyStr.IsSpace(cp));
			Check(cp, "splitlines()", lineBreak.Contains(cp), PyStr.SplitLines("a" + s + "b").Count == 2);
		}

		Assert.True(differences.Count == 0, $"{differences.Count} differences from Python {root.GetProperty("python").GetString()}; regenerate PyStr's and FullCase's tables:\n" + string.Join("\n", differences.Take(50)));
	}
}
