## Assets Management

Everything authored lives under one underscore-prefixed root named for the game, `Assets/_MyGame/`, sorting above Unity's own and vendor folders. Paths below are relative to it, and that prefix repeats on any folder that should lead its listing.

A file's path reads in up to 3 levels under the root, so any file is found without search:

- Asset Type: what the file is (`Scripts/`, `Prefabs/`), always present
- Asset Domain: which area of the game it serves (`Mobs/`, `World/`), optional
- Asset Module: which scene or subsystem owns it (`Spider/`, `MinigameRacing/`), the same name in every asset type

```
Assets/_MyGame/Scripts/Mobs/Spider/SpiderController.cs
Assets/_MyGame/Prefabs/Mobs/Spider/Spider.prefab
Assets/_MyGame/Textures/MinigameRacing/StartFlag.png
```

Name every asset file, folder, and GameObject per [Unity Naming](#unity-naming).





#### Asset Types

One level under the root:

- `Scripts/`: C#
- `Audio/`: music and effects, split into its own domains, per the audio-only domains below
- `Sprites/`, `Textures/`: 2D art, where split: `Sprites/` gameplay-facing, `Textures/` the rest
- `Animations/`: `.anim` clips, `.controller` graphs
- `Prefabs/`: prefabs, made per [Prefab Usage](#prefab-usage)
- `Scenes/`: `.unity` files, optionally nested by area (`Scenes/Minigames/`)
- `Materials/`, `Tilemaps/`: 2D and tilemap work
- `Meshes/`: 3D model and `.mesh` assets
- `Plugins/`
- `Settings/`: project-level `.asset` files
- `Localizations/`: locale and string-table assets
- `Shaders/`: `.shader`, `.shadergraph`, `.hlsl` files
- `Fonts/`: font files and their `.asset` font settings
- `Inputs/`: `.inputactions` assets
- `VFXs/`: particle systems and Visual Effect Graph assets
- `Timelines/`: `.playable` Timeline assets





#### Asset Domains

A domain folder sits between an asset type and its modules, gathering the modules of one kind (`Scripts/Mobs/Spider/`). Use one once an asset type holds several modules of that kind; leave a small asset type flat.

- reuse the same domain name in every asset type holding its assets, like a module name
- spell it out in [Pascal Case](#letter-case-pascal-case), never abbreviate
- plural for a domain holding many (`Mobs`, `Items`, `Cameras`), singular for a one-of-a-kind (`Player`, `World`, `UI`)
- place a module by what it does in play, so a thrown coconut goes under `Combat` or `Items`, not both
- add a domain only when it names one clear responsibility, decidable at a glance

Common domains:

- `Mobs/`: hostile creatures the player fights or avoids
- `World/`: the playable space and its scenery, from terrain and props to level logic
- `Cameras/`: camera rigs and their behaviours
- `Items/`: collectibles and carried things
- `Player/`: the player character
- `UI/`: screens, panels, and HUD
- `Combat/`: damage, health, and hit logic shared by everything that fights
- `Interactables/`: things the player activates, such as doors, levers, and chests

Audio-only domains, valid under `Audio/` alone and never elsewhere:

- `BGMs/`: background music tracks, module subfolders (eg `Audio/BGMs/Lv1/`)
- `SFXs/`: sound effects, module subfolders, or effect-family subfolders for effects spanning every module (eg `Audio/SFXs/PlayerHit/`)





#### Asset Modules

One short [Pascal Case](#letter-case-pascal-case) name per scene/subsystem, reused identically in every asset type holding its assets: the module name is the constant, the asset type changes around it. Spell it out, never abbreviate. Where modules form a family, the family word leads so the family sorts together:

- Family Member: `MinigameRacing`, `MinigameHiking`, `MinigameHideNSeek`
- Level: `Lv1`, `Lv2`, numbered rather than named
- Screen: `StartScreen`, `PauseScreen`, `SettingsScreen`, every full-screen interface taking the word `Screen`
- Standalone Module: `SaveSystem`, `Inventory`, sharing a name with nothing else
- `_Shared/`: the module slot taken by whatever no single module owns, sorting first on its underscore prefix





### {description}

Places Unity assets & folders across `Assets/`, so any file is found by asset type, domain & module without search

### {when_to_use}

Creating, moving, importing any Unity asset, even when user never mentions folder: new script file, scene, prefab, audio clip, texture, animation. Triggers: "where does this go", folder layout, project structure, `Assets/`, import, organize

### {[Claude:Skill] Usage}

If needed, invoke `u3d-naming`, `u3d-pfb`, or `style-letter-case-pascal-case` skills via `Skill` tool.

### {[Grok:skill] Usage}

If needed, read the `SKILL.md` of `u3d-naming`, `u3d-pfb`, or `style-letter-case-pascal-case` skills with `read_file`, and follow it.

### {[Hermes:skill_view] Usage}

If needed, load `u3d-naming`, `u3d-pfb`, or `style-letter-case-pascal-case` skills with `skill_view` tool.



































## Prefab Usage

Reach for prefabs extensively: turn an object into a prefab as soon as a reason below holds, progressively as the project grows, rather than waiting for a cleanup pass. Store each under `Prefabs/` per [Assets Management](#assets-management).

Make a prefab when:

- 2 or more objects are copies or variants of each other
- the object could be reused elsewhere, such as in another scene, even if it is used once today

Prefer the base and variant pattern for a family of near-identical objects:

- base prefab: holds everything the family shares, named with a leading `_`, the subject, and `Base` (`_PopupBase.prefab`)
- variant prefab: a Prefab Variant of the base, overriding only what differs, named per [Underscore Usage](#underscore-usage) (`Popup_Confirm.prefab`)
- put a change shared by the whole family in the base, so every variant follows it
- a scene holds instances of the prefab, never a hand-made copy of one





### {description}

Turns Unity scene objects into prefabs & variant families early, so one edit updates every copy

### {when_to_use}

Building, duplicating, or reviewing scene objects, even when user never says "prefab": copy-pasted GameObjects, a 2nd enemy type, reusable popup, near-identical variants. Triggers: prefab, Prefab Variant, duplicate, reuse, "same as that one but"

### {[Claude:Skill] Usage}

If needed, invoke `u3d-assets-management` or `u3d-naming` skills via `Skill` tool.

### {[Grok:skill] Usage}

If needed, read the `SKILL.md` of `u3d-assets-management` or `u3d-naming` skills with `read_file`, and follow it.

### {[Hermes:skill_view] Usage}

If needed, load `u3d-assets-management` or `u3d-naming` skills with `skill_view` tool.


































## Owner-Driven Activation

Save a GameObject inactive when it lives for only a stretch of the run; let an owner, such as a Screen, Coordinator, or Pool per [Common Type and Suffix](#common-type-and-suffix), call `SetActive`, with no `Update` flag guards

Apply to:

- UI: pause screen, game over screen, settings panel, tutorial overlay, popup, toast, tooltip
- spawned or pooled: enemy, projectile, pickup, hit flash, particle effect, decal
- scripted: cutscene prop, event actor, boss arena gate, tutorial arrow
- mode-specific: alternate camera, debug panel, editor-only stand-in
- streamed: level section loaded in and out by distance or progress

Don't apply to:

- manager, singleton, event hub, listener
- camera follow, input reader, audio mixer
- the owner itself

Rules:

- hold each target in a `[SerializeField]` reference on the owner, declared per [Inspector Field](#inspector-field), never find it by search
- subscribe and reset in `OnEnable`, unsubscribe in `OnDisable`
- give each target one entry point (`Show`, `Hide`), and call only that from the owner
- assign each toggled group exactly one owner
- rest each object in its original active state: a screen is saved inactive and switched on by its owner, a manager is saved active and stays so
- toggle component `enabled`, a child visual, or `CanvasGroup` instead when the object must stay findable or listening
- play a hide state before `SetActive(false)` when the object needs an exit animation





### {description}

Controls Unity GameObjects living only part of a run through one owner, so showing, hiding & spawning stay predictable & cost nothing while idle

### {when_to_use}

Showing, hiding, spawning, or enabling objects mid-run, even when user only says "open the menu" or "turn it on": pause screen, popup, toast, pooled enemy, cutscene prop. Triggers: `SetActive`, show/hide, enable/disable, toggle, "appear when"

### {[Claude:Skill] Usage}

If needed, invoke `u3d-common-type-and-suffix` or `u3d-if` skills via `Skill` tool.

### {[Grok:skill] Usage}

If needed, read the `SKILL.md` of `u3d-common-type-and-suffix` or `u3d-if` skills with `read_file`, and follow it.

### {[Hermes:skill_view] Usage}

If needed, load `u3d-common-type-and-suffix` or `u3d-if` skills with `skill_view` tool.

























## Game Tuning

Prefer tunable gameplay numbers in data over code (speed, damage, cooldown, spawn rate, ramp): a designer can then adjust them in the Inspector, even in Play mode, without a recompile. A structural constant (a tag, a layer, an array size) is not tuning, and a `const` suits it.

Tuning leans on three objects, each per its [Common Type and Suffix](#common-type-and-suffix) role, each class shaped per [Scriptable Object](#scriptable-object):

- Config: SO holding the tuning values of one concern, the core structure of tuning (`PlayerBalanceConfig`)
- Definition: SO holding what one thing is, its identity and own stats, one asset per thing (`WeaponDefinition`)
- Preset: bundle of named values applied to a Config in one step, eg a difficulty tier (`DifficultyPreset`)

Config vs Definition: a Config answers how a system behaves, a Definition answers what a thing is. A value shared by every instance of a system tends to suit a Config; a value that differs per thing tends to suit its Definition.

Config leanings:

- one Config per concern, with balance split into a few assets (player, world, enemy) rather than one asset for everything or one asset per field
- a reader holds a `[SerializeField]` for the one Config it needs, rather than a hub asset reaching every concern
- treat a Config as read-only at runtime: a reader can copy a value into its own state before changing it, since an edit made in Play mode would persist in the asset
- expose each private serialized field as a read-only `=>` getter
- clamp in `OnValidate` under an `// Editor Validation` banner, so an out-of-range value does not reach play
- let one reader own the meaning of each value; a second reader of the same value can ask the Config instead of keeping its own copy
- let a Preset overwrite Config values through its single apply entry point rather than from scattered code





#### Tuning with AnimationCurve

Reach for an `AnimationCurve` extensively when a value depends on another value, in place of a formula or a table of constants: difficulty ramping, falloff by distance, damage by charge, speed by health fraction, reward by streak. The designer draws the curve, so its shape can change without code.

Common x axes:

- elapsed time of a run or an encounter
- difficulty level or wave number
- normalized progress, 0~1
- distance, health fraction, stack count

Preferences:

- name the field `<Value>Curve` and state both axes with units per [Unit Usage](#unit-usage) in its `[Tooltip]`, x first (`x: ramp progress 0~1; y: spawn interval; s`)
- normalize x to 0~1 when its range varies, and keep the range in a separate Config field (a ramp duration), so one curve serves any length
- hide `Evaluate` behind a Config method that clamps x (`GetIntervalS(elapsedS)`), so a reader need not touch the curve
- give a curve a non-empty initializer (`AnimationCurve.Linear`), since an unset curve evaluates to 0 and silently zeroes the value
- let the y axis be a multiplier on a base value when one curve shapes several values, and absolute when it shapes one
- a plain float still suits a value that depends on nothing

```csharp
[CreateAssetMenu(menuName = "Scriptable Objects/SpawnBalanceConfig")]
public class SpawnBalanceConfig: ScriptableObject {
    // Public Members  #########################################################
    public float GetIntervalS(float elapsedS) =>
        intervalCurve.Evaluate(Mathf.Clamp01(elapsedS / rampDurationS));

    // Inspector Fields  #######################################################
    ~~~
}
```





### {description}

Moves Unity gameplay numbers out of code into designer-editable data, so balance changes need no recompile

### {when_to_use}

Any tunable gameplay value, even unasked: speed, damage, cooldown, spawn rate, difficulty ramp, hard-coded magic number. Triggers: balance, tuning, difficulty, curve, "let the designer tweak", magic number

### {[Claude:Skill] Usage}

If needed, invoke `u3d-common-type-and-suffix`, `u3d-so`, or `u3d-naming` skills via `Skill` tool.

### {[Grok:skill] Usage}

If needed, read the `SKILL.md` of `u3d-common-type-and-suffix`, `u3d-so`, or `u3d-naming` skills with `read_file`, and follow it.

### {[Hermes:skill_view] Usage}

If needed, load `u3d-common-type-and-suffix`, `u3d-so`, or `u3d-naming` skills with `skill_view` tool.
