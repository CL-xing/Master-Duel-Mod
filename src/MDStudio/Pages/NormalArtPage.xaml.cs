using System.Collections.ObjectModel;
using System.Text.Json;
using MDStudio.Models;
using MDStudio.Services;
using Microsoft.UI.Xaml;
using Microsoft.UI.Xaml.Controls;
using Microsoft.UI.Xaml.Controls.Primitives;
using Microsoft.UI.Xaml.Media;
using Microsoft.UI.Xaml.Media.Imaging;
using Microsoft.UI.Xaml.Navigation;
using Windows.Foundation;
using Windows.Storage.Pickers;

namespace MDStudio.Pages;

/// <summary>
/// 普通 / 灵摆卡图页：替换普通 512×512 或灵摆 512×1024 的插图纹理，不登记超框。
///
/// 游戏里普通卡图的 bundle 与超框卡图共用同一个资源
/// （Card/Images/Illust/tcg/&lt;卡号&gt;）。这里只允许当前尺寸与卡型相符、且没有
/// 超框登记的卡：超框卡走「超框卡图」页。目标尺寸由卡框/卡种决定；超出目标比例的
/// 图片按 cover 方式缩放，再用“水平/垂直裁剪位置”滑块决定截哪一段。
/// </summary>
public sealed partial class NormalArtPage : Page
{
    private readonly ObservableCollection<NormalArtCardItem> _shown = new();
    private readonly HashSet<int> _ourIds = new();
    private readonly HashSet<int> _overframeIds = new();
    private readonly TranslateTransform _artShift = new();
    private NormalArtCardItem? _current;
    private string? _imagePath;
    private BitmapImage? _selectedBmp;
    private bool _ready;
    private bool _eligible;
    private bool _ours;
    private bool _locked;
    private bool _cropReady;
    private double _viewportW = 288, _viewportH = 288;
    private int _targetW = 512, _targetH = 512;
    private int _selectGen;
    private bool _suppressSelect;
    private CancellationTokenSource? _searchCts;

    private const int SearchLimit = 200;
    private const string LoadingHint = "正在读取卡片数据…";

    public NormalArtPage()
    {
        InitializeComponent();
        CardList.ItemsSource = _shown;
        ArtImg.RenderTransform = _artShift;
        _cropReady = true;
        ClearDetail();
        _ready = true;
    }

    protected override async void OnNavigatedTo(NavigationEventArgs e)
    {
        base.OnNavigatedTo(e);
        App.MainBusyChanged -= OnMainBusy;
        App.MainBusyChanged += OnMainBusy;
        ApplyMainBusy();
        if (App.Engine is null)
        {
            SetStatus("引擎没有启动：" + (App.EngineError ?? "未知原因"));
            return;
        }
        if (App.MainBusy && _shown.Count > 0) return;

        SetBusy(true, "正在读取卡图状态…");
        try
        {
            await RefreshGateAsync();
        }
        catch (Exception ex)
        {
            SetStatus("读取状态失败：" + ex.Message);
        }
        await SearchAsync("");
    }

    protected override void OnNavigatedFrom(NavigationEventArgs e)
    {
        base.OnNavigatedFrom(e);
        App.MainBusyChanged -= OnMainBusy;
    }

    // --------------------------------------------------------------- 状态与列表
    private async Task RefreshGateAsync()
    {
        if (App.Engine is not { } engine) return;
        var ours = await engine.CallAsync("normalart.gate");
        _ourIds.Clear();
        ReadIds(ours, "cards", _ourIds);

        _overframeIds.Clear();
        try
        {
            var of = await engine.CallAsync("overframe.gate");
            ReadIds(of, "official", _overframeIds);
            ReadIds(of, "ours", _overframeIds);
        }
        catch
        {
            // 超框登记表读不到只影响行标签，不影响普通/灵摆卡图功能。
        }
        Retag();
    }

    private static void ReadIds(JsonElement root, string key, HashSet<int> into)
    {
        if (root.ValueKind != JsonValueKind.Object ||
            !root.TryGetProperty(key, out var arr) || arr.ValueKind != JsonValueKind.Array)
            return;
        foreach (var c in arr.EnumerateArray())
            if (c.TryGetInt32(out var cid)) into.Add(cid);
    }

