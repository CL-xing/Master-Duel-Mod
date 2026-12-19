using System.ComponentModel;
using Microsoft.UI.Xaml;

namespace MDStudio.Models;

/// <summary>普通 / 灵摆卡图页的卡片行。</summary>
public sealed class NormalArtCardItem : INotifyPropertyChanged
{
    public int Id { get; init; }
    public string Name { get; init; } = "";
    public int Real { get; init; }
    public bool Unreleased { get; init; }
    public bool UnknownSubtype { get; init; }
    public bool Locked { get; init; }
    public string SubtypeCn { get; init; } = "";

    public bool IsPlaceholder => Real > 0;
    public string IdText => $"#{Id}";
    public string Title => string.IsNullOrEmpty(Name) ? $"卡号 {Id}" : Name;
    public string SubText => IsPlaceholder ? $"#{Id} · 游戏用 #{Real}" : $"#{Id}";

    public Visibility UnreleasedVisibility =>
        Unreleased ? Visibility.Visible : Visibility.Collapsed;
    public Visibility UnknownSubtypeVisibility =>
        UnknownSubtype ? Visibility.Visible : Visibility.Collapsed;
    public Visibility PlaceholderTagVisibility =>
        IsPlaceholder ? Visibility.Visible : Visibility.Collapsed;

    public string? LockTip => UnknownSubtype
        ? "游戏出现未识别的卡型，已锁定"
        : Unreleased ? "这张卡还没上线，暂时不能修改"
        : Locked ? "卡数据无法解析，已禁用写入"
        : null;

    private bool _ourNormalArt;
    private bool _overframe;

    /// <summary>本工具给这张卡写过普通 512×512 或灵摆 512×1024 卡图。</summary>
    public bool OurNormalArt
    {
        get => _ourNormalArt;
        set
        {
            if (_ourNormalArt == value) return;
            _ourNormalArt = value;
            Notify(nameof(OurNormalArt), nameof(Tag), nameof(TagVisibility),
                   nameof(KindTag), nameof(TagTip));
        }
    }

    /// <summary>这张卡当前是超框卡图（官方或本工具做的）。</summary>
    public bool Overframe
    {
        get => _overframe;
        set
        {
            if (_overframe == value) return;
            _overframe = value;
            Notify(nameof(Overframe), nameof(Tag), nameof(TagVisibility),
                   nameof(KindTag), nameof(TagTip));
        }
    }

    public string Tag =>
        OurNormalArt ? "自改卡图" : Overframe ? "超框卡" : "";

    public Visibility TagVisibility =>
        Tag.Length > 0 ? Visibility.Visible : Visibility.Collapsed;

    public string KindTag =>
        OurNormalArt ? "self" : Overframe ? "official" : "none";

    public string TagTip =>
        OurNormalArt ? "本工具写入的普通 512×512 / 灵摆 512×1024 卡图"
        : Overframe ? "这张卡当前是超框卡图，请使用「超框卡图」页"
        : "";

    public event PropertyChangedEventHandler? PropertyChanged;

    private void Notify(params string[] names)
    {
        foreach (var n in names)
            PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(n));
    }
}
