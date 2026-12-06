using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Threading;

namespace BetterRedragonKing4KPro.Core
{
    /// <summary>
    /// UI translations. Each language is a "key = value" text file in Lang/, embedded in the exe.
    /// English (Lang/en.txt) defines every key; a missing translation falls back to English.
    /// "System" follows the Windows display language.
    /// </summary>
    public sealed class Loc : INotifyPropertyChanged
    {
        public static readonly Loc I = new Loc();

        /// <summary>Supported languages: code, native name. The code is also the Lang/ file name.</summary>
        public static readonly IReadOnlyList<KeyValuePair<string, string>> Languages = new[]
        {
            Pair("en", "English"),
            Pair("de", "Deutsch"),
            Pair("es", "Español"),
            Pair("fr", "Français"),
            Pair("it", "Italiano"),
            Pair("pt-BR", "Português (Brasil)"),
            Pair("ru", "Русский"),
            Pair("ja", "日本語"),
            Pair("ko", "한국어"),
            Pair("zh-Hans", "简体中文"),
        };

        // Captured before Apply() changes the thread cultures.
        private static readonly CultureInfo OsUi = CultureInfo.CurrentUICulture;
        private static readonly Dictionary<string, string> English = Read("en");
        private Dictionary<string, string> _table = English;

        public event PropertyChangedEventHandler PropertyChanged;
        /// <summary>Raised after the language changes, for text built in code (tray menu, view model).</summary>
        public static event Action Changed;

        /// <summary>The language in use (a code from <see cref="Languages"/>).</summary>
        public static string Current { get; private set; } = "en";

        /// <summary>The saved choice: "System" or a language code.</summary>
        public static string Choice { get; private set; } = "System";

        public string this[string key] => T(key);

        public static string T(string key) =>
            I._table.TryGetValue(key, out var v) || English.TryGetValue(key, out v) ? v : key;

        public static string F(string key, params object[] args)
        {
            try { return string.Format(CultureInfo.CurrentCulture, T(key), args); }
            catch (FormatException) { return T(key); }
        }

        /// <summary>Maps the Windows display language to a supported language code.</summary>
        public static string SystemLanguage()
        {
            string two = OsUi.TwoLetterISOLanguageName;
            if (two == "pt") return "pt-BR";
            if (two == "zh") return "zh-Hans";
            return Languages.Any(l => l.Key == two) ? two : "en";
        }

        /// <summary>Applies "System" or a language code and notifies every binding.</summary>
        public static void Apply(string choice)
        {
            Choice = string.IsNullOrWhiteSpace(choice) || !Languages.Any(l => l.Key == choice) ? "System" : choice;
            Current = Choice == "System" ? SystemLanguage() : Choice;
            I._table = Current == "en" ? English : Read(Current);

            // Numbers and dates follow the language (26.000 DPI in German, 26,000 in English).
            var culture = CultureInfo.GetCultureInfo(Current == "zh-Hans" ? "zh-CN" : Current == "en" ? "en-US" : Current);
            CultureInfo.DefaultThreadCurrentCulture = culture;
            CultureInfo.DefaultThreadCurrentUICulture = culture;
            Thread.CurrentThread.CurrentCulture = culture;
            Thread.CurrentThread.CurrentUICulture = culture;

            I.PropertyChanged?.Invoke(I, new PropertyChangedEventArgs("Item[]"));
            Changed?.Invoke();
        }

        private static KeyValuePair<string, string> Pair(string k, string v) => new KeyValuePair<string, string>(k, v);

        private static Dictionary<string, string> Read(string code)
        {
            var d = new Dictionary<string, string>(StringComparer.Ordinal);
            var asm = typeof(Loc).Assembly;
            string res = asm.GetManifestResourceNames().FirstOrDefault(n => n.EndsWith(".Lang." + code + ".txt", StringComparison.OrdinalIgnoreCase));
            if (res == null) return d;
            using (var s = asm.GetManifestResourceStream(res))
            using (var r = new StreamReader(s, System.Text.Encoding.UTF8))
            {
                string line;
                while ((line = r.ReadLine()) != null)
                {
                    if (line.Length == 0 || line[0] == '#') continue;
                    int i = line.IndexOf(" = ", StringComparison.Ordinal);
                    if (i <= 0) continue;
                    d[line.Substring(0, i).Trim()] = line.Substring(i + 3).Replace("\\n", "\n");
                }
            }
            return d;
        }
    }
}