    private void Retag()
    {
        foreach (var c in _shown)
        {
            c.OurNormalArt = _ourIds.Contains(c.Id);
            c.Overframe = _overframeIds.Contains(c.Id);
        }
    }

    private void SearchBox_TextChanged(object sender, TextChangedEventArgs e)
    {
        if (_ready) _ = SearchAsync(SearchBox.Text.Trim());
    }

    private async void RefreshButton_Click(object sender, RoutedEventArgs e)
    {
        try
        {
            await RefreshGateAsync();
        }
        catch (Exception ex)
        {
            SetStatus("刷新失败：" + ex.Message);
            return;
        }
        await SearchAsync(SearchBox.Text.Trim());
    }

    private async Task SearchAsync(string q)
    {
        if (App.Engine is not { } engine)
        {
            SetBusy(false, null);
            return;
        }
        _searchCts?.Cancel();
        var cts = new CancellationTokenSource();
        _searchCts = cts;
        try
        {
            if (q.Length > 0) await Task.Delay(250, cts.Token);
        }
        catch (OperationCanceledException)
        {
            return;
        }

        _ = RevealHintAsync(cts.Token);
        SetBusy(true, null);
        try
        {
            var data = await engine.CallAsync("cards.search", new Dictionary<string, object?>
            {
                ["q"] = q,
                ["limit"] = SearchLimit,
                ["has_anim"] = false,
            });
            if (cts.IsCancellationRequested) return;

            var keepId = _current?.Id ?? 0;
            var cards = ParseCards(data);
            var found = keepId > 0 ? cards.FirstOrDefault(c => c.Id == keepId) : null;

            _suppressSelect = true;
            try
            {
                _shown.Clear();
                foreach (var c in cards)
                {
                    c.OurNormalArt = _ourIds.Contains(c.Id);
                    c.Overframe = _overframeIds.Contains(c.Id);
                    _shown.Add(c);
                }
                CardList.SelectedItem = found;
            }
            finally
            {
                _suppressSelect = false;
            }

            EmptyHint.Text = q.Length == 0 ? "没有可显示的卡" : $"「{q}」没有找到卡";
            EmptyHint.Visibility = _shown.Count == 0 ? Visibility.Visible : Visibility.Collapsed;

            var total = data.ValueKind == JsonValueKind.Object
                        && data.TryGetProperty("count", out var cv)
                        && cv.ValueKind == JsonValueKind.Number
                ? cv.GetInt32() : _shown.Count;
            var suffix = total > _shown.Count ? $" · 最多列 {SearchLimit} 张" : "";
            CountText.Text = q.Length == 0
                ? $"共 {total} 张{suffix}" : $"「{q}」找到 {total} 张{suffix}";
            StatusStrip.Visibility = Visibility.Collapsed;

            if (found is not null) await SelectAsync(found);
            else if (keepId > 0) ClearDetail();
        }
        catch (Exception ex)
        {
            SetStatus("搜索失败：" + ex.Message);
        }
        finally
        {
            cts.Cancel();
            SetBusy(false, null);
        }
    }

    private async Task RevealHintAsync(CancellationToken token)
    {
        try
        {
            await Task.Delay(200, token);
        }
        catch (OperationCanceledException)
        {
            return;
        }
        if (token.IsCancellationRequested) return;
        StatusStrip.Visibility = Visibility.Visible;
        StatusText.Text = LoadingHint;
    }

    private static List<NormalArtCardItem> ParseCards(JsonElement data)
    {
        var list = new List<NormalArtCardItem>();
        if (data.ValueKind != JsonValueKind.Object ||
            !data.TryGetProperty("cards", out var arr) || arr.ValueKind != JsonValueKind.Array)
            return list;

        foreach (var c in arr.EnumerateArray())
        {
            // 占位副本号由游戏按真卡号渲染，写上去也不会显示。
            if (c.TryGetProperty("real", out var rr) && rr.ValueKind == JsonValueKind.Number
                && rr.GetInt32() > 0)
                continue;
            list.Add(new NormalArtCardItem
            {
                Id = c.TryGetProperty("id", out var id) ? id.GetInt32() : 0,
                Name = c.TryGetProperty("name", out var n) && n.ValueKind == JsonValueKind.String
                    ? n.GetString() ?? "" : "",
                Real = c.TryGetProperty("real", out var r) ? r.GetInt32() : 0,
                Unreleased = c.TryGetProperty("unreleased", out var u) && u.ValueKind == JsonValueKind.True,
                UnknownSubtype = c.TryGetProperty("unknown_subtype", out var us) && us.ValueKind == JsonValueKind.True,
                Locked = c.TryGetProperty("locked", out var lk) && lk.ValueKind == JsonValueKind.True,
                SubtypeCn = c.TryGetProperty("subtype_cn", out var cn) && cn.ValueKind == JsonValueKind.String
                    ? cn.GetString() ?? "" : "",
            });
        }
        return list;
    }

