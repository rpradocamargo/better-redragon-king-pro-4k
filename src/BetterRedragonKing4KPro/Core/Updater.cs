using System;
using System.Diagnostics;
using System.IO;
using System.Net;
using System.Security.Cryptography;
using System.Threading.Tasks;

namespace BetterRedragonKing4KPro.Core
{
    /// <summary>
    /// Self-update for the GitHub download. The Store build never uses it: Windows updates that one.
    /// The only network code in the app: it asks github.com which release is the latest, downloads that exe,
    /// checks it against the release's SHA-256 file, and starts it. The new exe then installs itself over the
    /// running copy exactly as if the user had downloaded it (see App.OnStartup / Installer).
    /// </summary>
    public sealed class Updater
    {
        private const string Releases = "https://github.com/rpradocamargo/better-redragon-king-pro-4k/releases/";
        private const string ExeName = "BetterRedragonKing4KPro.exe";
        private static readonly TimeSpan CheckEvery = TimeSpan.FromHours(24), RetryAfter = TimeSpan.FromHours(1);

        private static string StageDir => Path.Combine(Installer.InstallDir, "update");
        private static string StagedExe => Path.Combine(StageDir, ExeName);

        /// <summary>Only the installed GitHub copy updates itself.</summary>
        public static bool Supported => !Packaging.IsPackaged && Installer.IsRunningInstalled;

        private DateTime _nextCheck; // the first tick comes a minute after start
        private bool _busy, _ready;

        /// <summary>Called about once a minute on the UI thread. Downloads when due; installs when <paramref name="idle"/>.</summary>
        public async void Tick(bool enabled, Func<bool> idle)
        {
            if (!enabled || !Supported || _busy) return;
            if (!_ready && DateTime.UtcNow < _nextCheck) return;
            _busy = true;
            try
            {
                if (!_ready)
                {
                    _nextCheck = DateTime.UtcNow + RetryAfter;
                    _ready = await Task.Run(() => Download());
                    _nextCheck = DateTime.UtcNow + CheckEvery;
                }
                if (_ready && idle())
                {
                    _ready = false;
                    // It asks this copy to quit, replaces it and starts the new version in the tray.
                    using (Process.Start(new ProcessStartInfo(StagedExe, "--tray --updated") { UseShellExecute = false })) { }
                }
            }
            catch (Exception ex) { Trace.WriteLine("[M916] update failed: " + ex.Message); } // offline, blocked…: try again later
            finally { _busy = false; }
        }

        /// <summary>Removes the downloaded exe once the new version is running.</summary>
        public static void CleanUp()
        {
            if (!Supported) return;
            Task.Run(async () =>
            {
                for (int i = 0; i < 10 && Directory.Exists(StageDir); i++)
                {
                    try { Directory.Delete(StageDir, true); } catch { await Task.Delay(1000); }
                }
            });
        }

        /// <summary>True when a newer, verified release is waiting in the stage folder.</summary>
        private static bool Download()
        {
            var latest = LatestVersion();
            if (latest == null || latest <= Current) return false;

            string url = Releases + "download/v" + latest + "/" + ExeName;
            string want;
            using (var r = new StreamReader(Get(url + ".sha256").GetResponseStream()))
                want = r.ReadToEnd().Trim().Split(' ')[0];

            Directory.CreateDirectory(StageDir);
            using (var resp = Get(url))
            using (var from = resp.GetResponseStream())
            using (var to = File.Create(StagedExe)) from.CopyTo(to);

            string got;
            using (var sha = SHA256.Create())
            using (var f = File.OpenRead(StagedExe)) got = BitConverter.ToString(sha.ComputeHash(f)).Replace("-", "");
            var ver = FileVersionInfo.GetVersionInfo(StagedExe);
            if (!string.Equals(got, want, StringComparison.OrdinalIgnoreCase) ||
                new Version(ver.FileMajorPart, ver.FileMinorPart, ver.FileBuildPart) != latest)
            {
                File.Delete(StagedExe);
                throw new InvalidDataException("the download doesn't match release v" + latest);
            }
            return true;
        }

        private static Version Current
        {
            get { var v = typeof(Updater).Assembly.GetName().Version; return new Version(v.Major, v.Minor, v.Build); }
        }

        /// <summary>releases/latest redirects to releases/tag/vX.Y.Z, so the address alone tells the version.</summary>
        private static Version LatestVersion()
        {
            var req = Request(Releases + "latest");
            req.Method = "HEAD";
            req.AllowAutoRedirect = false;
            using (var resp = (HttpWebResponse)req.GetResponse())
            {
                string to = resp.Headers[HttpResponseHeader.Location] ?? "";
                int i = to.LastIndexOf("/tag/v", StringComparison.Ordinal);
                return i >= 0 && Version.TryParse(to.Substring(i + 6), out var v) && v.Build >= 0 && v.Revision < 0 ? v : null;
            }
        }

        private static WebResponse Get(string url) => Request(url).GetResponse();

        private static HttpWebRequest Request(string url)
        {
            var r = (HttpWebRequest)WebRequest.Create(url);
            r.UserAgent = "BetterRedragonKing4KPro";
            r.Timeout = r.ReadWriteTimeout = 30000;
            return r;
        }
    }
}
