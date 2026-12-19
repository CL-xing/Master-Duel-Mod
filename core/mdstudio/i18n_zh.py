"""中英词典: key = 英文原文 (msgid), value = 简体中文译文.

规则:
- key 必须和代码里 tr() 的参数逐字一致, 差一个字母都算漏翻;
- 带占位符的条目 (%s / %d / {name}), 译文要保留同样的占位符;
- 卡片名/ID/CLI 子命令名/数据键不译, 它们不过 tr();
- tests/test_i18n.py 会查完整性与占位符一致性, 漏翻在测试阶段暴露,
  而不是用户在界面上看到中英混杂.
"""

ZH: dict[str, str] = {
    # ---- CLI: cli.py ----
    "badge|yes": "已有",
    "yours": "本工具添加",
    "WIPED": "已被更新清除",
    "borrowed": "借用",
    "missing argument: %s": "缺少参数：%s",
    "cancelled": "已取消",
    "%s (name or ID): ": "%s（名字或 ID）：",
    "card": "卡片",
    "donor": "来源卡",
    "file": "文件",
    "video": "视频",
    "WAV": "WAV",
    "pack": "整合包",
    "video / gif / frame folder": "视频 / GIF / 帧文件夹",
    "Spine export, bundle, zip or folder of them": "Spine 导出目录、bundle、zip 或它们的文件夹",
    "no file given": "没有给文件",
    "no sound label given": "没有指定音效",
    "card names unavailable: %s": "卡名数据不可用：%s",
    '"%s" matches several cards:': '"%s" 匹配到多张卡片：',
    '"%s": did you mean': '"%s"：你想找的是',
    "#": "#",
    "id": "ID",
    "name": "名称",
    "cut-in": "召唤动画",
    "effect": "发动特效",
    "pick # (or type the ID): ": "输入序号（或直接输 ID）：",
    "%s: %s  %s": "%s：%s  %s",
    "%s (drag it in here): ": "%s（拖进来）：",
    "not found: %s": "找不到：%s",
    "game     %s": "游戏目录  %s",
    "group    %s": "数据组    %s",
    "manifest %s entries": "清单条目  %s",
    "running  %s": "游戏运行  %s",
    "journal  %s  (%s records)": "日志      %s（%s 条记录）",
    "status": "状态",
    "(--all to include every card that has one = donors)": "（--all 显示全部已有召唤动画的卡，即全部来源卡）",
    "MISSING": "缺失",
    "OK. Start the game and summon it in Solo.": "完成。进游戏在单人模式里召唤它。",
    "Missing files = infinite load. Remove it.": "有文件缺失，会无限加载。移除它。",
    "one Spine cut-in: name the one card it goes on": "一个 Spine 动画只能给一张卡：指明目标卡",
    "Done. Start the game and summon it in Solo.": "完成。进游戏在单人模式里召唤它。",
    "no Spine cut-ins found under %s. Name files/folders by passcode, "
    "or add a %s {\"<file or folder>\": <card id>}":
        "%s 下没有找到 Spine 动画。用卡片密码给文件/文件夹命名，"
        "或在 %s 里写 {\"<文件或文件夹>\": <卡 ID>}",
    "BAD": "异常",
    "ok": "正常",
    "%s of %s installed card(s) have problems": "%s / %s 张已安装的卡有问题",
    "%s installed, all fine": "%s 张已安装，全部正常",
    "%s imported, %s skipped (already had a cut-in, see the reasons above).":
        "%s 个已导入，%s 个已跳过（已有召唤动画，原因见上面）",
    " Start the game and summon them in Solo.": " 进游戏在单人模式里召唤它们。",
    "%s card(s). Import: mdstudio spine <folder> --all   or   mdstudio spine <folder> <card> ...":
        "%s 张卡。导入：mdstudio spine <文件夹> --all   或   mdstudio spine <文件夹> <卡> ...",
    "%s texture(s) replaced": "已替换 %s 张贴图",
    "timing": "时机",
    "sound": "音效",
    "on disk": "在盘上",
    "(built-in)": "（内置）",
    "yes": "是",
    "NO": "否",
    "no sound": "无声音",
    "no audio track in the source, the effect plays %s": "源文件没有音轨，特效播放%s",
    "video sound goes into %s (cards using it play it too; --sound X to pick another)":
        "视频声音进入 %s（用这个标签的卡都会播；--sound X 可换别的）",
    "%s: on disk (replaceable)": "%s：在盘上（可替换）",
    "Tip, make it louder first:\n  ": "提示，先把音量调大：\n  ",
    "installed %s %s": "已安装 %s %s",
    "%s  (%s)": "%s  （%s）",
    "kind": "类型",
    "manifest entries": "清单条目",
    "cut-in on %s": "召唤动画在 %s",
    "effect on %s": "发动特效在 %s",
    "other printings": "其他版本",
    "yes = has one (game or another mod)  yours = added by this tool  WIPED = wiped by a game update":
        "已有 = 已有动画（游戏自带或其他 mod）  本工具添加 = 本工具加的  已被更新清除 = 被游戏更新清掉了",
    "(unknown name)": "（未知名称）",
    "  cut-in : %s": "  召唤动画：%s",
    "  effect : %s": "  发动特效：%s",
    "what": "操作",
    "nothing yet. Try:  mdstudio add <card>": "还没有记录。试试：mdstudio add <卡>",
    "this tool hasn't changed %s": "本工具没有改过 %s",
    "removed %s change(s) on %s: %s": "已移除 %s 处改动（卡 %s）：%s",
    "nothing to undo": "没有可撤销的",
    "undone: %s %s (%s)": "已撤销：%s %s（%s）",
    "cut-ins re-added: %s": "重新加回的召唤动画：%s",
    "effects re-added: %s": "重新加回的发动特效：%s",
    "manifest entries fixed: %s": "修复的清单条目：%s",
    "files moved from an old group: %s": "从旧数据组移过来的文件：%s",
    "LOST": "丢失",
    "(re-create that card)": "（重新给这张卡做一遍）",
    "BROKEN": "损坏",
    "(files missing, remove and add it again)": "（文件缺失，移除后重新添加）",
    "GAME": "官方",
    "the game now has its own version for this card, yours was left off":
        "游戏现在自带这张卡的版本，你的没有被覆盖",
    "SOUND": "音效",
    "(activation effect) was updated by the game, your WAV is gone: "
    "run `sound restore` then inject it again":
        "（发动特效）被游戏更新覆盖，你的 WAV 没了：先运行 `sound restore` 再重新注入",
    "time": "时间",
    "op": "操作",
    "from": "来源",
    "undo one:  mdstudio undo <id>     undo the last:  mdstudio undo":
        "撤销一条：mdstudio undo <id>     撤销最后一条：mdstudio undo",
    "name or ID": "名字或 ID",
    "error: %s": "错误：%s",
    "error: %s: %s   (run again with -v for details)": "错误：%s：%s（加 -v 重跑看详情）",
    # ---- argparse: build_parser ----
    "Cut-ins and activation effects for Master Duel. "
    "Run with no arguments for the full-screen menu.":
        "给大师决斗的卡加召唤动画和发动特效。不带参数运行进入全屏菜单。",
    "Cards: type a name (\"cupsy\", \"disaster leo\") or an ID. Same name on several cards -> it asks.":
        "卡：输名字（\"cupsy\"、\"disaster leo\"）或 ID。同名多张时会让你选。",
    "game folder (auto-detected from Steam if omitted)": "游戏目录（不填则自动从 Steam 探测）",
    "show what would change, write nothing": "预演：只显示会改什么，不写任何文件",
    "card name language, e.g. en-US (default: whatever the game is set to)":
        "卡名语言，如 en-US（默认跟随游戏内设置）",
    "full-screen menu (same as no arguments)": "全屏菜单（和不带参数一样）",
    "find a card: mdstudio find albaz": "搜卡：mdstudio find albaz",
    "what a card has: mdstudio show cupsy": "看一张卡有什么：mdstudio show cupsy",
    "cut-in: mdstudio add <card> [donor, default Disaster Leo]":
        "召唤动画：mdstudio add <卡> [来源卡，默认 Disaster Leo]",
    "card whose cut-in to copy (default 11016 Disaster Leo)": "复制谁的召唤动画（默认 11016 Disaster Leo）",
    "independent copy (needed for reskin)": "独立副本（换皮需要）",
    "replace a cut-in the card already has": "替换这张卡已有的召唤动画",
    "activation effect: mdstudio fx <card> <donor> (best on one-effect cards)":
        "发动特效：mdstudio fx <卡> <来源卡>（单效果卡最佳）",
    "Plays on every activation of the card, so use it on cards with one effect, "
    "monster or spell/trap (like Konami's Monster Reborn or Divine Arsenal AA-ZEUS - "
    "Sky Thunder). Pick a donor whose timing is 'chain' (see `runfx list --donors`): "
    "negated / destroyed / moved only fire on that event.":
        "卡每次发动都会播，所以用在只有一个效果的卡上，怪兽或魔法陷阱都可以"
        "（比如官方的 Monster Reborn、Divine Arsenal AA-ZEUS - Sky Thunder）。"
        "来源卡选时机为连锁的（见 `runfx list --donors`）：被无效、破坏、移动"
        "只在对应事件触发。",
    "card whose effect + sound to copy": "复制谁的发动特效和音效",
    "replace the effect the card already has": "替换这张卡已有的发动特效",
    "undo everything this tool did to a card": "撤销本工具对一张卡的全部改动",
    "undo the last change (or give ids from history)": "撤销最后一条改动（或给 history 里的 id）",
    "every card this tool changed": "本工具改过的所有卡",
    "game path, active group, journal": "游戏目录、当前数据组、日志",
    "re-apply your mods after a game update": "游戏更新后重新应用你的改动",
    "everything this tool did": "本工具做过的一切",
    "show card names": "显示卡名",
    "find cards, see who has a cut-in / effect": "搜卡，看谁有召唤动画/特效",
    "by name or id": "按名字或 id",
    "every card with a cut-in or effect": "全部有召唤动画或特效的卡",
    "summon cut-ins": "召唤动画",
    "give CARD the cut-in of DONOR": "把 DONOR 的召唤动画给 CARD",
    "default 11016 Disaster Leo": "默认 11016 Disaster Leo",
    "independent copy (needed for reskin/video)": "独立副本（换皮/视频需要）",
    "replace a game cut-in": "替换游戏自带的召唤动画",
    "check every dependency is on disk": "检查所有依赖文件都在盘上",
    "video / gif / frame folder -> cut-in": "视频 / GIF / 帧文件夹 -> 召唤动画",
    "PNG files, or the folder you exported to": "PNG 文件，或你导出时用的文件夹",
    "activation effects": "发动特效",
    "every card that has an effect": "全部有发动特效的卡",
    "give CARD the effect of DONOR": "把 DONOR 的特效给 CARD",
    "replace a game effect": "替换游戏自带的特效",
    "video -> activation effect (fullscreen works)": "视频 -> 发动特效（全屏可以）",
    "resize a video effect without rebuilding": "不重新生成，只缩放视频特效",
    "fraction of screen height, fullscreen 16:9 = 1.08": "占屏幕高度的比例，全屏 16:9 = 1.08",
    "cut-in from a video: mdstudio video <card> <file>": "视频生成召唤动画：mdstudio video <卡> <文件>",
    "activation effect from a video": "视频生成发动特效",
    "Spine animation -> summon cut-in: mdstudio spine <source> <card> | --all":
        "Spine 动画 -> 召唤动画：mdstudio spine <源> <卡> | --all",
    "a Spine 4.x export folder (.json + .atlas + .png), a zip of one, a Unity bundle with "
    "Spine data, or a folder of those (named by passcode, or listed in cards.json)":
        "Spine 4.x 导出目录（.json + .atlas + .png）、它的 zip、含 Spine 数据的 "
        "Unity bundle，或这些的文件夹（用卡片密码命名，或在 cards.json 里登记）",
    "name or ID; none = list what's there": "名字或 ID；不给就列出里面有什么",
    "import every card that doesn't have a cut-in yet": "给所有还没有召唤动画的卡导入",
    "check the Spine cut-ins already installed": "检查已安装的 Spine 动画",
    "also replace imports that fail --check (older ones from another tool, or this "
    "tool's own); with a card named, rebuild this tool's import of it even if it passes":
        "连 --check 有问题的导入一起替换（别的工具或本工具早先导入的）；"
        "指定了卡时，即使检查通过也重建本工具对它的导入",
    "animation to play (default: 'animation', else the first one)": "播哪个动画（默认 'animation'，否则第一个）",
    "size multiplier (default 1.0 = auto-fit)": "尺寸倍数（默认 1.0 = 自动适配）",
    "activation-effect (run effect) sounds": "发动特效音效",
    "is this label on disk": "这个音效标签在不在盘上",
    "which sounds a card's activation effect plays": "一张卡的发动特效播哪些音效",
    "replace an activation-effect sound with a WAV (every card using that label changes)":
        "用 WAV 替换发动特效音效（用这个标签的卡全部变）",
    "make an effect you added play this sound label (no rebuild; '' = silent)":
        "让你加的特效改播这个音效标签（不重新生成；'' = 静音）",
    "put the game's activation-effect sound back": "还原游戏自带的发动特效音效",
    "share / install": "分享 / 安装",
    "name or ID, repeat for more (default: everything you made)": "名字或 ID，可重复（默认你做的全部）",
    "folder instead of zip": "出文件夹而不是 zip",
    "video, gif or frame folder (drag it in)": "视频、GIF 或帧文件夹（拖进来）",
    "px per frame (height for full)": "每帧像素（全屏时是高度）",
    "seconds (the cut-in Timeline is stretched to fit)": "秒（召唤动画时间轴会拉伸适配）",
    "skeleton width: full default 4800 = fills a 16:9 screen; others 2880 (the character is exactly one screen tall)":
        "骨架宽度：全屏默认 4800 铺满 16:9；其他 2880（角色高度正好一屏）",
    "full = whole video as is, nothing cut (default); matte = AI cut-out of the character":
        "full = 整段视频原样，不裁切（默认）；matte = AI 抠出角色",
    "Real-ESRGAN (needs MDSTUDIO_ESRGAN)": "Real-ESRGAN 锐化（需要 MDSTUDIO_ESRGAN）",
    "Konami pop-in zoom (default on except full)": "K 社弹出缩放（默认开，全屏模式除外）",
    "no pop-in zoom": "不要弹出缩放",
    "cut-in to clone as the base (default 11016)": "克隆哪个召唤动画作底（默认 11016）",
    "folder to save sheet + dark preview": "保存序列帧和暗色预览的文件夹",
    "video (drag it in)": "视频（拖进来）",
    "frame height in px": "每帧高度（像素）",
    "fraction of screen height (full: 1.08)": "占屏幕高度比例（全屏：1.08）",
    "sound label to play / to carry the video's audio (must be on disk)":
        "播放/承载视频音频的音效标签（必须在盘上）",
    "don't use the video's own audio (default: use it, carried on --sound or SE_EV_EF09279_v1)":
        "不用视频自带声音（默认用，挂在 --sound 或 SE_EV_EF09279_v1 上）",
    # ---- 展示值: timing (ops/runfx.py TIMING, 各界面共用) ----
    "chain": "连锁发动",
    "negated": "被无效",
    "destroyed": "破坏",
    "moved": "移动",
    "special": "特殊",
    # ---- 表格与状态补遗 ----
    "has one": "已有",
    "  same name: %s": "  同名卡：%s",
    "  this tool: %s   (mdstudio rm %s undoes all)": "  本工具：%s   （mdstudio rm %s 全撤）",
    "%s card(s)": "%s 张卡",
    "on disk (replaceable)": "在盘上（可替换）",
    # ---- argparse 内置串 (cli.py 把 argparse._ 换成了 tr, 这些 key 不过代码里的 tr() 调用) ----
    "usage: ": "用法：",
    "positional arguments": "位置参数",
    "options": "选项",
    "show this help message and exit": "显示此帮助并退出",
    "the following arguments are required: %s": "缺少以下必需参数：%s",
    "unrecognized arguments: %s": "无法识别的参数：%s",
    "invalid choice: %(value)r (choose from %(choices)s)": "无效选项：%(value)r（从 %(choices)s 中选择）",
    "expected one argument": "期望一个参数",
    "expected at most one argument": "期望至多一个参数",
    "ambiguous option: %(option)s could match %(matches)s": "选项不明确：%(option)s 可能匹配 %(matches)s",
    "argument %(argument_name)s: %(message)s": "参数 %(argument_name)s：%(message)s",
    "expected at least one argument": "期望至少一个参数",
    "one of the arguments %s is required": "以下参数必须给一个：%s",
    "not allowed with argument %s": "不能和参数 %s 一起用",
    "ignored explicit argument %r": "忽略显式参数 %r",
    "invalid %(type)s value: %(value)r": "无效的 %(type)s 值：%(value)r",
    "%(prog)s: error: %(message)s\n": "%(prog)s：错误：%(message)s\n",
    # ---- TUI: tui.py ----
    "all": "全部",
    "has cut-in": "有召唤动画",
    "has effect": "有发动特效",
    "has either": "任一有",
    "has neither": "都没有",
    "(nothing here)": "（这里空着）",
    "error": "错误",
    "Start with:  mdstudio --game \"<Master Duel folder>\"": "这样启动：mdstudio --game \"<大师决斗文件夹>\"",
    "game": "游戏",
    "group": "数据组",
    "READ-ONLY mode: nothing will be written": "只读模式：不会写任何东西",
    "%s cards": "%s 张卡",
    "card names ready": "卡名就绪",
    "no names (use IDs)": "无卡名（用 ID）",
    "card names unavailable": "卡名不可用",
    "can't read the game's lists": "读不了游戏的列表",
    "busy with": "正在忙",
    "no game folder": "没有游戏目录",
    "[read-only] skipped": "[只读] 已跳过",
    "[dry-run] ": "[预演] ",
    "done": "完成",
    " (dry-run, nothing written)": "（预演，什么都没写）",
    "Details": "详情",
    "(no name)": "（无名）",
    "Undo everything this tool did to it": "撤销本工具对它做过的一切",
    "My cards (everything this tool changed)": "我的卡（本工具改过的一切）",
    "Undo a change…": "撤销一项改动…",
    "Export my work as a pack…": "把成果导出为整合包…",
    "Install a pack…": "安装整合包…",
    "Look inside a pack…": "查看整合包内容…",
    "Dry-run": "预演",
    "dry-run": "预演",
    "DRY-RUN": "预演",
    "READ-ONLY": "只读",
    "ON": "开",
    "off": "关",
    "ON: actions only print what they would change": "开：操作只打印会改什么",
    "Filter": "筛选",
    "filter": "筛选",
    "Refresh   (F5)": "刷新   （F5）",
    "Quit   (Ctrl+Q)": "退出   （Ctrl+Q）",
    "Forget this cut-in (remove)": "忘掉这个召唤动画（移除）",
    "another printing already has one": "另一个版本已有",
    "Add cut-in: Disaster Leo (default)": "加召唤动画：Disaster Leo（默认）",
    "Add cut-in: pick another card's…": "加召唤动画：选另一张卡的…",
    "Add cut-in: editable copy (for reskin)…": "加召唤动画：可编辑副本（换皮用）…",
    "Cut-in from a video / GIF…": "从视频 / GIF 生成召唤动画…",
    "Cut-in from a video  [pip install .[video]]": "从视频生成召唤动画  [pip install .[video]]",
    "has a cut-in already": "已有召唤动画",
    "Replace its cut-in with another card's…": "用另一张卡的替换它的召唤动画…",
    "Remove the cut-in": "移除召唤动画",
    "Check its files": "检查它的文件",
    "Reskin: export textures…": "换皮：导出贴图…",
    "Reskin: import painted PNGs…": "换皮：导入画好的 PNG…",
    "Rebuild from a video / GIF…": "从视频 / GIF 重建…",
    "Forget this effect (remove)": "忘掉这个发动特效（移除）",
    "another printing has an effect": "另一个版本有发动特效",
    "Add activation effect: pick a card…": "加发动特效：选一张卡…",
    "Activation effect from a video…": "从视频生成发动特效…",
    "Activation effect from a video  [pip install .[video]]": "从视频生成发动特效  [pip install .[video]]",
    "Replace its effect with another card's…": "用另一张卡的替换它的特效…",
    "Activation effect sound: replace with a WAV…": "发动特效音效：换成 WAV…",
    "Activation effect sound: restore original…": "发动特效音效：还原原版…",
    "Remove the activation effect": "移除发动特效",
    "Resize the video effect…": "缩放视频特效…",
    "cut-in for %s %s from %s %s": "召唤动画：%s %s 来自 %s %s",
    "Copy the cut-in of which card?": "复制哪张卡的召唤动画？",
    "the game now has its own version, yours was left off": "游戏现在有自带的版本，你的没被覆盖",
    "game or another mod": "官方或别处有",
    "loading": "载入中",
    "type a card name or ID above (empty = cards you changed)": "上面打张卡的名字或 ID（空 = 你改过的卡）",
    "%s cards have one. Type to filter.": "%s 张卡有召唤动画。输入可过滤。",
    "files OK. Summon it in Solo to see it.": "文件齐全。进单人模式召唤看效果。",
    "missing files = infinite load in game. Remove it.": "文件缺失，游戏里会无限加载。移除它。",
    "Remove the cut-in this tool added to %s %s?": "移除本工具加的召唤动画：%s %s？",
    "remove cut-in": "移除召唤动画",
    "check": "检查",
    "Full screen, the whole video as is (nothing cut)": "全屏，整段视频原样（不裁切）",
    "Square crop from the middle": "从中间裁方形",
    "AI cut-out: character only, background removed": "AI 抠像：只留角色，去掉背景",
    "AI cut-out: character only  [needs rembg]": "AI 抠像：只留角色  [需要抠像模型]",
    "How should the video look?": "视频要什么样？",
    "Length in seconds": "长度（秒）",
    "seconds": "秒",
    "The whole video is played in this time. The cut-in Timeline is stretched to fit.":
        "整段视频在这个时长内播完，召唤动画时间轴会拉伸适配。",
    "Video, GIF or frame folder": "视频、GIF 或帧文件夹",
    "cut-in from video for": "从视频生成召唤动画：",
    "Export textures to which folder?": "导出贴图到哪个文件夹？",
    "export textures of": "导出贴图",
    "file(s)": "个文件",
    "import": "导入",
    "PNG(s) into": "个 PNG 到",
    "Folder with the painted PNGs (or one PNG)": "放着画好的 PNG 的文件夹（或单个 PNG）",
    "Copy the activation effect of which card?": "复制哪张卡的发动特效？",
    "effect for %s from %s %s": "特效：%s 来自 %s %s",
    "Effect + sound. Type to filter. Best on one-effect cards, and pick a "
    "'chain' donor: it plays on every activation.":
        "特效加音效。输入可过滤。单效果卡最佳，来源卡选 'chain'：每次发动都播。",
    "Remove the effect this tool added to %s %s?": "移除本工具加的特效：%s %s？",
    "remove effect": "移除特效",
    "The video's own audio (carried on %s)": "视频自带的声音（挂在 %s 上）",
    "No sound": "无声音",
    "as it is": "原样",
    "effect from video for": "从视频生成特效：",
    "Longer = fewer frames per second (sheet holds 120 frames at 1080p).":
        "越长每秒帧数越少（序列帧 1080p 下共 120 帧）。",
    "Which sound plays with it?": "配什么声音？",
    "New sound labels are silent, so the video's audio rides on an existing one "
    "(cards using it play it too).":
        "新音效标签在游戏里是静音的，所以视频音频挂在已有标签上（用这个标签的卡都会播）。",
    "Video file": "视频文件",
    "Height on screen (1.0 = full height, fullscreen 16:9 = 1.08)": "屏幕上高度（1.0 = 满高，全屏 16:9 = 1.08）",
    "resize effect of": "缩放特效",
    "(built into the game, can't replace)": "（内置在游戏里，换不了）",
    "(not on disk)": "（不在盘上）",
    "this card's activation effect plays no sound": "这张卡的发动特效不播声音",
    "WAV file": "WAV 文件",
    "effect sound": "特效音效",
    "tip": "提示",
    "Replace which activation-effect sound?": "替换哪个发动特效音效？",
    "Every card whose activation effect uses this sound changes too.": "发动特效用这个声音的卡，全部跟着变。",
    "Restore which activation-effect sound?": "还原哪个发动特效音效？",
    "restore effect sound": "还原特效音效",
    "same name": "同名卡",
    "this tool": "本工具",
    "%s card(s) changed by this tool": "本工具改过 %s 张卡",
    "nothing yet. Search a card on the left, then pick an action here.": "还没有。左边搜张卡，右边挑个操作。",
    "Undo %s change(s) on %s %s?": "撤销 %s 处改动（卡 %s %s）？",
    "undo all on %s": "撤销 %s 的一切",
    "Undo which change? (newest first)": "撤销哪项改动？（新的在前）",
    "undo": "撤销",
    "cut-ins back": "召唤动画加回",
    "effects back": "特效加回",
    "manifest fixed": "清单修复",
    "make that card again": "重新做那张卡",
    "remove it and add it again": "移除后重新加",
    "was updated by the game, your WAV is gone (restore it, then replace again)":
        "被游戏更新覆盖，你的 WAV 没了（先还原，再重新替换）",
    "nothing to export yet": "还没有可导出的",
    "Save to which folder?": "保存到哪个文件夹？",
    "export %s card(s)": "导出 %s 张卡",
    "Pack name": "整合包名",
    "card(s), every dependency included": "张卡，含全部依赖",
    "Pack (.zip or folder)": "整合包（.zip 或文件夹）",
    "install": "安装",
    "installed": "已安装",
    "nothing new": "没有新东西",
    "video needs extra packages:  pip install .[video]   (opencv, rembg)":
        "视频功能需要额外包：pip install .[video]（opencv、onnxruntime）",
    "OK": "确定",
    "Cancel": "取消",
    "Yes": "是",
    "No": "否",
    "Enter = OK · Esc = cancel": "Enter = 确定 · Esc = 取消",
    "filter: ": "过滤：",
    "(no match)": "（无匹配）",
    "type to filter · ↑↓ / click · Enter = pick · Esc = cancel": "输入过滤 · ↑↓ / 点击 · Enter = 选择 · Esc = 取消",
    "↑↓ / click · Enter = pick · Esc = cancel": "↑↓ / 点击 · Enter = 选择 · Esc = 取消",
    "Y / Enter = yes · N / Esc = no": "Y / Enter = 是 · N / Esc = 否",
    "cut": "动画",
    "fx": "特效",
    "made by this tool": "本工具加的",
    "update removed it": "更新移除的",
    "search a card on the left (name or ID), then pick what to do on the right":
        "左边搜张卡（名字或 ID），右边挑要做什么",
    "newer line(s)": "条新日志",
    "no game": "无游戏",
    "working": "进行中",
    "Tab panel · / search · F2 dry-run · F3 filter · F5 refresh · Ctrl+Q quit":
        "Tab 切面板 · / 搜索 · F2 预演 · F3 筛选 · F5 刷新 · Ctrl+Q 退出",
    "Search": "搜索",
    "Cards": "卡片",
    "What to do": "做什么",
    "Log": "日志",
    "still writing": "还在写",
    "Quit when it's done, or the change is left half applied.": "等它写完再退，否则改动只应用一半。",
    "Drag the file into this window, or paste its path.": "把文件拖进这个窗口，或粘贴路径。",
    # ---- GUI: gui/app.py, gui/cardpick.py, gui/worker.py ----
    # (Cards / done 在 TUI 区已有, 同一键不写两遍)
    "Borrowing a cut-in": "借用召唤动画",
    "Cloning a cut-in": "克隆召唤动画",
    "Removing a cut-in": "移除召唤动画",
    "Exporting textures": "导出贴图",
    "Importing textures": "导入贴图",
    "Cut-in from a video": "从视频生成召唤动画",
    "Activation effect from a video": "从视频生成发动特效",
    "Resizing the effect": "缩放特效",
    "Borrowing an activation effect": "借用发动特效",
    "Removing an activation effect": "移除发动特效",
    "Replacing an effect sound": "替换特效音效",
    "Restoring an effect sound": "还原特效音效",
    "Exporting a pack": "导出整合包",
    "Installing a pack": "安装整合包",
    "Undo": "撤销",
    "Importing a Spine cut-in": "导入 Spine 动画",
    "Importing every Spine cut-in": "导入全部 Spine 动画",
    "Checking Spine cut-ins": "检查 Spine 动画",
    "%s already had a WAV from this tool, replacing it": "%s 本来就有本工具加的 WAV，现在替换",
    "Full screen — whole video as is, nothing cut": "全屏，整段视频原样，不裁切",
    "Square — crop the middle": "方形，裁中间",
    "AI cut-out — character only, background removed (slow)": "AI 抠像，只留角色，去掉背景（慢）",
    "Check the input": "检查输入",
    "File…": "文件…",
    "Folder…": "文件夹…",
    "Cut-in": "召唤动画",
    "Activation effect": "发动特效",
    "Share / install": "分享 / 安装",
    "History": "历史记录",
    "Ready": "就绪",
    "Dry run": "预演",
    "Game files are not touched: the log shows what would change.\n"
    "Exports (packs, textures) still write to the folder you pick.":
        "不碰游戏文件：日志里显示会改什么。\n导出（整合包、贴图）仍然写进你选的文件夹。",
    "Game folder…": "游戏目录…",
    "%s  ·  group %s": "%s  ·  数据组 %s",
    "Journal + backups: %s": "日志与备份：%s",
    "game not found": "找不到游戏",
    "Master Duel folder (the one with LocalData)": "大师决斗目录（里面有 LocalData 的那个）",
    "No game": "没有游戏",
    "No source": "没有来源",
    "Pick the game folder first (Game folder… at the top).": "先选游戏目录（顶部的游戏目录…）",
    "Busy": "忙",
    "Still working on: %s. Wait for it to finish.": "还在处理：%s。等它完成。",
    " (dry run)": "（预演）",
    "starting…": "启动中…",
    "⏳ %s — %s": "⏳ %s，%s",
    "elapsed %s": "已用 %s",
    "this step ~%s left  ·  ": "这一步大约还剩 %s  ·  ",
    "failed": "失败",
    "took %s": "用时 %s",
    "✔ %s: done in %s": "✔ %s：%s 完成",
    "✖ %s: failed after %s": "✖ %s：%s 后失败",
    "Didn't work": "没成功",
    "Still working": "仍在处理",
    "A job is still writing game files. Closing now can leave it half done.\nClose anyway?":
        "还有任务在写游戏文件。现在关窗口可能让它只写一半。\n仍然关闭？",
    "Confirm": "确认",
    "Replace the game's cut-in?": "覆盖官方召唤动画？",
    "%s already has a cut-in made by the game. Continuing replaces it: the game's version stops playing and yours plays instead.\n\nRemove brings the game's version back.":
        "%s 自带官方召唤动画。继续会覆盖它：官方那套不再播放，改成你做的这套。\n\n之后点「去除」会还原，官方那套回来。",
    "loading card names…": "卡名加载中…",
    "card names unavailable: %s (type card IDs instead)": "卡名数据不可用：%s（改打卡 ID）",
    "Search a card by name or ID…": "按名字或 ID 搜卡…",
    "All cards": "全部卡片",
    "Has a cut-in": "有召唤动画",
    "Has an activation effect": "有发动特效",
    "Has either": "任一有",
    "Has neither": "都没有",
    "Name": "名称",
    "Effect": "发动特效",
    "Same name, other ID": "同名卡，其他 ID",
    "→ Cut-in: this card": "→ 召唤动画：用这张卡",
    "→ Cut-in: use as donor": "→ 召唤动画：用作来源卡",
    "→ Effect: this card": "→ 发动特效：用这张卡",
    "→ Effect: use as donor": "→ 发动特效：用作来源卡",
    "%s result(s)": "%s 条结果",
    "effect: %s · sound %s · %s": "特效：%s · 音效 %s · %s",
    "built-in": "内置",
    "This printing has no cut-in, but %s (same card) does. "
    "If you play that version you already have it.":
        "这个版本没有召唤动画，但 %s（同一张卡）有。你玩那个版本的话就等于有了。",
    "Pick a card": "先选张卡",
    "Click a card in the table first.": "先在表格里点一张卡。",
    "Your cut-ins": "你的召唤动画",
    "Give a card a cut-in": "给一张卡加召唤动画",
    "Card ID": "卡片",
    "Donor card ID": "来源卡",
    "Replace the game's own cut-in": "替换游戏自带的召唤动画",
    "Borrow": "借用",
    "Clone (editable copy)": "克隆（可编辑副本）",
    "Remove": "移除",
    "Clone copies the donor's whole cut-in onto your card; the donor stays untouched. Pick a donor of the same summon type.":
        "克隆把来源卡的整套召唤动画复制到你的卡上，来源卡不受影响。请挑召唤类型相同的来源卡。",
    "From a video / GIF / frame folder": "从视频 / GIF / 帧文件夹",
    "Video": "视频",
    "Video (*.mp4 *.webm *.mov *.gif);;All (*)": "视频 (*.mp4 *.webm *.mov *.gif);;全部 (*)",
    "4800 = fills a 16:9 screen. 2880 = the character is exactly one screen tall":
        "4800 = 铺满 16:9 屏幕。2880 = 角色高度正好一屏",
    "Konami pop-in zoom": "K 社弹出缩放",
    "Sharpen (Real-ESRGAN)": "锐化（Real-ESRGAN）",
    "Source": "来源",
    "Mode": "模式",
    "Frames": "帧数",
    "px/frame": "像素/帧",
    "Seconds": "秒",
    "Size": "尺寸",
    "Build cut-in": "生成召唤动画",
    "Import Spine cut-in": "导入 Spine 动画",
    "Spine source": "Spine 来源",
    "Import to this card": "导入到这张卡",
    "Import all": "全部导入",
    "Check installed": "检查已安装的",
    "Source: a Spine 4.x export folder, zip or bundle (goes on the Card above), or a folder of "
    "them named by passcode / listed in cards.json (Import all skips cards that have a cut-in).":
        "来源：Spine 4.x 导出目录、zip 或 bundle（放到上面的卡片上），或这些的文件夹，"
        "用卡片密码命名或在 cards.json 里登记（全部导入会跳过已有召唤动画的卡）。",
    "Reskin (clones only)": "换皮（仅克隆）",
    "Export the texture pages + atlas, paint inside the regions, keep the size, import.":
        "导出贴图页和图集，在区域内作画，保持尺寸，再导入。",
    "Export textures…": "导出贴图…",
    "Import PNGs…": "导入 PNG…",
    "Remove the cut-in this tool added to %s?": "移除本工具加的召唤动画：%s？",
    "Pick a video, GIF or frame folder first.": "先选视频、GIF 或帧文件夹。",
    "Pick a Spine export, bundle, zip or folder first.": "先选 Spine 导出目录、bundle、zip 或文件夹。",
    "Import every Spine cut-in in this folder to cards that don't have one yet? "
    "This takes a while (about 10 s per card).":
        "把这个文件夹里所有 Spine 动画导入给还没有召唤动画的卡？这要花点时间（每张约 10 秒）。",
    "%s %s: %s": "%s %s：%s",
    "%d installed, %d with problems": "%d 个已安装，%d 个有问题",
    "Export to": "导出到",
    "exported %d texture(s) to %s": "已导出 %d 张贴图到 %s",
    "Painted textures": "画好的贴图",
    "Your effects": "你的发动特效",
    "Donors (every card with an effect)": "来源卡（全部有效果的卡）",
    "filter…": "过滤…",
    "Card": "卡片",
    "When": "时机",
    "Sound": "音效",
    "Borrow an effect": "借用特效",
    "Replace the game's own effect": "替换游戏自带的特效",
    "Best on cards with one effect, monster or spell/trap (like Konami's Monster Reborn or "
    "Divine Arsenal AA-ZEUS - Sky Thunder): it plays on every activation. Pick a donor whose "
    "'When' is chain; negated / destroyed / moved only fire on that event.":
        "单效果卡上最好用，怪兽或魔法陷阱都可以（比如官方的 Monster Reborn、"
        "Divine Arsenal AA-ZEUS - Sky Thunder）：每次发动都会播。来源卡选时机为连锁的；"
        "被无效、破坏、移动只在对应事件触发。",
    "From a video (fullscreen works, with sound)": "从视频生成（全屏可以，带声音）",
    "type to search a sound already on disk (empty = silent)": "打字搜盘上已有的音效（空 = 静音）",
    "Use the video's own audio (goes into the sound label below)": "使用视频自带的声音（进下面选的音效标签）",
    "Frame height px": "帧高像素",
    "Limit: 16384 px per side. 1080p = 120 frames max (8 x 15), ~22 fps over 5.5 s.":
        "上限：每边 16384 像素。1080p 最多 120 帧（8 x 15），5.5 秒约 22 帧每秒。",
    "Build effect": "生成发动特效",
    "Framing (no rebuild)": "缩放（不重新生成）",
    "Height on screen (1.0 = full height)": "屏幕上高度（1.0 = 满高）",
    "Apply": "应用",
    "Activation effect sound (replace with your WAV)": "发动特效音效（换成你的 WAV）",
    "pick a card above, its sound fills in here": "上面选张卡，它的音效会自动填进来",
    "WAV or video": "WAV 或视频",
    "WAV or video (*.wav *.mp4 *.webm *.mov *.mkv);;All (*)": "WAV 或视频 (*.wav *.mp4 *.webm *.mov *.mkv);;全部 (*)",
    "WAV / video": "WAV / 视频",
    "Every card whose activation effect uses this sound changes too. Cut-in sounds aren't here.":
        "发动特效用这个声音的卡全部跟着变。召唤动画的声音不在这里。",
    "Replace sound": "替换声音",
    "Restore original": "还原原版",
    "Remove the effect this tool added to %s?": "移除本工具加的特效：%s？",
    "Pick a video first.": "先选视频。",
    "Pick a sound label": "选个音效标签",
    "The video's audio needs an existing sound label to ride on (new labels are silent). "
    "Pick one in Sound, or untick the audio box.":
        "视频的声音需要挂在已有的音效标签上（新标签是静音的）。在音效里选一个，或取消勾选音频框。",
    " (also: %s)": "（还有：%s）",
    "Its effect has no sound. ": "它的特效没有声音。",
    "<span style='color:#3fb27f'>This card's effect plays %s%s. "
    "Pick a WAV (or the video itself) and press Replace.</span>":
        "<span style='color:#3fb27f'>这张卡的特效播 %s%s。选个 WAV（或视频本身），按替换。</span>",
    "<span style='color:#e0a030'>%sPick a sound in the list (it's borrowed, see below who else "
    "uses it), pick a WAV or the video, press Replace: this card switches to that sound.</span>":
        "<span style='color:#e0a030'>%s列表里选个声音（是借来的，下面看还有谁在用），"
        "选 WAV 或视频，按替换：这张卡会换成用它。</span>",
    "<span style='color:#8a8f98'>This card has no activation effect yet. "
    "Add one first (borrow or video).</span>":
        "<span style='color:#8a8f98'>这张卡还没有发动特效。先加一个（借用或视频）。</span>",
    "No sound.": "无声音。",
    "<span style='color:#e0a030'>Pick a sound label to carry the audio "
    "(new labels are silent, so an existing one is borrowed).</span>":
        "<span style='color:#e0a030'>选个音效标签来承载音频（新标签是静音的，所以借一个已有的）。</span>",
    "Also used by: %s%s. Replacing it changes theirs too.": "同样在用的卡：%s%s。替换它，它们的也跟着变。",
    "Missing": "缺东西",
    "Pick a sound and a WAV file first.": "先选声音和 WAV 文件。",
    "Export your work as a pack": "把你的成果导出为整合包",
    "Pick cards (nothing selected = all). Every dependency is included.": "选卡（不选 = 全部）。所有依赖都会带上。",
    "Export…": "导出…",
    "Install a pack": "安装整合包",
    "Zip or folder made by this tool. Cards that already have a game cut-in are skipped.":
        "本工具导出的 zip 或文件夹。游戏里已有召唤动画的卡会跳过。",
    "Install pack…": "安装整合包…",
    "Pack": "整合包",
    "Pack (*.zip);;All (*)": "整合包 (*.zip);;全部 (*)",
    "pack -> %s": "整合包 -> %s",
    "installed: %s": "已安装：%s",
    "Time": "时间",
    "What": "操作",
    "From": "来源",
    "Journal + backups: -": "日志与备份：-",
    "  [not downloaded]": "  [未下载]",
    "Log: %s": "日志：%s",
    "MD Cut-in Kit crashed": "MD Cut-in Kit 崩溃了",
    "the worker process stopped without a result": "工作进程没返回结果",
    "type a %s name or ID…": "打%s的名字或 ID…",
    "pick a %s first": "先选%s",
    "card names aren't loaded (no game folder yet, or still loading). Wait a moment, or type the card ID.":
        "卡名还没加载好（没有游戏目录，或还在加载）。稍等，或直接打卡 ID。",
    "No card named \"%s\". Did you mean %s (%s)? Pick it from the list.":
        "没有叫 \"%s\" 的卡。你想找的是 %s（%s）吗？从列表里选。",
    "\"%s\" matches several cards (%s…). Pick one from the list.": "\"%s\" 匹配到多张卡（%s…）。从列表里选一张。",
    # ---- ops/core: 日志 / 错误 / 进度 ----
    '"%s" matches %s cards, pick one by ID': '"%s" 匹配到 %s 张卡，用 ID 指定一张',
    "%d card names loaded (%s)": "已加载 %d 个卡名（%s）",
    "%s %s already installed by this tool, skipped": "%s %s 已由本工具安装，跳过",
    "%s %s: %s new file(s), %s changed, %s manifest entries": "%s %s：%s 个新文件，%s 个改动，%s 条清单条目",
    "%s %s: file missing inside the pack (%s), skipped": "%s %s：整合包内缺文件（%s），跳过",
    "%s %s: pack wants to change game files (%s), skipped": "%s %s：整合包想改游戏文件（%s），跳过",
    "art %s: artwork bundle missing inside the pack, skipped": "卡图 %s：整合包内缺插图 bundle，跳过",
    "art %s: card already has a game over-frame, skipped "
    "(install with replace to swap it)": "卡图 %s：这张卡游戏自带超框，跳过（用「覆盖已有」可以换掉）",
    "%s already exists. Pick another name or move it away.": "%s 已存在。换个名字，或把它移走。",
    "%s already has a cut-in from this tool. Remove it first.": "%s 已有本工具加的召唤动画。先移除它。",
    "no donor has %s texture pages (%s needed). Use fewer frames or a smaller frame size.":
        "没有来源卡能放下 %s 页贴图（需要 %s）。把帧数或「像素/帧」调小一点。",
    "%s: its chassis has %s texture page(s) in %s, cloning from %s instead":
        "%s：这套底盘在 %s 只有 %s 页贴图，改用 %s 克隆一份双页底盘。",
    "no donor has %s texture pages (%s needed). Use a source with fewer pages.":
        "没有来源卡能放下 %s 页贴图（需要 %s）。换一份页数少一点的素材。",
    "%s: chassis has too few texture pages, cloning from %s instead":
        "%s：这套底盘贴图页数不够，改用 %s 克隆一份。",
    "P%s: put %s low-quality file(s) back the way they were before":
        "P%s：低清（SD）那 %s 个文件已写回生成前的样子",
    "P%s: wrote %s preview frame(s) for the in-app player":
        "P%s：已存 %s 帧预览图，供软件内预览用",
    "P%s: could not write the preview frames (%s)":
        "P%s：预览帧没写成（%s），不影响这次生成",
    "P%s: %s used %s, switched to the standard Spine shader":
        "P%s：%s 原来用的是 %s，已换成标准 Spine shader",
    "P%s: %s page material(s) were effect shaders, switched to the standard one":
        "P%s：%s 页材质原是特效 shader，已换成标准那款",
    "also rewrite the SD textures (low-quality setting). Default: follow the setting page":
        "连低清（SD）贴图一起重写。默认跟随设置页里的「低清纹理兼容」",
    "put the SD textures back the way they were before the last cut-in":
        "把低清（SD）贴图写回上一次生成之前的样子",
    "low-quality compat writes a single texture page: %s frames allow at most about %spx per frame (now %s)":
        "低清兼容只写一页贴图：%s 帧最多约 %spx 一帧（当前 %s）",
    "P%s: can't find its skeleton data to point the animation at":
        "P%s：找不到它的骨架数据，动画引用没法改过去",
    "pointing the animation reference at the HD skeleton":
        "动画引用已改指高清骨架",
    "%s already has a cut-in from this tool. Restore it first.":
        "%s 已有本工具加的召唤动画。先点「复原」再生成。",
    "%s already has a game cut-in. Use force to replace it.": "%s 已有游戏自带的召唤动画。用 force 才能替换。",
    "%s already has a game effect. Use replace to swap it.": "%s 已有游戏自带的特效。用 replace 才能替换。",
    "%s already has an effect from this tool. Remove it first.": "%s 已有本工具加的发动特效。先移除它。",
    "%s already has an effect from this tool. Restore it first.":
        "%s 已有本工具加的发动特效。先点「复原」再生成。",
    "donor %s only has an opponent-side entry, nothing to borrow":
        "来源卡 %s 只有对手那一条条目，没有可借的",
    "%s dependency file(s) missing on disk, e.g. %s. Open those cards once in game.":
        "盘上缺 %s 个依赖文件，例如 %s。在游戏里见过那些卡就行了。",
    "%s game files for %s %s (%s bundle(s))": "%s %s %s 的游戏文件（%s 个 bundle）",
    "%s has a borrowed cut-in. Remove it, the video needs its own clone.":
        "%s 是借来的召唤动画。移除它，视频需要自己的克隆。",
    "%s has no activation effect. Run `runfx list` for donors.": "%s 没有发动特效。用 `runfx list` 看来源卡。",
    "%s has no audio track": "%s 没有音轨",
    "%s has no audio track. Untick 'use the video's own audio'.": "%s 没有音轨。取消勾选'使用视频自带的声音'。",
    "%s has no cut-in, can't be a donor": "%s 没有召唤动画，不能当来源卡",
    "%s has no decodable audio": "%s 里没有可解码的音频",
    "%s is built into the game app and cannot be previewed": "%s 内置在游戏程序里，无法试听",
    "%s is built into the game app (data.unity3d), not a downloaded file, so it can't be replaced. "
    "Give the effect another sound label and replace that one instead.":
        "%s 内置在游戏程序里（data.unity3d），不是下载下来的文件，换不了。给特效换个音效标签，替换那个。",
    "%s is not a clone. Reskinning a borrowed cut-in would repaint the donor too. Clone it first.":
        "%s 不是克隆。给借来的动画换皮会连来源卡一起改。先克隆。",
    "%s is a template donor card. Its cut-in cannot be changed.":
        "%s 是来源卡（其它卡克隆底盘的模板），不能修改它的召唤动画。",
    "could not clear the custom material overrides on the prefab, keeping it as is":
        "清不掉 prefab 上的自定义材质覆盖，按原样保留",
    "cleared the custom material overrides in the %s prefab":
        "已清掉 %s 的 prefab 里那份自定义材质覆盖",
    "%s not found": "找不到 %s",
    "%s not found in %s": "%s 里没有 %s",
    "%s was already replaced by this tool. Restore it first.": "%s 已被本工具替换过。先还原。",
    "%s was replaced by a game update, left as the game has it": "%s 被游戏更新换掉了，按游戏现在的样子保留",
    "%s: clip not on disk (not downloaded, or a new label). It would be silent. Pick one that is.":
        "%s：音频不在盘上（没下载，或是新标签）。用了是静音。挑个在盘上的。",
    "%s: effect isn't in the game's list right now (game update?), redo that card":
        "%s：特效现在不在游戏的列表里（游戏更新了？），需要重做这张卡",
    "%s: needs a plain PCM .wav (%s). Convert it: ffmpeg -i in.mp3 -c:a pcm_s16le out.wav":
        "%s：需要普通 PCM 的 .wav（%s）。转换：ffmpeg -i in.mp3 -c:a pcm_s16le out.wav",
    "%s: no .resource in clip bundle": "%s：音频 bundle 里没有 .resource",
    "%s: no activation effect from this tool (only effects you added can get a new sound)":
        "%s：没有本工具加的发动特效（只有自己加的特效能换声音）",
    "%s: no activation effect from this tool to remove": "%s：没有本工具加的发动特效可移除",
    "%s: no cut-in from this tool to remove": "%s：没有本工具加的召唤动画可移除",
    "%s: no video effect from this tool": "%s：没有本工具加的视频特效",
    "%s: not an image (%s)": "%s：不是图片（%s）",
    "%s: nothing to restore": "%s：没有可还原的",
    "%s: the game now ships its own %s for this card, yours was left off":
        "%s：游戏现在自带这张卡的%s，你的没被覆盖",
    "%s: unknown kind %r, skipped": "%s：未知类型 %r，跳过",
    "(silent)": "（静音）",
    "CardPictureFontSetting has no card id list": "CardPictureFontSetting 里没有卡 ID 列表",
    "Master Duel is running. Close it completely first.": "大师决斗正在运行。先彻底关掉它。",
    "Master Duel not found. Pass --game <folder> or set MDSTUDIO_GAME.":
        "找不到大师决斗。用 --game <目录> 指定，或设置 MDSTUDIO_GAME。",
    "P%s: can't find its scale folders in the manifest": "P%s：在清单里找不到它的缩放目录",
    "Real-ESRGAN not set up (MDSTUDIO_ESRGAN), skipping sharpen": "Real-ESRGAN 没配好（MDSTUDIO_ESRGAN），跳过锐化",
    "WAV must be mono or stereo": "WAV 只能是单声道或立体声",
    "[dry-run] copy %s -> %s": "[预演] 复制 %s -> %s",
    "[dry-run] delete %s": "[预演] 删除 %s",
    "[dry-run] then: put the video's sound into %s": "[预演] 然后：把视频的声音放进 %s",
    "[dry-run] then: replace skeleton + atlas + texture of P%s (%s frames)":
        "[预演] 然后：替换 P%s 的骨架、图集和贴图（%s 帧）",
    "[dry-run] write %s (%s bytes)": "[预演] 写入 %s（%s 字节）",
    "a frame folder has no sound. Untick 'use the video's own audio' or pick a sound.":
        "帧文件夹没有声音。取消勾选'使用视频自带的声音'，或选个声音。",
    "also undoing %s on %s (it was built on top)": "连同撤销 %s 在 %s 上的改动（它叠在这条上面）",
    "any language": "任何语言",
    "background removal found no character in any frame": "抠图在任何一帧里都没找到角色",
    "backup missing for %s, left as is": "%s 的备份不见了，按原样保留",
    "bad card entry in pack, skipped": "整合包里有个卡的条目是坏的，跳过",
    "a task is still running. Wait for it to finish, then switch account.": "还有动作在跑，等它完成再切换账号。",
    "bad card entry in pack": "整合包里有个卡的条目是坏的",
    "bad layer block in pack": "整合包里的分层信息格式不对",
    "bad layer path in pack: %s": "整合包里的分层路径不合法：%s",
    "bad layer params for %s, skipped": "%s 的分层参数不对，跳过",
    "layer file gone, exporting without it: %s": "分层素材已不在，导出时不带它：%s",
    "layers for %s skipped: %s": "%s 的分层素材跳过：%s",
    "layer file missing inside the pack: %s": "整合包内缺分层素材：%s",
    "layer file empty or too large: %s": "分层素材是空的或太大：%s",
    "layer file is not a valid image: %s": "分层素材不是有效的图片：%s",
    "building the %sx%s sheet (%s frames)": "拼 %sx%s 的序列帧（%s 帧）",
    "building the sheet": "拼序列帧",
    "%s frames at %spx don't fit one texture page (low-quality compat writes a single page). Lower the size per frame or reduce the count.": "%s 帧按每帧 %s 像素放不进一页贴图（低清兼容只写一页），请调小像素/帧或减少帧数",
    "%s frames at %spx need more than two texture pages. Lower the size per frame or reduce the frame count.": "%s 帧按每帧 %s 像素需要超过两页贴图，请调小像素/帧或减少帧数",
    "%s frames at %spx need more than %s texture page(s). Lower the size per frame or reduce the frame count.": "%s 帧按每帧 %s 像素需要超过 %s 页贴图，请调小像素/帧或减少帧数",
    "%s frames at %spx need about %s GB of memory. Reduce the frame count or the size per frame.": "%s 帧按每帧 %s 像素大约要 %s GB 内存，请减少帧数或调小像素/帧",
    "the source has only %s frame(s) but %s were requested. Lower the frame count or use a longer clip.": "素材只有 %s 帧，但要生成 %s 帧，请减少帧数或换更长的素材",
    "can't find the video particle in the bundle": "在 bundle 里找不到视频粒子",
    "can't read %s": "读不了 %s",
    "can't read the length of %s": "读不了 %s 的长度",
    "can't save the card name cache: %s": "卡名缓存存不下去：%s",
    "can't save the card index cache: %s": "卡数据缓存存不下去：%s",
    "can't save the real card id cache: %s": "真卡号缓存存不下去：%s",
    "can't save the unity table cache: %s": "卡表缓存存不下去：%s",
    "card names aren't loaded, use the card ID": "卡名还没加载，用卡 ID",
    "card text key not found (game format changed?)": "找不到卡文本密钥（游戏格式变了？）",
    "card %s has no artwork": "卡 %s 没有卡图",
    "card %s has no artwork bundle to write": "卡 %s 没有可写的卡图 bundle",
    "card %s has no artwork on disk": "盘上没有卡 %s 的卡图",
    "card %s has no over-frame we made": "卡 %s 没有本工具做的超框",
    "card %s is a placeholder copy; the game renders %s": "%s 是占位副本号，游戏实际渲染 %s",
    "chassis %s not downloaded yet (see Mirror Force once in game)": "底盘 %s 还没下载（在游戏里用一次神圣防护罩）",
    "chassis has no PlayableDirector, it would freeze the duel": "底盘没有 PlayableDirector，会让决斗卡死",
    "chassis has no usable particle (_BaseMap texture inside the bundle)": "底盘没有能用的粒子（bundle 里没有 _BaseMap 贴图）",
    "checking": "检查",
    "checking %s change(s) against the game": "对照游戏检查 %s 处改动",
    "cloning %s from %s first": "先把 %s 从 %s 克隆出来",
    "cutin %s: card already has a game cut-in, skipped": "召唤动画 %s：卡已有游戏自带的召唤动画，跳过",
    "cutting out the character": "抠角色",
    "cutting out the character in %s frame(s) (slowest part)": "抠 %s 帧里的角色（最慢的一步）",
    "cutting the character out needs onnxruntime. Run:  python -m pip install onnxruntime   "
    "(or pick mode square / full)":
        "抠角色需要 onnxruntime。运行：python -m pip install onnxruntime（或选 square / full 模式）",
    "background-removal model not found. Put isnet-anime.onnx in %s":
        "找不到抠图模型。请把 isnet-anime.onnx 放到 %s",
    "donor %s %s prefab not downloaded yet (see it once in game)": "来源卡 %s 的 %s prefab 还没下载（在游戏里见它一次）",
    "donor %s is missing %s file(s) on disk, e.g. %s": "来源卡 %s 在盘上缺 %s 个文件，例如 %s",
    "donor effect %s not downloaded yet (see it once in game)": "来源卡的特效 %s 还没下载（在游戏里见它一次）",
    "duration max is %ss": "时长上限 %s 秒",
    "effect %s: %s already exists here with different content, skipped": "特效 %s：%s 在这里已存在且内容不同，跳过",
    "effect %s: card already has a game effect, skipped (install with replace to swap it)":
        "特效 %s：卡已有游戏自带的特效，跳过（用 replace 安装才能替换）",
    "effect %s: needs %s, not on this machine (open that card once in game), skipped":
        "特效 %s：需要 %s，这台机器上没有（在游戏里见那张卡一次），跳过",
    "effect bundle is gone, redo that card": "特效 bundle 没了，需要重做这张卡",
    "effect sound of %s -> %s": "%s 的特效音效 -> %s",
    "empty card": "卡是空的",
    "exported %d card(s), %d bundle(s) -> %s": "已导出 %d 张卡、%d 个 bundle -> %s",
    "ffmpeg couldn't take the sound out: %s": "ffmpeg 抽不出声音：%s",
    "framing %s -> %s": "%s 的缩放 -> %s",
    "journal is damaged: %s (%s). Restore it from journal.json.tmp or remove it "
    "(the tool then forgets what it added)":
        "日志损坏了：%s（%s）。从 journal.json.tmp 恢复，或删掉它（工具会忘记加过的东西）",
    "loading the background-removal model": "加载抠图模型",
    "locating card name data (first run after an update, takes a moment)…": "定位卡名数据（更新后第一次运行，要一会儿）…",
    "manifest_tcg not found in the active LocalData group": "在当前生效的 LocalData 数据组里找不到 manifest_tcg",
    "missing %s": "缺 %s",
    "missing P%sTimeline": "缺 P%sTimeline",
    "%s: no Timeline asset found (not as its own bundle, and not "
    "inside the prefab either).":
        "%s：找不到它的 Timeline 资产，独立包里没有，prefab 包里也没有。",
    "P%s: cut-in window %ss (the Timeline lives inside the %s prefab)":
        "P%s：召唤动画窗口 %s 秒（Timeline 就在 %s 的 prefab 包里）",
    "P%s: aligned %s more Timeline bundle(s) to %ss":
        "P%s：另外 %s 个 Timeline 包也对齐到 %s 秒",
    "P%s: filled %s more embedded bundle(s) with the new skeleton":
        "P%s：另外 %s 个内嵌包也换成了新骨架",
    "%s: this card keeps its skeleton inside the %s prefab, "
    "wrote the skeleton, atlas and window there":
        "%s：这张卡的骨架整个塞在 %s 的 prefab 包里，骨架、图集和窗口都写在那里",
    "no LocalData group under %s": "%s 下没有 LocalData 数据组",
    "no TextAsset in bundle": "bundle 里没有 TextAsset",
    "no Texture2D %s in bundle": "bundle 里没有名为 %s 的 Texture2D",
    "no card named like \"%s\"": "没有叫 \"%s\" 的卡",
    "no card names for %s on disk. The game only keeps the language it's set to; "
    "use that one (--lang), or open the game once.":
        "盘上没有 %s 的卡名。游戏只留当前设置的语言；用那个语言（--lang），或打开一次游戏。",
    "no file named like the exported ones (SD_xxx.png / HighEnd_HD_xxx.png)":
        "没有文件名像导出时的那些（SD_xxx.png / HighEnd_HD_xxx.png）",
    "no frames read from %s": "从 %s 没读到帧",
    "no free effect id left": "没有空余的特效编号了",
    "no images in %s": "%s 里没有图片",
    "no matching texture names. Use the names from reskin export.": "没有匹配的贴图名。用换皮导出时的名字。",
    "no such change: %s (see history)": "没有这条改动：%s（见 history）",
    "not a pack made by this tool (%s: %s)": "不是本工具做的整合包（%s：%s）",
    "not enough memory to pack a %sx%s texture. Close other programs, or use fewer frames / "
    "a smaller frame height.":
        "压缩 %sx%s 的贴图内存不够。关掉其他程序，或少用几帧、把帧高调小。",
    "nothing to export for those cards": "那些卡没有可导出的东西",
    "packing the cut-in textures for P%s (texture compression, can take a minute)":
        "压缩 P%s 的召唤动画贴图（贴图压缩，可能要一分钟）",
    "P%s: no animation reference asset, skipped retargeting":
        "P%s：没有动画引用资产，跳过骨架重定向",
    "P%s: animation reference %s not found, skipped retargeting":
        "P%s：找不到动画引用资产 %s，跳过骨架重定向",
    "P%s: animation reference %s has no external skeleton, left as is":
        "P%s：动画引用 %s 没有外部骨架，保持原样",
    "P%s: animation reference %s already points at the HD skeleton":
        "P%s：动画引用 %s 已经指向 HD 骨架",
    "P%s: pointed the animation reference %s at the HD skeleton":
        "P%s：动画引用 %s 已改指 HD 骨架",
    "P%s: the dependency list of %s now loads the HD skeleton":
        "P%s：%s 的依赖表已改为加载 HD 骨架",
    "%s plays a cut-in borrowed from another card and has no HD resources "
    "of its own, so a video cut-in can't be written onto it. Remove its "
    "cut-in first, then generate; the tool will clone an HD chassis.":
        "%s 的召唤动画是借用别的卡的，自己没有高清资源，写不进视频帧。先点复原，再生成，"
        "工具会给它克隆一套高清底盘。",
    "packing the effect bundle Ef%s (texture compression, can take a minute)":
        "压缩特效 bundle Ef%s（贴图压缩，可能要一分钟）",
    "rate/channels not supported by FSB5": "FSB5 不支持这个采样率/声道数",
    "locating game data": "定位游戏数据",
    "parsing cards": "解析卡片",
    "preparing the card index": "准备卡片数据",
    "reading %s frame(s) from %s": "读 %s 帧，来自 %s",
    "reading %s image(s) from %s": "读 %s 张图，来自 %s",
    "reading card tables": "读卡片表",
    "reading frames": "读帧",
    "reading game data tables": "读游戏数据表",
    "resizing": "缩放",
    "resizing %s frame(s)": "缩放 %s 帧",
    "sharpening": "锐化",
    "sharpening %s frame(s)": "锐化 %s 帧",
    "sheet %sx%s is over the %spx limit. Use fewer frames or a smaller size.":
        "序列帧 %sx%s 超过 %s 像素上限。少用几帧，或把尺寸调小。",
    "no frames to pack": "没有可以打包的帧",
    "sheet is over the %spx limit. Use fewer frames or a smaller size.":
        "序列帧超过 %s 像素上限。少用几帧，或把每帧像素调小。",
    "%s borrows its cut-in from %s, registering it as its own":
        "%s 的召唤动画是从 %s 借来的，已登记成用它自己的",
    "pick a donor card for this animation first": "先选一张来源卡。这张卡自己没有召唤动画，要从有动画的卡复制一套。",
    "sheet is over the %spx limit even split in two. Use fewer frames or a smaller size.":
        "分成两页也超过 %s 像素上限。少用几帧，或把每帧像素调小。",
    "this cut-in chassis has %s texture page(s) in %s, but the sheet needs %s. Use fewer frames or a smaller frame size.":
        "这套动画底盘在 %s 里只有 %s 页贴图，而序列帧需要 %s 页。少用几帧，或把每帧像素调小。",
    "taking the sound out of %s": "从 %s 抽声音",
    "taking the sound out of a video needs ffmpeg. Run:  python -m pip install imageio-ffmpeg":
        "从视频抽声音需要 ffmpeg。运行：python -m pip install imageio-ffmpeg",
    "target and donor are the same card": "目标卡和来源卡是同一张",
    "the cut-in Timeline has no 'animation' clip to stretch": "召唤动画的 Timeline 里没有 'animation' 片段可拉长",
    "the game's effect list is empty, can't build an entry (game format changed?)":
        "游戏的特效列表是空的，建不出条目（游戏格式变了？）",
    "to use the video's own sound, pick which sound label carries it (new labels are silent, "
    "so an existing one is borrowed)":
        "要用视频自带的声音，先选一个承载它的音效标签（新标签是静音的，所以借一个已有的）",
    "undoing %s change(s)": "撤销 %s 处改动",
    "unsupported WAV sample width %s": "不支持的 WAV 位深 %s",
    "unsupported pack format %s": "不支持的整合包格式 %s",
    "this pack is from tool version %s, yours is %s. The major version has "
    "to match; update the tool, or ask for a pack made by yours.":
        "这个包是 %s 版工具做的，你的是 %s。主版本必须一致：升级工具，或者让对方用你的版本重新导出。",
    "video features need extra packages. Run:  python -m pip install opencv-python-headless":
        "视频功能需要额外包。运行：python -m pip install opencv-python-headless",
    "writing": "写入",
    "writing files": "写文件",
    # ---- 弹出曲线 (缩放 + 烘进帧图的透明度) ----
    "Pop-in zoom": "弹出缩放",
    "Pop curve": "弹出曲线",
    "Curve preset": "曲线预设",
    "Custom curve": "自定义曲线",
    "Silvicola preset": "Silvicola 配置",
    "Custom": "自定义",
    "Offset X": "X 偏移",
    "Offset Y": "Y 偏移",
    "Rotation": "旋转 R",
    "Zoom": "倍率",
    "Rotate the whole cut-in; positive = counter-clockwise (degrees).":
        "整体旋转，正数逆时针。单位是角度。",
    "rotate the cut-in, in degrees (positive = counter-clockwise)": "整体旋转，单位角度（正数逆时针）",
    "Shift the whole cut-in sideways; positive = right. Unit = pixels of the frame image.":
        "整体左右移动，正数向右。单位是帧图像的像素。",
    "Shift the whole cut-in up/down; positive = up. Unit = pixels of the frame image.":
        "整体上下移动，正数向上。单位是帧图像的像素。",
    "Overall zoom multiplied onto the pop curve. 1 = as generated.":
        "整体放大倍率，乘在弹出曲线上。1 = 按生成的尺寸。",
    "shift sideways, in character heights (1 = one character height, positive = right)":
        "整体左右移动，单位是角色高度（1 = 一个角色高度，正数向右）",
    "shift up/down, in character heights (1 = one character height, positive = up)":
        "整体上下移动，单位是角色高度（1 = 一个角色高度，正数向上）",
    "overall zoom multiplier (1 = as generated)": "整体放大倍率（1 = 按生成的尺寸）",
    "One group per keyframe: frame,scale,opacity in percent, separated by <. Example: 0,10,10<8,70,50. Blank = the built-in curve.":
        "每组一个关键帧：帧,缩放,透明度（百分比），组之间用 < 隔开，例如 0,10,10<8,70,50；留空用内置的官方曲线。",
    "Keyframe should look like 0,10,10 (frame,scale,opacity): %s":
        "关键帧要写成 帧,缩放,透明度，例如 0,10,10：%s",
    "The scale curve needs at least 2 keyframes": "缩放曲线至少要两个关键帧",
    "Scale curve frames must increase from left to right": "缩放曲线的帧号要从小到大",
    "custom pop keyframes: frame,scale,opacity in percent, e.g. \"(0,10,10)(8,70,50)(16,110,100)\"":
        "自定义弹出关键帧：帧,缩放,透明度（百分比），例如 \"(0,10,10)(8,70,50)(16,110,100)\"",
    "upscaling %s frame(s) %sx (GPU)": "超分放大 %s 帧 %s 倍（走显卡）",
    "upscaling": "超分放大",
    "Real-ESRGAN not found, skipping sharpen": "找不到 Real-ESRGAN，跳过锐化",
    "Real-ESRGAN failed: %s": "Real-ESRGAN 运行失败：%s",
    "4x super-resolution on the GPU. The fast model takes about 2s per frame, the slow one about 7s. "
    "Needs tools/realesrgan/realesrgan-ncnn-vulkan.exe.":
        "用显卡做 4 倍超分。快模型每帧约 2 秒，慢模型约 7 秒。"
        "需要 tools/realesrgan/realesrgan-ncnn-vulkan.exe。",
    "Fast — video footage (≈2s/frame)": "快 — 实拍/视频素材（每帧约 2 秒）",
    "Slow — anime line art (≈7s/frame, cleaner)": "慢 — 动画线稿（每帧约 7 秒，边缘更干净）",
    "Fast: trained on compressed video, keeps up with noisy footage, about 2 seconds per frame. Slow: trained on anime line art, cleaner edges, about 7 seconds per frame (3x the time for the same clip).":
        "快：面向压缩过的视频素材，能压住噪点，每帧约 2 秒。"
        "慢：面向动画线稿，边缘更干净，每帧约 7 秒，同一段素材要多花三倍时间。",
    "Real-ESRGAN model: videov3 (fast, video) or x4plus-anime (slow, line art)":
        "Real-ESRGAN 模型：videov3（快，视频）或 x4plus-anime（慢，线稿）",
    # ---- 视频生成方案 ----
    "Scheme": "方案",
    "Default": "默认",
    "Video / GIF / frames": "视频 / GIF / 帧文件夹",
    "Spine": "Spine",
    "Has a game cut-in": "官方有动画",
    "Clone copies the donor's cut-in onto your card; the donor stays untouched.":
        "克隆把来源卡的召唤动画复制到你的卡上，来源卡不受影响。",
    "This card has a game cut-in of its own; cloning replaces it. The donor defaults to the card itself.":
        "这张卡官方自带召唤动画，克隆会覆盖它；来源卡默认填这张卡自己。",
    "Curve": "曲线",
    "Advanced": "高级",
    "This will replace the game's own cut-in.": "当前操作会覆盖官方动画。",
    "Nothing to undo": "没有可回退的内容",
    "%s is still the game's own cut-in. There's nothing of ours to remove.":
        "%s 现在就是官方原样，没有本工具加的动画可移除。",
    "%s has no cut-in from this tool yet.": "%s 还没有本工具加的召唤动画。",
    "The donor is left untouched.": "来源卡不受影响。",
    "This card already has our cut-in. Remove it before cloning again.":
        "这张卡已经有本工具加的动画，要重做请先移除。",
    "Clone copies the donor's whole cut-in onto your card. The copy is yours: reskin and video "
    "rebuild work on it, the donor is untouched.":
        "克隆把来源卡的整套召唤动画复制到你的卡上。副本归你，换皮与视频重建都改副本，来源卡不受影响。",
    "Save as scheme…": "保存为方案…",
    "Delete the selected scheme": "删除选中的方案",
    "Save scheme": "保存方案",
    "Name of the new scheme:": "新方案的名字：",
    "Delete the scheme \"%s\"?": "删除方案「%s」？",
    # ---- Spine 导入 ----
    "atlas has more than %s pages, the chassis only has %s": "图集超过 %s 页，底盘只有 %s 页",
    "skeleton has no animation %s": "骨架里没有动画 %s",
    "%s atlas pages, the chassis only has 2": "图集有 %s 页，底盘只能放 2 页",
    "%s atlas page(s) but %s texture(s)": "图集有 %s 页，但给了 %s 张贴图",
    "skeleton is Spine %s.%s, the game runs Spine %s.%s. Export it again as Spine %s.x JSON.":
        "骨架是 Spine %s.%s，游戏用的是 Spine %s.%s。请按 Spine %s.x 的 JSON 重新导出。",
    "skeleton is Spine %s.%s, the game runs %s.%s; it usually loads, check it in Solo":
        "骨架是 Spine %s.%s，游戏用的是 %s.%s；通常能载入，请在单人模式里确认",
    "%s: no Spine skeleton JSON + atlas inside": "%s：里面没有 Spine 骨架 JSON 和图集",
    "atlas page %s has no texture": "图集页 %s 找不到对应贴图",
    "%s: binary .skel is not supported, export the skeleton as JSON":
        "%s：不支持二进制 .skel，请把骨架导出成 JSON",
    "%s: no skeleton .json": "%s：没有骨架 .json",
    "%s: no .atlas": "%s：没有 .atlas",
    "%s: atlas page %s.png not found next to the atlas": "%s：图集旁边找不到 %s.png",
    "skeleton has no animation %s, it has %s": "骨架里没有动画 %s，只有 %s",
    "%s: not valid JSON (%s)": "%s：不是合法的 JSON（%s）",
    "%s: no Spine cut-in for this card under %s": "%s：这个位置下没有这张卡的 Spine 召唤动画：%s",
    "%s: not a Unity bundle (%s)": "%s：不是 Unity bundle（%s）",
    "chassis page-1 material has no Spine/Skeleton shader": "底盘的 1 号页材质没有 Spine/Skeleton 着色器",
    "chassis page-2 shader is not inside its bundle": "底盘 2 号页的着色器不在它自己的 bundle 里",
    "building": "构建中",
    "%s: built, but the check found problems:\n  %s": "%s：已生成，但检查发现问题：\n  %s",
    "%s: no cut-in files in the manifest": "%s：清单里没有召唤动画的文件",
    "%s missing file(s), e.g. %s": "缺 %s 个文件，例如 %s",
    "%s: atlas page %s.png has no texture with that name": "%s：图集页 %s.png 没有同名贴图",
    "%s: page %s is drawn with %s": "%s：%s 页用的着色器是 %s",
    "%s: %s image(s) missing from the atlas, e.g. %s": "%s：图集里缺 %s 张图，例如 %s",
    "%s: Timeline plays %s, skeleton has %s": "%s：Timeline 播的是 %s，骨架里只有 %s",
    "%s: start animation %s is not in the skeleton": "%s：起始动画 %s 不在骨架里",
    "  would rebuild %s (dry run)": "  会重建 %s（预演）",
    "no Spine cut-ins found under %s": "%s 下没找到任何 Spine 召唤动画",
    "%s: your import was wiped by a game update. Import it again.":
        "%s：你导入的东西被游戏更新冲掉了，请重新导入一次",
    "%s already has a cut-in you made with this tool (not a Spine import). Remove it first.":
        "%s 已经有你用这个工具做的召唤动画（不是 Spine 导入的），请先移除。",
    "%s already imported by this tool and passes --check": "%s 已经由这个工具导入过，并且 --check 通过",
    "%s already imported by this tool but --check finds problems (%s). Run again with --force to rebuild it.":
        "%s 已经导入过，但 --check 发现问题（%s），加 --force 可以重新生成。",
    "  rebuilding, --check found: %s": "  重建中，--check 发现：%s",
    "  skipped: %s": "  跳过：%s",
    "%s imported, %s skipped": "导入 %s 个，跳过 %s 个",
    # ---- 借用源卡预设 ----
    "(custom)": "（自定义）",
    "Normal / Effect": "通常／效果",
    "Fusion": "融合",
    "Ritual": "仪式",
    "Synchro": "同步",
    "Xyz": "超量",
    "Pendulum": "灵摆",
    "Link": "连接",
    "Pick a donor whose summon type matches the card you're editing. All of these were test-cloned successfully.":
        "选一张召唤类型和你正在改的卡一致的源卡。这七张都是各类里结构最简单的官方动画，实测克隆通过。",
    # ---- 抠像模式 ----
    "AI cut-out — detects the green/blue backdrop (slow)": "AI 抠像 — 自动识别绿幕/蓝幕（慢）",
    "the frames already have a transparent background, AI cut-out is skipped":
        "帧本身已经带透明背景，跳过 AI 抠像",
    "backdrop detected, removing it": "检测到幕布，正在去背景",
    "no transparency and no backdrop found, using the whole frame":
        "没有透明通道也没检测到幕布，整段原样使用",
    "auto (default) = keep frames that already have transparency, remove a detected backdrop, otherwise use the whole frame; full/square/matte force one behaviour":
        "auto（默认）= 自带透明的帧原样保留、检出幕布就去背景、都没有就整段原样用；"
        "full/square/matte 强制指定某一种",
    "Sharpening": "锐化",
    "full = whole video as is, nothing cut (default); matte = AI cut-out of the character (green/blue backdrop is detected automatically)":
        "full = 整段视频原样用（默认）；matte = AI 抠像只留角色（绿幕/蓝幕自动识别）",

    # ---- 设置页 / 账号 ----
    "Settings": "设置",
    "Game folder": "游戏目录",
    "Folder": "目录",
    "The folder that contains LocalData. Detected from Steam automatically; browse to it if detection fails.":
        "包含 LocalData 的那一层目录。会自动从 Steam 找；找不到再手动指。",
    "Browse…": "浏览…",
    "Detect again": "重新检测",
    "Account": "账号",
    "Each account has its own copy of the game data. Changes only apply to the account picked here.":
        "每个账号各有一份游戏数据，改动只作用于这里选中的账号。",
    "Each account keeps its own copy of the files; history is per account too.":
        "每个账号的文件各自独立，历史也分开保存。",
    "Maintenance": "维护",
    "History stored in": "历史存放于",
    "Writes nothing: the log only lists what would change. Exports still work.":
        "不写游戏文件，日志只列出会改什么；导出照常。",
    "%s  ·  %s files": "%s  ·  %s 个文件",
    "%s  ·  account %s": "%s  ·  账号 %s",
    "(no account found)": "（没找到账号）",
    "(none yet)": "（还没有）",
    "(not found)": "（未找到）",
    "Not a game folder": "不是游戏目录",
    "Not found": "没找到",
    "%s does not contain LocalData/<account>/0000.\nPick the folder that holds LocalData.":
        "%s 下面没有 LocalData/<账号>/0000。请选包含 LocalData 的那一层目录。",
    "Dry run: nothing is written to the game. The log lists every file and byte count that would change, so you can check before committing.":
        "预演：不往游戏里写任何东西，只在日志里列出会改哪些文件、各多少字节，确认无误再真正执行。",
    "Pick the game folder first (Settings → Game folder).": "先到「设置 → 游戏目录」里选好游戏目录。",
    "account %s not found under %s": "%s 下面没有账号 %s",
    "switched to account %s": "已切换到账号 %s",
    "Note name": "备注名",
    "optional, e.g. main account": "可选，例如「主号」",
    "Shown next to the account hash in the title bar. Saves as soon as you leave the field.":
        "显示在标题栏的账号哈希旁边。离开输入框即保存。",
    "Dry run mode": "预演模式",
    "Dry run: nothing is written to the game. The log lists every file and byte count that would change, so you can check before committing. A badge stays in the title bar while the mode is on — click it to come back here.":
        "预演：不往游戏里写任何东西，日志会列出会改哪些文件、各多少字节，确认无误再真正执行。"
        "开着的时候标题栏正中会一直显示提示，点它回到这里。",
    # ---- 超框: ops/overframe.py + ops/spine.py ----
    "Unknown": "未知",
    "%s not found in the gate bundle": "登记表 bundle 里找不到 %s",
    "frame not found: %s": "找不到卡框：%s",
    "rush duel frame not found: %s": "找不到 Rush Duel 卡框：%s",
    "artwork": "卡图区",
    "data.unity3d not found: %s": "找不到 data.unity3d：%s",
    "no backup to restore": "没有可还原的备份",
    "image not found: %s": "找不到图片：%s",
    "no texture in %s": "%s 里没有贴图",
    "no texture in the artwork bundle": "卡图 bundle 里没有贴图",
    "over-frame gate bundle not found under %s": "在 %s 下找不到超框登记表 bundle",
    "over-frame gate: stopped after %s probes without a bundle covering "
    "the built-in table, using %s":
        "超框登记表：探了 %s 个 bundle 仍未找到能覆盖内置表的那份，改用 %s",
    "card art %s: re-registered as over-frame": "卡图 %s：已重新登记为超框",
    "card art registration not restored: %s": "卡图登记没能补回：%s",
    "over-frame table: restored %s official entries": "超框登记表：补回 %s 条官方条目",
    "download failed: %s": "下载失败：%s",
    "download failed: nothing was written": "下载失败：没有写入任何数据",
    "nothing was written": "没有收到任何数据",
    "download was interrupted: %s": "下载中断：%s",
    "nothing left to undo for this pack": "这个包已经没有可撤的内容了",
    "this pack was already fully reverted; %s change(s) from before the install were left untouched":
        "这个包之前已经复原过了。另有 %s 条是安装之前就有的改动，没有动；要撤请在对应页面或历史页操作。",
    "no such install record (see history)": "找不到这条安装记录（见历史页）",
    "this install record has no detail; undo it card by card in history":
        "这条安装记录没有明细，请在历史页逐卡撤销",
    "over-frame table restored for %s": "超框登记表已为 %s 恢复",
    "over-frame table not restored: %s": "超框登记表没能恢复：%s",
    "already fetched is kept, press download again to resume":
        "已经下好的部分会保留，再点一次「下载」就能接着下。",
    "the server returned %s": "服务器返回 %s",
    "the connection was cut off by the server": "连接被服务器中途断开",
    "verifying %s": "校验 %s",
    "retrying %s (%s)": "重试 %s（%s）",
    "the connection timed out": "连接超时",
    "the connection could not be opened": "连不上服务器",
    "checksum mismatch": "文件对不上（可能没下完）",
    "no data came through": "没有收到任何数据",
    "checksum mismatch (got %s)": "校验不通过（得到 %s），已删除重下",
    "%s is missing from the package": "压缩包里找不到 %s",
    "downloading %s": "正在下载 %s",
    "picking the fastest mirror": "正在测速，选最快的源…",
    "spine version converter not found at %s": "找不到 Spine 版本转换器：%s",
    "spine version upgrade failed (exit %s): %s": "Spine 版本升级失败（退出码 %s）：%s",

    # ---- 基线层（2026-11-13）----
    "baseline %s <- %s": "已存基线 %s -> %s",
    "baseline copy failed for %s, retry on next write: %s": "基线复制失败：%s，下次写入会重试（%s）",
    "baseline manifest not saved for %s: %s": "基线清单没写进去：%s（%s）",
    "over-frame draft not saved for %s: %s": "超框草稿没存进去：%s（%s）",
    "over-frame draft snapshot failed for %s: %s": "超框草稿快照失败：%s（%s）",
    "Ef%s is still used by another card, kept": "Ef%s 还被别的卡用着，保留",
    "retired %s old effect(s) for %s": "已回收 %s 个旧特效（卡 %s）",
    "old effect cleanup failed for %s: %s": "旧特效回收失败：%s（%s）",

    # ---- 普通 512×512 / 灵摆 512×1024 卡图 ----
    "pick an image first": "请先选择一张图片",
    "this card already has normal card art from this tool; restore it first":
        "这张卡已经挂着本工具写的普通卡图，请先「复原」。",
    "this card is registered as over-frame card art; use the over-frame page":
        "这张卡当前是超框卡图，请到「超框卡图」页处理。",
    "this card is not a standard 512x512 illustration (%sx%s)":
        "这张卡不是普通 512×512 卡图（%s×%s）。",
    "this card is not a standard %sx%s illustration (%sx%s)":
        "这张卡不是标准的 %s×%s 卡图（实际 %s×%s）。",
    "card %s is not a standard %sx%s illustration (%sx%s)":
        "卡 %s 不是标准的 %s×%s 卡图（实际 %s×%s）。",
    "card %s already has normal card art from this tool. Restore it first.":
        "卡 %s 已经挂着本工具写的普通卡图，请先「复原」。",
    "card %s is over-frame card art; use the over-frame page instead":
        "卡 %s 当前是超框卡图，请改用「超框卡图」页。",
    "card %s is not a standard 512x512 illustration (%sx%s)":
        "卡 %s 不是普通 512×512 卡图（%s×%s）。",
    "card %s has no normal card art from this tool":
        "卡 %s 没有本工具写的普通卡图。",
    "card %s has normal card art from this tool. Restore it first.":
        "卡 %s 已经挂着本工具写的普通卡图，请先「复原」。",
    "this card art is neither square nor 1:2 (%sx%s)":
        "这张卡的卡图既不是正方形也不是 1:2 竖图（%s×%s）。",
    "card %s art is neither square nor 1:2 (%sx%s)":
        "卡 %s 的卡图既不是正方形也不是 1:2 竖图（%s×%s）。",
    "card art is neither square nor 1:2 (%sx%s)":
        "卡图既不是正方形也不是 1:2 竖图（%s×%s）。",
    "image scale must be greater than 0":
        "图片缩放倍率必须大于 0。",
    "card frame has no transparent art window: %s":
        "卡框里没有找到透明插图区：%s",
    "no compatible card frame for this artwork":
        "这套卡图没有可用的兼容卡框。",
}