    private void CardList_ContainerContentChanging(ListViewBase sender, ContainerContentChangingEventArgs args)
    {
        if (args.ItemContainer is not ListViewItem box || args.Item is not NormalArtCardItem card) return;
        bool dim = card.IsPlaceholder || card.Locked;
        box.IsEnabled = !dim;
        box.Opacity = dim ? 0.45 : 1.0;
    }

    private async void CardList_SelectionChanged(object sender, SelectionChangedEventArgs e)
    {
        if (_suppressSelect) return;
        if (CardList.SelectedItem is not NormalArtCardItem item)
        {
            ClearDetail();
            return;
        }
        if (item.IsPlaceholder)
        {
            CardList.SelectedItem = null;
            SetStatus($"{item.Title}：#{item.Id} 是占位号，游戏实际渲染 #{item.Real}");
            return;
        }
        await SelectAsync(item);
    }

    private async Task SelectAsync(NormalArtCardItem item)
    {
        _current = item;
        CardName.Text = item.Title;
        CardMeta.Text = string.IsNullOrEmpty(item.SubtypeCn)
            ? $"#{item.Id}" : $"#{item.Id} · {item.SubtypeCn}";
        ResetImage();
        _eligible = false;
        _ours = false;
        _locked = false;
        RestoreButton.IsEnabled = false;
        ApplyBtn.IsEnabled = false;
        SetPreviewViewportForTarget(512, 512);

        // 旧预览先收起来，等状态读回来再放新图，避免切卡时还看着上一张。
        ArtImg.Source = null;
        ArtImg.Visibility = Visibility.Collapsed;
        EmptySlot.Visibility = Visibility.Collapsed;
        PreviewHint.Text = "正在读卡图…";
        PreviewHint.Visibility = Visibility.Visible;
        PreviewCaption.Text = "";
        SetEditable(false);

        if (App.Engine is not { } engine) return;
        var gen = ++_selectGen;
        try
        {
            var data = await engine.CallAsync("normalart.status", new Dictionary<string, object?>
            {
                ["card"] = item.Id,
            });
            if (gen != _selectGen) return;

            var targetW = data.ValueKind == JsonValueKind.Object &&
                          data.TryGetProperty("target_width", out var twv) ? twv.GetInt32() : 512;
            var targetH = data.ValueKind == JsonValueKind.Object &&
                          data.TryGetProperty("target_height", out var thv) ? thv.GetInt32() : 512;
            if (targetW <= 0 || targetH <= 0) { targetW = 512; targetH = 512; }
            _targetW = targetW;
            _targetH = targetH;
            SetPreviewViewportForTarget(targetW, targetH);

            var exists = data.ValueKind == JsonValueKind.Object &&
                         data.TryGetProperty("exists", out var ex) && ex.GetBoolean();
            if (!exists)
            {
                var why = data.ValueKind == JsonValueKind.Object &&
                          data.TryGetProperty("error", out var er) ? er.GetString() ?? "" : "";
                PreviewHint.Text = string.IsNullOrEmpty(why) ? "这张卡没有卡图" : why;
                SetEditable(false);
                return;
            }

            _ours = data.TryGetProperty("ours", out var ou) && ou.GetBoolean();
            _locked = data.TryGetProperty("locked", out var lk) && lk.GetBoolean();
            _eligible = data.TryGetProperty("eligible", out var el) && el.GetBoolean();
            var registered = data.TryGetProperty("registered", out var rg) && rg.GetBoolean();
            var w = data.TryGetProperty("width", out var wv) ? wv.GetInt32() : 0;
            var h = data.TryGetProperty("height", out var hv) ? hv.GetInt32() : 0;
            var path = data.TryGetProperty("path", out var pv) && pv.ValueKind == JsonValueKind.String
                ? pv.GetString() ?? "" : "";
            var reason = data.TryGetProperty("reason", out var rv) && rv.ValueKind == JsonValueKind.String
                ? rv.GetString() ?? "" : "";
            var unreleased = data.TryGetProperty("unreleased", out var ur) && ur.GetBoolean();
            var unknown = data.TryGetProperty("unknown_subtype", out var us) && us.GetBoolean();

            if (!string.IsNullOrEmpty(path) && File.Exists(path))
            {
                var bmp = await LoadFileBitmapAsync(path);
                if (gen != _selectGen) return;
                ShowCurrentPreview(bmp);
            }
            else
            {
                EmptySlot.Visibility = Visibility.Visible;
                PreviewHint.Text = "卡图已读取，但预览文件没有生成";
                PreviewHint.Visibility = Visibility.Visible;
            }

            PreviewCaption.Text = $"{w} × {h}";
            if (_ours) PreviewCaption.Text += " · 已自改";
            else if (registered) PreviewCaption.Text += " · 超框卡图";

            if (_locked)
            {
                SetEditable(false,
                    unknown ? "卡型未确认" : unreleased ? "未上线" : "这张卡暂不可写",
                    unknown ? "游戏里出现了工具还不认识的卡型，这一版不处理。"
                            : unreleased ? "这张卡还没上线，游戏里看不到，暂时不能修改卡图。"
                            : "卡数据没读出来，先修好游戏数据再来。");
                PickImageButton.IsEnabled = false;
                return;
            }

            if (_ours)
            {
                // 已经挂着本工具写的卡图：要换图先复原。仍保留编辑区，
                // 让用户能看到当前图并直接点右上角复原。
                SetEditable(true);
                InfoText.Text = $"这张卡已经挂着本工具写的 {w} × {h} 卡图。要换一张，请先点右上角「复原」。";
                PickImageButton.IsEnabled = false;
                ApplyBtn.IsEnabled = false;
                RestoreButton.IsEnabled = true;
                return;
            }

            if (!_eligible)
            {
                SetEditable(false, $"这张卡不是 {targetW} × {targetH} 卡图",
                    string.IsNullOrEmpty(reason)
                        ? "普通/灵摆卡图功能只支持 512×512 的普通卡和 512×1024 的灵摆卡。"
                        : reason);
                PickImageButton.IsEnabled = false;
                return;
            }

            SetEditable(true);
            InfoText.Text = $"当前是 {w} × {h} 卡图，可以替换。写入只改当前账号缓存里的插图 bundle，不改超框登记。";
            PickImageButton.IsEnabled = true;
            ApplyBtn.IsEnabled = _imagePath is not null;
            RestoreButton.IsEnabled = false;
        }
        catch (Exception ex)
        {
            if (gen != _selectGen) return;
            PreviewHint.Text = "读不了这张卡：" + ex.Message;
            PreviewHint.Visibility = Visibility.Visible;
            SetEditable(false);
        }
    }

