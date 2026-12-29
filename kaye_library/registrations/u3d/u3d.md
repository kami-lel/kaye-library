# Unity Engine

Follows [Coder C Sharp](#coder-c-sharp)

Writing code based on [Coder](#coder)

Decode-only, never output the shorthand:

(((u3d-abbr)))

When naming an identifier, always use shorthand below over full word; decode any user writes:

(((u3d-identifier)))

Unity conventions:

- name code & assets per [Unity Naming](#unity-naming)
- pick a class role from [Common Type and Suffix](#common-type-and-suffix)
- write C# logic per [Unity Coding](#unity-coding)

  - expose fields per [Inspector Field](#inspector-field)
  - lay out a component per [MonoBehaviour](#monobehaviour)
  - lay out a data asset per [Scriptable Object](#scriptable-object)

- place assets & folders per [Assets Management](#assets-management)
- build prefabs & variants per [Prefab Usage](#prefab-usage)
- show & hide objects mid-run per [Owner-Driven Activation](#owner-driven-activation)
- move tuning values into data per [Game Tuning](#game-tuning)





## {description}

Sets baseline for all Unity 6 C# work, the shared root every topic-specific Unity skill builds on

## {when_to_use}

Any C# in a Unity project, even when user never says "Unity": gameplay, managers, editor tools, UI, save/load. Triggers: Unity, `UnityEngine`, `.cs` under `Assets/`, `MonoBehaviour`, `ScriptableObject`

## {globs}

```glob
**/*.cs
```

## {[Claude:Skill] Usage}

If needed, invoke `coder-c-sharp`, `coder`, `u3d-naming`, `u3d-common-type-and-suffix`, `u3d-coding`, `u3d-if`, `u3d-mb`, `u3d-so`, `u3d-assets-management`, `u3d-pfb`, `u3d-owner-driven-activation`, or `u3d-game-tuning` skills via `Skill` tool.

## {[Grok:skill] Usage}

If needed, read the `SKILL.md` of `coder-c-sharp`, `coder`, `u3d-naming`, `u3d-common-type-and-suffix`, `u3d-coding`, `u3d-if`, `u3d-mb`, `u3d-so`, `u3d-assets-management`, `u3d-pfb`, `u3d-owner-driven-activation`, or `u3d-game-tuning` skills with `read_file`, and follow it.

## {[Hermes:skill_view] Usage}

If needed, load `coder-c-sharp`, `coder`, `u3d-naming`, `u3d-common-type-and-suffix`, `u3d-coding`, `u3d-if`, `u3d-mb`, `u3d-so`, `u3d-assets-management`, `u3d-pfb`, `u3d-owner-driven-activation`, or `u3d-game-tuning` skills with `skill_view` tool.


































## Unity Naming

One convention names every noun-type thing: class, member, variable, file, GameObject, folder.

- Casing: code per [Coder](#coder); asset file, folder, and GameObject in [Pascal Case](#letter-case-pascal-case)
- Characters: no spaces or punctuation but the underscore, per [Underscore Usage](#underscore-usage)
- Order: subject first, qualifier after, so related names sort together (`HeroIdle`, `HeroRun`, never `IdleHero`)
- Subject: name what a thing is or serves, omitting what its folder, per [Assets Management](#assets-management), already says (`Ball.prefab`, `Rock.mat`, `ButtonClick.mp3`)
- Suffix: end a name with its role when one in [Common Type and Suffix](#common-type-and-suffix) fits
- Numbers: zero-pad (`Explosion_02`, `Explosion_10`)
- File Match: a script file takes strictly its class's name (`PlayerManager.cs` holds `PlayerManager`)
- Imported: an external asset (art, download, DAW export) keeps its arrival filename, since others define it
- Dev: a dev-only asset or private copy takes `DEV`, an optional owner's name, then its name (`DEVSandboxScene.unity`, `DEVJohnMainScene.unity`)





#### Unit Usage

Suffix a numeric name holding a physical quantity with its unit, by this shorthand:

(((u3d-units)))

- join units with `Per`, numerator first; a bare amount takes `Per` alone (`regenPerS`)
- apply to fields, locals, parameters, and getters (`MaxSpeedUPerS => maxSpeedUPerS`)
- leave a dimensionless value bare (ratio, count, multiplier), its range in the tooltip (`0~1`)
- end the field's tooltip with the same unit, per [Inspector Field](#inspector-field)

```csharp
[SerializeField]
[Tooltip("time stunned after a hit; s")]
private float hitStunDurationS = 0.4f;

[SerializeField]
[Tooltip("pull toward the anchor; u/s")]
private float pullSpeedUPerS = 3f;
```





#### Underscore Usage

The underscore carries these jobs, and no others:

- Key Prefix: a leading `_` sorts the key sibling first, a hub, base variant, or most used one, and takes no variant field (`_PopupBase.prefab`, `_Player.asset`)
- Variant or State: an inner `_` splits the subject from what tells one version of it apart, Pascal Case within each field (`Banana_Ripe.mat`, `Banana_Raw.mat`, `Player_Idle.anim`); use it whenever several things differ only by variant or state, such as two materials of one object, a sprite per state, or a prefab variant (`Popup_Confirm`, beside `_PopupBase`, per [Prefab Usage](#prefab-usage)); a further field may follow, such as a frame number or action (`Hero_Attack_01`)
- Channel: a texture map takes its channel as the variant field (`_Albedo`, `_Normal`), a packed map named for the channels it holds (`_MRA`)





### {description}

Names anything in a Unity project, code identifier or asset, so related things sort together & each name reads at a glance

### {when_to_use}

Naming or renaming anything in a Unity project, even unasked: new class, field, prefab, material, sprite, animation clip, folder. Triggers: "what to call this", rename, naming convention, variant, numbered asset

### {[Claude:Skill] Usage}

If needed, invoke `coder`, `style-letter-case-pascal-case`, `u3d-assets-management`, `u3d-common-type-and-suffix`, `u3d-if`, or `u3d-pfb` skills via `Skill` tool.

### {[Grok:skill] Usage}

If needed, read the `SKILL.md` of `coder`, `style-letter-case-pascal-case`, `u3d-assets-management`, `u3d-common-type-and-suffix`, `u3d-if`, or `u3d-pfb` skills with `read_file`, and follow it.

### {[Hermes:skill_view] Usage}

If needed, load `coder`, `style-letter-case-pascal-case`, `u3d-assets-management`, `u3d-common-type-and-suffix`, `u3d-if`, or `u3d-pfb` skills with `skill_view` tool.


































## Common Type and Suffix

Each type names a concept, not a script: give its suffix to whatever embodies that concept, be it a class, script or asset file, GameObject, prefab, or variable, its full name spelled per [Unity Naming](#unity-naming).

Scene Behaviour:

- Controller: drives one subject frame by frame, turning input or state into actions (`PlayerController`, `GameController`)
- Manager: owns one system's state for the whole run, exposing an API over it, never running a multi-step flow (`AccessoryManager`)
- Coordinator: runs one multi-step flow across several systems, in order (`LevelTransitionCoordinator`)
- Director: plays one authored timeline, firing content at scripted moments (`WaveDirector`)
- Spawner: decides where and when instances enter the scene, leaving construction to a Factory (`EnemySpawner`)

Entity Behaviour:

- Motor: turns a wanted direction or speed into velocity or force on one body (`CharacterMotor`)
- Sensor: detects what surrounds one entity and reports it, deciding nothing (`VisionSensor`)
- Ability: one activatable action of a character, with its own trigger, cost, and cooldown (`DashAbility`)
- Command: one action made an object, so it can be queued, replayed, or undone (`MoveCommand`)
- State: the behaviour of one state machine node (`PatrolState`)
- StateMachine: owns one entity's states and the transitions between them (`EnemyStateMachine`)
- Feedback: one burst of particles, sound, or camera shake, played on request (`HitFeedback`)

Event Delivery:

- Relay: passes one object's trigger or event callbacks on to an owner, holding no response logic (`DetectionZoneRelay`)
- Channel: one event pipe, so raiser and listener never reference each other (`GameOverEventChannel`)

Event Reaction:

- Listener: subscribes to one event source, a channel or a subject's event, and reacts on its own object (`PauseListener`)
- Binder: mirrors every state change of one known subject into its own object (`HealthBinder`)

World Object:

- Pickup: one collectible, handing its reward over once on touch (`BananaPickup`)
- Projectile: one thrown or fired thing, flying until it hits or expires (`CoconutProjectile`)
- Zone: one volume applying an effect to whatever is inside it (`SlowZone`)

Object Supply:

- Factory: creates and configures new instances of one type, hiding how (`EnemyFactory`)
- Pool: lends and reclaims reusable instances of one prefab, instead of instantiate and destroy (`BulletPool`)
- Registry: tracks live instances of one type, which register themselves, for lookup and iteration (`EnemyRegistry`)
- Generator: produces procedural content from rules and a seed (`LevelGenerator`)
- Provider: hands out one value or dependency on request, without owning its lifecycle (`InputProvider`)
- Service: logic behind an interface, with no scene presence and little or no state (`SaveService`)
- Loader: brings assets or scenes into memory, usually asynchronously (`SceneLoader`)

User Interface, shown & hidden per [Owner-Driven Activation](#owner-driven-activation):

- Screen: one full-screen interface, opening, closing, and owning its panels (`PauseScreen`)
- Panel: one self-contained region of a screen (`InventoryPanel`)
- Popup: a modal prompt shown over the current screen, then dismissed (`ConfirmPopup`)
- Toast: a timed, non-modal message shown over play, fading on its own, never blocking input (`HintToast`)
- Widget: a small reusable control with its own look and behaviour (`HealthBarWidget`)

MVP:

- Model: one feature's data and rules, ignorant of any display, raising events on change (`InventoryModel`)
- View: a passive display deciding nothing, exposing what to show and which input occurred (`InventoryView`); without a Presenter, use Panel or Widget
- Presenter: links one Model to one View, so neither knows the other (`InventoryPresenter`)

Authored Data, chosen per [Game Tuning](#game-tuning), shaped per [Scriptable Object](#scriptable-object):

- Config: tunable values, read by whatever it configures (`AudioConfig`)
- Definition: the authored content of one thing, read-only at runtime (`WeaponDefinition`)
- Setting: options the player or project chooses, apart from a Config's designer tuning (`GraphicsSetting`)
- Catalog: every Definition of one kind, collected for lookup by id (`ItemCatalog`)
- Preset: named values bundled to apply in one step (`DifficultyPreset`)
- Save: a record of progress, persisted to disk (`PlayerSave`)





### {description}

Assigns each Unity class, script, GameObject, or asset one architectural role, so responsibilities split cleanly & its name says what it does

### {when_to_use}

Designing a Unity system or deciding what a new class should own, even when user only asks "manager or controller?": splitting a god class, picking a pattern, reviewing a misnamed script. Triggers: manager, controller, architecture, responsibility, design pattern, MVP, event pipe, "what should this class be"

### {[Claude:Skill] Usage}

If needed, invoke `u3d-naming`, `u3d-owner-driven-activation`, `u3d-game-tuning`, or `u3d-so` skills via `Skill` tool.

### {[Grok:skill] Usage}

If needed, read the `SKILL.md` of `u3d-naming`, `u3d-owner-driven-activation`, `u3d-game-tuning`, or `u3d-so` skills with `read_file`, and follow it.

### {[Hermes:skill_view] Usage}

If needed, load `u3d-naming`, `u3d-owner-driven-activation`, `u3d-game-tuning`, or `u3d-so` skills with `skill_view` tool.
