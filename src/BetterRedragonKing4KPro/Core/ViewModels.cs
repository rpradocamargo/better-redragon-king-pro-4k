using System;
using System.Collections.Generic;
using System.Collections.ObjectModel;
using System.ComponentModel;
using System.Linq;
using System.Runtime.CompilerServices;
using System.Threading.Tasks;
using System.Windows.Input;
using System.Windows.Threading;
using BetterRedragonKing4KPro.Hid;

namespace BetterRedragonKing4KPro.Core
{
    public abstract class Observable : INotifyPropertyChanged
    {
        public event PropertyChangedEventHandler PropertyChanged;
        protected void Raise([CallerMemberName] string name = null) => PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(name));
        protected void RaiseAll() => PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(string.Empty));
        protected bool Set<T>(ref T field, T value, [CallerMemberName] string name = null)
        {
            if (EqualityComparer<T>.Default.Equals(field, value)) return false;
            field = value; Raise(name); return true;
        }
    }

    public sealed class RelayCommand : ICommand
    {
        private readonly Action<object> _run;
        public RelayCommand(Action<object> run) { _run = run; }
        public event EventHandler CanExecuteChanged { add { } remove { } }
        public bool CanExecute(object p) => true;
        public void Execute(object p) => _run(p);
    }

    public sealed class Option : Observable
    {
        private bool _enabled = true;
        private string _label;
        public object Value { get; set; }
        /// <summary>Computed label (translated text); takes precedence over a fixed label.</summary>
        public Func<string> LabelFn { get; set; }
        public string Label { get => LabelFn != null ? LabelFn() : _label; set => _label = value; }
        public void Refresh() => Raise(nameof(Label));
        public override string ToString() => Label;
        public string Hint { get; set; }
        public bool IsEnabled { get => _enabled; set => Set(ref _enabled, value); }
    }

    public sealed class StageVm : Observable
    {
        private int _dpi; private bool _active, _enabled;
        public int Index { get; set; }
        public string Number => (Index + 1).ToString();
        public int Dpi { get => _dpi; set { if (Set(ref _dpi, value)) Raise(nameof(DpiText)); } }
        public string DpiText => _dpi.ToString("N0");
        public string Label => Loc.F("perf.stage", Number);
        public void Refresh() { Raise(nameof(Label)); Raise(nameof(DpiText)); }
        public bool IsActive { get => _active; set => Set(ref _active, value); }
        public bool IsEnabled { get => _enabled; set => Set(ref _enabled, value); }
    }

    public sealed class ButtonRowVm : Observable
    {
        private readonly Action<ButtonRowVm, string> _changed;
        private string _action;
        internal bool Syncing;
        public ButtonRowVm(Action<ButtonRowVm, string> changed) { _changed = changed; }
        public int Index { get; set; }
        public string Name => Loc.T("btn.name." + Index);
        public string Glyph { get; set; }
        public string Action
        {
            get => _action;
            set { if (Set(ref _action, value)) { Raise(nameof(ActionText)); if (!Syncing && value != null) _changed(this, value); } }
        }
        public string ActionText => _action == null ? "—" : Loc.T("act." + _action);
        public void Refresh() { Raise(nameof(Name)); Raise(nameof(ActionText)); }
    }

    public sealed class MainViewModel : Observable
    {
        private readonly DeviceService _svc;
        private readonly AppSettings _settings;
        private readonly DispatcherTimer _dpiTimer, _debounceTimer;
        private Snapshot _snap;
        private bool _syncing;

        public event Action<string, bool> Toast;

        public MainViewModel(DeviceService svc, AppSettings settings)
        {
            _svc = svc; _settings = settings;
            _dpiTimer = new DispatcherTimer { Interval = TimeSpan.FromMilliseconds(450) };
            _dpiTimer.Tick += (s, e) => { _dpiTimer.Stop(); CommitStageDpi(); };
            _debounceTimer = new DispatcherTimer { Interval = TimeSpan.FromMilliseconds(400) };
            _debounceTimer.Tick += (s, e) => { _debounceTimer.Stop(); CommitDebounce(); };

            for (int i = 0; i < M916Device.MaxStages; i++) Stages.Add(new StageVm { Index = i, Dpi = 800 });
            StageCountOptions = Enumerable.Range(1, 8).Select(i => new Option { Value = i, Label = i.ToString() }).ToList();
            PollingOptions = M916Device.PollingRates.Select(r => new Option { Value = r, Label = r >= 1000 ? (r / 1000) + "K" : r.ToString(), Hint = r + " Hz" }).ToList();
            LiftOffOptions = M916Device.LiftOffOptions.Select(v => new Option { Value = v, LabelFn = () => Loc.T("lift." + v) }).ToList();
            SleepOptions = new[] { 1, 3, 6, 12, 30, 60, 180 }.Select(u => new Option { Value = u, LabelFn = () => Duration(u * 10) }).ToList();
            ThresholdOptions = new[] { 10, 15, 20, 30 }.Select(v => new Option { Value = v, Label = v + "%" }).ToList();
            IntervalOptions = new[] { 30, 60, 120, 300 }.Select(sec => new Option { Value = sec, LabelFn = () => Duration(sec) }).ToList();
            ActionOptions = M916Device.ButtonActions.Select(a => new Option { Value = a.Label, LabelFn = () => Loc.T("act." + a.Label) }).ToList();
            DpiPresets = new[] { 400, 800, 1600, 3200, 6400, 12800, 26000 }.Select(d => new Option { Value = d, LabelFn = () => d.ToString("N0") }).ToList();
            ThemeOptions = new[] { "System", "Light", "Dark" }.Select(t => new Option { Value = t, LabelFn = () => Loc.T("theme." + t) }).ToList();
            LanguageOptions = new[] { new Option { Value = "System", LabelFn = () => Loc.F("set.language.system", Loc.Languages.First(l => l.Key == Loc.SystemLanguage()).Value) } }
                .Concat(Loc.Languages.Select(l => new Option { Value = l.Key, Label = l.Value })).ToList();
            string[] glyphs = { "L", "R", "M", "B", "F", "D" };
            for (int i = 0; i < glyphs.Length; i++) Buttons.Add(new ButtonRowVm(OnButtonChanged) { Index = i, Glyph = glyphs[i] });
            Loc.Changed += OnLanguageChanged;

            SetActiveStageCommand = new RelayCommand(p => SetActiveStage());
            PresetCommand = new RelayCommand(p => { if (int.TryParse(p?.ToString(), out var v)) EditDpi = v; });
            NudgeCommand = new RelayCommand(p => { if (int.TryParse(p?.ToString(), out var v)) EditDpi = EditDpi + v; });
            RefreshCommand = new RelayCommand(p => _svc.RequestPoll(full: true));
            OpenUrlCommand = new RelayCommand(p => { try { System.Diagnostics.Process.Start(p.ToString()); } catch { } });
            NavCommand = new RelayCommand(p => Page = p?.ToString());
            ToggleThemeCommand = new RelayCommand(p => Theme = ThemeManager.IsDark ? "Light" : "Dark");
        }

        // ------------------------------------------------------------------ navigation
        private string _page = "overview";
        public string Page
        {
            get => _page;
            set { if (Set(ref _page, value)) { Raise(nameof(IsOverview)); Raise(nameof(IsPerformance)); Raise(nameof(IsButtons)); Raise(nameof(IsAdvanced)); Raise(nameof(IsSettings)); Raise(nameof(PageTitle)); } }
        }
        public bool IsOverview { get => _page == "overview"; set { if (value) Page = "overview"; } }
        public bool IsPerformance { get => _page == "performance"; set { if (value) Page = "performance"; } }
        public bool IsButtons { get => _page == "buttons"; set { if (value) Page = "buttons"; } }
        public bool IsAdvanced { get => _page == "advanced"; set { if (value) Page = "advanced"; } }
        public bool IsSettings { get => _page == "settings"; set { if (value) Page = "settings"; } }
        public string PageTitle => Loc.T("nav." + _page);

        public ICommand SetActiveStageCommand { get; }
        public ICommand PresetCommand { get; }
        public ICommand NudgeCommand { get; }
        public ICommand RefreshCommand { get; }
        public ICommand OpenUrlCommand { get; }
        public ICommand NavCommand { get; }
        public ICommand ToggleThemeCommand { get; }

        // ------------------------------------------------------------------ status
        public LinkStatus Status => _snap?.Status ?? LinkStatus.Searching;
        public bool IsOnline => Status == LinkStatus.Online;
        public bool HasState => _snap?.State != null;
        public bool CanEdit => IsOnline && HasState;
        public string StatusText => Loc.T(
            Status == LinkStatus.Online ? "status.connected" : Status == LinkStatus.Asleep ? "status.asleep" : Status == LinkStatus.Disconnected ? "status.disconnected" : "status.searching");
        public string StatusColor => ThemeManager.IsDark
            ? (Status == LinkStatus.Online ? "#5EE38A" : Status == LinkStatus.Asleep ? "#FCE100" : "#FF99A4")
            : (Status == LinkStatus.Online ? "#0F7B3F" : Status == LinkStatus.Asleep ? "#9D5D00" : "#C42B1C");
        public string Message => _snap?.Message == null ? null : Loc.T(_snap.Message);
        private ConnectionKind? Conn => _snap?.Connection ?? _snap?.State?.Connection;
        public bool HasConnection => Conn.HasValue;
        public bool IsWireless => Conn == ConnectionKind.Wireless;
        public string ConnectionText => !HasConnection ? "—" : Loc.T(IsWireless ? "conn.wireless" : "conn.wired");
        public string ConnectionGlyph => !HasConnection ? "" : IsWireless ? "" : "";
        public string VidPid => !HasConnection ? "—" : $"0x3554 / 0x{(IsWireless ? M916Device.WirelessPid : M916Device.WiredPid):X4}";
        public string LastSeenText
        {
            get
            {
                DateTime t = _snap != null && _snap.LastSeen != default ? _snap.LastSeen
                    : _settings.LastBatteryTicks > 0 ? new DateTime(_settings.LastBatteryTicks) : default;
                if (t == default) return "—";
                var ago = DateTime.Now - t;
                if (ago.TotalSeconds < 15) return Loc.T("time.justnow");
                if (ago.TotalMinutes < 1) return Loc.F("time.secondsago", (int)ago.TotalSeconds);
                if (ago.TotalHours < 1) return Loc.F("time.minutesago", (int)ago.TotalMinutes);
                if (ago.TotalDays < 1) return t.ToString("t");
                return t.ToString("g");
            }
        }
        public string UpdatedText => Loc.F("ov.updated", LastSeenText);

        /// <summary>Live value, or the last value seen (persisted) while the mouse sleeps.</summary>
        public int? BatteryPercent => _snap?.State?.BatteryPercent ?? (_settings.LastBattery >= 0 ? _settings.LastBattery : (int?)null);
        public bool BatteryIsLive => IsOnline && _snap?.State?.BatteryPercent != null;
        public string BatteryText => BatteryPercent.HasValue ? BatteryPercent + "%" : "—";
        public double BatteryFraction => (BatteryPercent ?? 0) / 100.0;
        public bool Charging => IsOnline && _snap?.State?.Charging == true;
        public string BatteryStateText => Loc.T(!BatteryPercent.HasValue ? "battery.unknown" : !BatteryIsLive ? "battery.lastknown" : Charging ? "battery.charging" : IsWireless ? "battery.onbattery" : "battery.discharging");
        public string BatteryColor
        {
            get
            {
                if (ThemeManager.IsDark) { var c = TrayIcon.LevelColor(BatteryPercent, Charging); return $"#{c.R:X2}{c.G:X2}{c.B:X2}"; }
                int? p = BatteryPercent;
                return Charging ? "#0F7B3F" : !p.HasValue ? "#8A8A8A" : p <= 15 ? "#C42B1C" : p <= 30 ? "#9D5D00" : "#0F7B3F";
            }
        }

        public int Dpi => _snap?.State?.Dpi ?? 0;
        public string DpiText => HasState ? Dpi.ToString("N0") : "—";
        public string PollingText => HasState ? (_snap.State.PollingHz).ToString("N0") + " Hz" : "—";
        public string LiftOffText => _snap?.State?.LiftOff is string l ? Loc.T("lift." + l) : "—";
        public string StageSummary => HasState ? Loc.F("ov.stage", _snap.State.ActiveStage + 1, _snap.State.StageCount) : "";
        public string DebounceText => HasState && _snap.State.DebounceMs.HasValue ? Loc.F("unit.ms", _snap.State.DebounceMs) : "—";
        public string SleepText => SleepOptions.FirstOrDefault(o => Equals(o.Value, SleepUnits))?.Label ?? "—";

        // ------------------------------------------------------------------ performance
        public ObservableCollection<StageVm> Stages { get; } = new ObservableCollection<StageVm>();
        public List<Option> StageCountOptions { get; }
        public List<Option> PollingOptions { get; }
        public List<Option> LiftOffOptions { get; }
        public List<Option> SleepOptions { get; }
        public List<Option> ThresholdOptions { get; }
        public List<Option> IntervalOptions { get; }
        public List<Option> ActionOptions { get; }
        public List<Option> DpiPresets { get; }
        public List<Option> LanguageOptions { get; }
        public ObservableCollection<ButtonRowVm> Buttons { get; } = new ObservableCollection<ButtonRowVm>();

        private int _stageCount = 1;
        public int StageCount
        {
            get => _stageCount;
            set
            {
                if (!Set(ref _stageCount, value)) return;
                UpdateStageFlags();
                if (_syncing) return;
                int v = value;
                Write(d => d.SetStageCount(v), s => { s.StageCount = v; if (s.ActiveStage >= v) s.ActiveStage = v - 1; }, Loc.F("toast.stages", v));
            }
        }

        private int _selectedStage;
        public int SelectedStage
        {
            get => _selectedStage;
            set
            {
                if (value < 0) return;
                if (_dpiTimer.IsEnabled) { _dpiTimer.Stop(); CommitStageDpi(); }
                if (Set(ref _selectedStage, value))
                {
                    _editDpi = Stages[value].Dpi;
                    Raise(nameof(EditDpi)); Raise(nameof(EditDpiText)); Raise(nameof(EditDpiDisplay)); Raise(nameof(SelectedIsActive)); Raise(nameof(SelectedStageLabel));
                }
            }
        }
        public string SelectedStageLabel => Loc.F("perf.stage", _selectedStage + 1);
        public bool SelectedIsActive => HasState && _snap.State.ActiveStage == _selectedStage;

        private double _editDpi = 800;
        public double EditDpi
        {
            get => _editDpi;
            set
            {
                double v = Math.Round(Math.Max(M916Device.MinDpi, Math.Min(M916Device.MaxDpi, value)) / 50.0) * 50;
                if (!Set(ref _editDpi, v)) return;
                Raise(nameof(EditDpiText)); Raise(nameof(EditDpiDisplay));
                if (_syncing) return;
                Stages[_selectedStage].Dpi = (int)v;
                _dpiTimer.Stop(); _dpiTimer.Start();
            }
        }
        public string EditDpiDisplay => ((int)_editDpi).ToString("N0");
        public string EditDpiText
        {
            get => ((int)_editDpi).ToString();
            set { if (int.TryParse(new string((value ?? "").Where(char.IsDigit).ToArray()), out var v)) EditDpi = v; else Raise(); }
        }

        private void CommitStageDpi()
        {
            int stage = _selectedStage, dpi = (int)_editDpi;
            if (!HasState || _snap.State.Stages[stage] == dpi) return;
            Write(d => d.SetStageDpi(stage, dpi), s => s.Stages[stage] = dpi, Loc.F("toast.stagedpi", stage + 1, dpi.ToString("N0")));
        }

        private void SetActiveStage()
        {
            int stage = _selectedStage;
            if (stage >= _stageCount) { Toast?.Invoke(Loc.F("toast.stagedisabled", stage + 1), true); return; }
            Write(d => d.SetActiveStage(stage), s => s.ActiveStage = stage, Loc.F("toast.stageactive", stage + 1));
        }

        private int _pollingHz;
        public int PollingHz
        {
            get => _pollingHz;
            set
            {
                if (!Set(ref _pollingHz, value) || _syncing || value == 0) return;
                int v = value;
                Write(d => d.SetPollingRate(v), s => s.PollingHz = v, Loc.F("toast.polling", v.ToString("N0")));
            }
        }

        private string _liftOff;
        public string LiftOff
        {
            get => _liftOff;
            set
            {
                if (!Set(ref _liftOff, value) || _syncing || value == null) return;
                string v = value;
                Write(d => d.SetLiftOff(v), s => s.LiftOff = v, Loc.F("toast.liftoff", Loc.T("lift." + v)));
            }
        }

        // ------------------------------------------------------------------ advanced
        private double _debounce;
        public double Debounce
        {
            get => _debounce;
            set { if (Set(ref _debounce, Math.Round(value))) { Raise(nameof(DebounceLabel)); if (!_syncing) { _debounceTimer.Stop(); _debounceTimer.Start(); } } }
        }
        public string DebounceLabel => Loc.F("unit.ms", (int)_debounce);
        private void CommitDebounce()
        {
            int v = (int)_debounce;
            Write(d => d.SetDebounce(v), s => s.DebounceMs = v, Loc.F("toast.debounce", v));
        }

        private bool _motionSync, _angleSnap, _ripple, _perf;
        public bool MotionSync { get => _motionSync; set { if (Set(ref _motionSync, value) && !_syncing) { var v = value; Write(d => d.SetMotionSync(v), s => s.MotionSync = v, OnOff("adv.motionsync", v)); } } }
        public bool AngleSnapping { get => _angleSnap; set { if (Set(ref _angleSnap, value) && !_syncing) { var v = value; Write(d => d.SetAngleSnapping(v), s => s.AngleSnapping = v, OnOff("adv.anglesnap", v)); } } }
        public bool RippleControl { get => _ripple; set { if (Set(ref _ripple, value) && !_syncing) { var v = value; Write(d => d.SetRippleControl(v), s => s.RippleControl = v, OnOff("adv.ripple", v)); } } }
        public bool PerformanceMode { get => _perf; set { if (Set(ref _perf, value) && !_syncing) { var v = value; Write(d => d.SetPerformanceMode(v), s => s.PerformanceMode = v, OnOff("adv.perf", v)); } } }

        private int _sleepUnits;
        public int SleepUnits
        {
            get => _sleepUnits;
            set
            {
                if (!Set(ref _sleepUnits, value) || _syncing || value == 0) return;
                int v = value; string label = SleepOptions.FirstOrDefault(o => Equals(o.Value, v))?.Label;
                Write(d => d.SetSleepTimeout(v), s => s.SleepUnits = v, Loc.F("toast.sleep", label));
            }
        }

        private void OnButtonChanged(ButtonRowVm row, string action)
        {
            if (_syncing) return;
            int i = row.Index;
            Write(d => d.SetButton(i, action), s => s.Buttons[i] = action, Loc.F("toast.button", row.Name, Loc.T("act." + action)));
        }

        // ------------------------------------------------------------------ app settings
        public bool StartWithWindows
        {
            get { try { return AppSettings.StartWithWindows; } catch { return false; } }
            set { try { AppSettings.StartWithWindows = value; } catch (Exception ex) { Toast?.Invoke(ex.Message, true); } Raise(); }
        }
        public bool LowBatteryAlert { get => _settings.LowBatteryAlert; set { _settings.LowBatteryAlert = value; _settings.Save(); Raise(); } }
        public int LowBatteryThreshold { get => _settings.LowBatteryThreshold; set { _settings.LowBatteryThreshold = value; _settings.Save(); Raise(); } }
        public bool ChargedAlert { get => _settings.ChargedAlert; set { _settings.ChargedAlert = value; _settings.Save(); Raise(); } }
        public bool TrayShowsPercent { get => _settings.TrayShowsPercent; set { _settings.TrayShowsPercent = value; _settings.Save(); Raise(); TrayStyleChanged?.Invoke(); } }
        public int BackgroundInterval
        {
            get => _settings.BackgroundIntervalSeconds;
            set { _settings.BackgroundIntervalSeconds = value; _svc.BackgroundIntervalSeconds = value; _settings.Save(); Raise(); }
        }
        public event Action TrayStyleChanged;

        public List<Option> ThemeOptions { get; }

        public string Language
        {
            get => Loc.Choice;
            set
            {
                if (value == null || value == Loc.Choice) return;
                _settings.Language = value; _settings.Save();
                Loc.Apply(value);
            }
        }

        private static string Duration(int seconds) => seconds < 60 ? Loc.F("unit.s", seconds) : Loc.F("unit.min", seconds / 60);
        private static string OnOff(string key, bool on) => Loc.F(on ? "toast.on" : "toast.off", Loc.T(key));

        /// <summary>Language switched: refresh every text built in code.</summary>
        private void OnLanguageChanged()
        {
            foreach (var list in new[] { PollingOptions, LiftOffOptions, SleepOptions, ThresholdOptions, IntervalOptions, ActionOptions, DpiPresets, ThemeOptions, LanguageOptions })
                foreach (var o in list) o.Refresh();
            foreach (var st in Stages) st.Refresh();
            foreach (var b in Buttons) b.Refresh();
            RaiseAll();
        }
        public string Theme
        {
            get => ThemeManager.Mode.ToString();
            set
            {
                var mode = ThemeManager.Parse(value);
                _settings.Theme = mode.ToString(); _settings.Save();
                ThemeManager.Apply(mode);
                Raise();
            }
        }
        /// <summary>Theme switched (by the user or by Windows): re-evaluate the colours computed in code.</summary>
        public void OnThemeChanged() { Raise(nameof(StatusColor)); Raise(nameof(BatteryColor)); Raise(nameof(HeaderHintColor)); Raise(nameof(Theme)); Raise(nameof(IsDarkTheme)); Raise(nameof(ThemeLabel)); }

        /// <summary>Top-bar switch: flips between Light and Dark (Settings still offers System).</summary>
        public bool IsDarkTheme => ThemeManager.IsDark;
        public string ThemeLabel => Loc.T(ThemeManager.IsDark ? "top.theme.dark" : "top.theme.light");

        public string DonateUrl => "https://www.paypal.com/donate/?hosted_button_id=7V8NP5HAPYMB6";
        public string Version => "v" + typeof(MainViewModel).Assembly.GetName().Version.ToString(3);

        // ------------------------------------------------------------------ sync
        public void Apply(Snapshot snap)
        {
            _snap = snap;
            var st = snap?.State;
            _syncing = true;
            try
            {
                if (st != null)
                {
                    _stageCount = st.StageCount;
                    for (int i = 0; i < Stages.Count; i++)
                    {
                        if (!(_dpiTimer.IsEnabled && i == _selectedStage)) Stages[i].Dpi = st.Stages[i];
                        Stages[i].IsActive = i == st.ActiveStage;
                    }
                    UpdateStageFlags();
                    if (!_dpiTimer.IsEnabled) _editDpi = st.Stages[_selectedStage];
                    _pollingHz = st.PollingHz;
                    foreach (var o in PollingOptions) o.IsEnabled = (int)o.Value <= st.MaxPollingHz;
                    _liftOff = st.LiftOff;
                    if (!_debounceTimer.IsEnabled) _debounce = st.DebounceMs ?? 0;
                    _motionSync = st.MotionSync; _angleSnap = st.AngleSnapping; _ripple = st.RippleControl; _perf = st.PerformanceMode;
                    _sleepUnits = st.SleepUnits ?? 0;
                    foreach (var b in Buttons) { b.Syncing = true; b.Action = st.Buttons[b.Index]; b.Syncing = false; }
                }
                RaiseAll();
            }
            finally { _syncing = false; }
        }

        private void UpdateStageFlags()
        {
            foreach (var s in Stages) s.IsEnabled = s.Index < _stageCount;
        }

        private int _pendingWrites;
        public bool IsSaving => _pendingWrites > 0;

        private async void Write(Action<M916Device> op, Action<MouseState> apply, string ok)
        {
            _pendingWrites++; RaiseHeader();
            string err;
            try { err = await _svc.Apply(op, apply); }
            finally { _pendingWrites--; RaiseHeader(); }
            Toast?.Invoke(err == null ? ok : Loc.F("toast.failed", Loc.T(err)), err != null);
        }

        private void RaiseHeader() { Raise(nameof(IsSaving)); Raise(nameof(HeaderHint)); Raise(nameof(ShowHeaderHint)); }

        /// <summary>One calm line in the page header: what's happening right now, only when it matters.</summary>
        public string HeaderHint =>
            IsSaving ? Loc.T("hint.saving") :
            Status == LinkStatus.Asleep ? Loc.T("hint.asleep") :
            Status == LinkStatus.Disconnected ? Loc.T("hint.disconnected") :
            Status == LinkStatus.Searching ? Loc.T("hint.searching") : null;
        public bool ShowHeaderHint => HeaderHint != null;
        public string HeaderHintColor => IsSaving ? (ThemeManager.IsDark ? "#9DFFFFFF" : "#8A000000") : StatusColor;
        public string MaxPollingShort => HasState ? Loc.F("ov.maxpolling", _snap.State.MaxPollingHz.ToString("N0")) : "";
        public string MouseFirmwareText => HasState ? (_snap.State.MouseFirmware ?? "—") : "—";
        public string ReceiverFirmwareText => HasState && IsWireless ? (_snap.State.DongleFirmware ?? "—") : "—";
    }
}