    private void ClearDetail()
    {
        _selectGen++;
        _current = null;
        _eligible = false;
        _ours = false;
        _locked = false;
        _targetW = 512;
        _targetH = 512;
        CardName.Text = "选一张卡";
        CardMeta.Text = "";
        ResetImage();
        SetPreviewViewportForTarget(512, 512);
        ArtImg.Source = null;
        ArtImg.Visibility = Visibility.Collapsed;
        EmptySlot.Visibility = Visibility.Visible;
        PreviewHint.Text = "从左边选一张卡";
        PreviewHint.Visibility = Visibility.Visible;
        PreviewCaption.Text = "";
        ApplyBtn.IsEnabled = false;
        RestoreButton.IsEnabled = false;
        PickImageButton.IsEnabled = true;
        InfoText.Text = "";
        SetEditable(false);
    }

    private void SetEditable(bool editable, string? noteTitle = null, string? note = null)
    {
        EditPane.Visibility = editable ? Visibility.Visible : Visibility.Collapsed;
        ReadOnlyNote.Visibility = !editable && note is not null
            ? Visibility.Visible : Visibility.Collapsed;
        if (!editable && note is not null)
        {
            ReadOnlyTitle.Text = noteTitle ?? "这张卡不能改";
            ReadOnlyText.Text = note;
        }
    }

