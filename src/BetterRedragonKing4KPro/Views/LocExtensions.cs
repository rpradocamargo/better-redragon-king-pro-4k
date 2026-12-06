using System;
using System.Windows.Data;
using System.Windows.Markup;
using BetterRedragonKing4KPro.Core;

namespace BetterRedragonKing4KPro.Views
{
    /// <summary>{v:T key}: translated text that updates when the language changes.</summary>
    public sealed class TExtension : MarkupExtension
    {
        public TExtension() { }
        public TExtension(string key) { Key = key; }
        [ConstructorArgument("key")] public string Key { get; set; }

        public override object ProvideValue(IServiceProvider sp) =>
            new Binding("[" + Key + "]") { Source = Loc.I, Mode = BindingMode.OneWay }.ProvideValue(sp);
    }
}