    private void ResetImage()
    {
        _imagePath = null;
        _selectedBmp = null;
        ImageBox.Text = "";
        _artShift.X = 0;
        _artShift.Y = 0;
        _cropReady = false;
        CropXSlider.IsEnabled = false;
        CropYSlider.IsEnabled = false;
        CropXSlider.Value = 0.5;
        CropYSlider.Value = 0.5;
        _cropReady = true;
    }

    private void SetPreviewViewportForTarget(int targetW, int targetH)
    {
        if (targetW <= 0 || targetH <= 0) { targetW = 512; targetH = 512; }
        var scale = Math.Min(288.0 / targetW, 432.0 / targetH);
        SetViewport(Math.Round(targetW * scale), Math.Round(targetH * scale));
    }

    private void SetViewport(double w, double h)
    {
        if (w <= 0 || h <= 0) return;
        _viewportW = w;
        _viewportH = h;
        PreviewHost.Width = w;
        PreviewSlot.Width = w;
        PreviewSlot.Height = h;
        PreviewSlot.Clip = new RectangleGeometry { Rect = new Rect(0, 0, w, h) };
    }

    private void ShowCurrentPreview(BitmapImage bmp)
    {
        _selectedBmp = null;
        _artShift.X = 0;
        _artShift.Y = 0;
        ArtImg.Width = _viewportW;
        ArtImg.Height = _viewportH;
        ArtImg.Source = bmp;
        ArtImg.Visibility = Visibility.Visible;
        EmptySlot.Visibility = Visibility.Collapsed;
        PreviewHint.Visibility = Visibility.Collapsed;
    }

    private void UpdateCropPreview()
    {
        if (_selectedBmp is null || _targetW <= 0 || _targetH <= 0) return;
        var iw = _selectedBmp.PixelWidth;
        var ih = _selectedBmp.PixelHeight;
        if (iw <= 0 || ih <= 0) return;

        // 跟后端 fit_cover 同一套算法：先缩到 cover 的目标像素尺寸，再按 anchor 裁，
        // 最后按视口 / 目标的比例缩到屏幕上，滑块调到哪就预览到哪。
        var k = Math.Max((double)_targetW / iw, (double)_targetH / ih);
        var rw = Math.Max(_targetW, Math.Round(iw * k));
        var rh = Math.Max(_targetH, Math.Round(ih * k));
        var left = Math.Round((rw - _targetW) * CropXSlider.Value);
        var top = Math.Round((rh - _targetH) * CropYSlider.Value);
        var sx = _viewportW / _targetW;
        var sy = _viewportH / _targetH;
        ArtImg.Width = rw * sx;
        ArtImg.Height = rh * sy;
        _artShift.X = -left * sx;
        _artShift.Y = -top * sy;
        ArtImg.Source = _selectedBmp;
        ArtImg.Visibility = Visibility.Visible;
        EmptySlot.Visibility = Visibility.Collapsed;
        PreviewHint.Visibility = Visibility.Collapsed;
    }

    private void CropSlider_ValueChanged(object sender, RangeBaseValueChangedEventArgs e)
    {
        if (!_cropReady) return;
        UpdateCropPreview();
    }

    private async Task<string?> PickImageAsync()
    {
        var picker = new FileOpenPicker
        {
            SuggestedStartLocation = PickerLocationId.PicturesLibrary,
            ViewMode = PickerViewMode.Thumbnail,
        };
        foreach (var ext in new[] { ".png", ".webp", ".jpg", ".jpeg" })
            picker.FileTypeFilter.Add(ext);

        var hwnd = WinRT.Interop.WindowNative.GetWindowHandle(App.MainWindow);
        WinRT.Interop.InitializeWithWindow.Initialize(picker, hwnd);
        var file = await picker.PickSingleFileAsync();
        if (file is null) return null;
        if (!await ImportCheck.EnsureAsync(XamlRoot, file.Path, "image")) return null;
        return file.Path;
    }

    private async void PickImage_Click(object sender, RoutedEventArgs e)
    {
        if (_current is null) return;
        var f = await PickImageAsync();
        if (f is null) return;
        _imagePath = f;
        ImageBox.Text = Path.GetFileName(f);
        var bmp = await LoadFileBitmapAsync(f);
        _selectedBmp = bmp;
        _cropReady = false;
        CropXSlider.Value = 0.5;
        CropYSlider.Value = 0.5;
        _cropReady = true;
        var canCrop = _eligible && !_locked && !_ours;
        CropXSlider.IsEnabled = canCrop;
        CropYSlider.IsEnabled = canCrop;
        UpdateCropPreview();
        PreviewCaption.Text = $"新卡图预览（写入为 {_targetW} × {_targetH}）";
        ApplyBtn.IsEnabled = canCrop;
        SetStatus("已选择新卡图，可调整裁剪位置后点「生成卡图」写入游戏。");
    }

    private static async Task<BitmapImage> LoadFileBitmapAsync(string path)
    {
        var bytes = await File.ReadAllBytesAsync(path);
        var ms = new MemoryStream(bytes);
        var bmp = new BitmapImage { DecodePixelType = DecodePixelType.Logical };
        await bmp.SetSourceAsync(ms.AsRandomAccessStream());
        return bmp;
    }

    // --------------------------------------------------------------- 写入 / 复原
    private async void ApplyBtn_Click(object sender, RoutedEventArgs e)
    {
        if (_current is null || _imagePath is null || App.Engine is not { } engine) return;
        if (!_eligible || _ours || _locked)
        {
            await Dialogs.InfoAsync(XamlRoot, "现在不能写入",
                "这张卡当前不可写，或已经挂着本工具写的卡图。");
            return;
        }

        var id = _current.Id;
        var title = _current.Title;
        var meta = string.IsNullOrEmpty(_current.SubtypeCn)
            ? _current.IdText : $"{_current.IdText} · {_current.SubtypeCn}";
        var ok = await Dialogs.ConfirmAsync(XamlRoot, "生成卡图？",
            $"用选中的图片替换这张卡的 {_targetW} × {_targetH} 卡图。不会改超框登记。",
            "生成卡图", title, meta, "之后点「复原」可以还原。");
        if (!ok) return;

        ApplyBtn.IsEnabled = false;
        SetBusy(true, App.DryRun ? "正在写卡图（预演）…" : "正在写卡图…");
        SetLocked(true);
        string? resultTitle = null, resultBody = null;
        bool resultDanger = false;
        var resultDone = App.DryRun ? "预演结束，没有写游戏文件" : $"{title}：卡图已写入";
        try
        {
            var data = await engine.CallAsync("normalart.apply", new Dictionary<string, object?>
            {
                ["card"] = id,
                ["image"] = _imagePath,
                ["anchor_x"] = (double)CropXSlider.Value,
                ["anchor_y"] = (double)CropYSlider.Value,
                ["dry_run"] = App.DryRun,
            });
            var nativeSource = data.ValueKind == JsonValueKind.Object &&
                               data.TryGetProperty("native_source", out var ns) && ns.GetBoolean();
            if (!App.DryRun)
            {
                SetStatus("正在刷新卡图状态…");
                await RefreshGateAsync();
                // 恢复选中并重读状态；新写入的图会直接作为当前图显示。
                var again = _shown.FirstOrDefault(c => c.Id == id);
                if (again is not null) await SelectAsync(again);
                Retag();
            }
            resultBody = App.DryRun
                ? "流程跑通了，没有写游戏文件。"
                : nativeSource
                    ? $"{title} 的卡图已写入。这张卡的卡图在游戏本体，已补到当前账号缓存。"
                    : $"{title} 的卡图已写入。完全退出游戏再重开才会加载。";
            resultTitle = App.DryRun ? "预演完成" : "完成";
        }
        catch (EngineException ex) when (ex.Kind == "Canceled")
        {
            await SettleCanceledAsync();
        }
        catch (Exception ex)
        {
            SetStatus("写入失败：" + ex.Message);
            App.AddLog("ERROR", $"{title} 卡图写入失败：{ex.Message}");
            ApplyBtn.IsEnabled = _eligible && !_locked && !_ours && _imagePath is not null;
            resultTitle = "失败";
            resultBody = $"游戏文件没有改动。\n{ex.Message}";
            resultDanger = true;
        }
        finally
        {
            SetLocked(false);
            SetBusy(false, null);
        }
        if (resultTitle is not null)
        {
            SetStatus(resultDanger ? "写入失败" : resultDone);
            await Dialogs.InfoAsync(XamlRoot, resultTitle, resultBody ?? "", resultDanger);
        }
    }

    private async void RestoreBtn_Click(object sender, RoutedEventArgs e)
    {
        if (_current is null || App.Engine is not { } engine) return;
        if (!await Dialogs.ConfirmAsync(XamlRoot, "复原卡图",
            "回到本工具改动之前的样子，不会动超框登记。",
            "复原", _current.Title,
            string.IsNullOrEmpty(_current.SubtypeCn) ? _current.IdText : $"{_current.IdText} · {_current.SubtypeCn}",
            "这一步不能撤销。"))
            return;

        var id = _current.Id;
        var title = _current.Title;
        RestoreButton.IsEnabled = false;
        SetBusy(true, App.DryRun ? "正在复原（预演）…" : "正在复原…");
        SetLocked(true);
        string? resultTitle = null, resultBody = null;
        bool resultDanger = false;
        try
        {
            await engine.CallAsync("normalart.remove", new Dictionary<string, object?>
            {
                ["card"] = id,
                ["dry_run"] = App.DryRun,
            });
            if (!App.DryRun)
            {
                SetStatus("正在刷新卡图状态…");
                await RefreshGateAsync();
                var again = _shown.FirstOrDefault(c => c.Id == id);
                if (again is not null) await SelectAsync(again);
                Retag();
            }
            resultTitle = App.DryRun ? "预演完成" : "完成";
            resultBody = App.DryRun ? "流程跑通了，没有写游戏文件。" : $"{title} 已回到原卡图。";
        }
        catch (EngineException ex) when (ex.Kind == "Canceled")
        {
            await SettleCanceledAsync();
        }
        catch (Exception ex)
        {
            SetStatus("复原失败：" + ex.Message);
            RestoreButton.IsEnabled = _ours;
            resultTitle = "失败";
            resultBody = $"游戏文件没有改动。\n{ex.Message}";
            resultDanger = true;
        }
        finally
        {
            SetLocked(false);
            SetBusy(false, null);
        }
        if (resultTitle is not null)
        {
            SetStatus(resultDanger ? "复原失败"
                : App.DryRun ? "预演结束，没有写游戏文件" : $"{title}：已回到原卡图");
            await Dialogs.InfoAsync(XamlRoot, resultTitle, resultBody ?? "", resultDanger);
        }
    }

    // --------------------------------------------------------------- 忙碌与状态
    private void SetStatus(string text)
    {
        StatusStrip.Visibility = Visibility.Visible;
        StatusText.Text = text;
    }

    private void SetLocked(bool locked)
    {
        BusyOverlay.Visibility = locked ? Visibility.Visible : Visibility.Collapsed;
    }

    private void ApplyMainBusy()
    {
        bool busy = App.MainBusy;
        EditPane.IsHitTestVisible = !busy;
        EditPane.Opacity = busy ? 0.5 : 1;
        CardActions.IsHitTestVisible = !busy;
        CardActions.Opacity = busy ? 0.5 : 1;
        MainBusyHint.Visibility = busy ? Visibility.Visible : Visibility.Collapsed;
    }

    private void OnMainBusy()
    {
        DispatcherQueue?.TryEnqueue(ApplyMainBusy);
    }

    private async void OverlayCancel_Click(object sender, RoutedEventArgs e)
    {
        if (App.Engine is { } engine) await engine.CallAsync("cancel");
    }

    private async Task SettleCanceledAsync()
    {
        SetStatus("已取消，正在核对卡片状态…");
        try
        {
            await RefreshGateAsync();
            if (_current is { } cur) await SelectAsync(cur);
            SetStatus("已取消");
        }
        catch (Exception ex)
        {
            SetStatus("已取消，但状态没读回来：" + ex.Message);
        }
    }

    private void SetBusy(bool busy, string? text)
    {
        CardList.IsEnabled = !busy;
        Progress.Visibility = busy ? Visibility.Visible : Visibility.Collapsed;
        Progress.IsIndeterminate = busy;
        if (text is not null) SetStatus(text);
        if (!busy && StatusText.Text == LoadingHint)
            StatusStrip.Visibility = Visibility.Collapsed;
    }
}
