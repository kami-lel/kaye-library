## Unity Coding

- `var` only for a `foreach` local or a long generic right-hand side
- singleton: expose the instance through a static member named exactly `I` (`GamepadManager.I`)
- events: prefer the C# `event` keyword over `UnityEvent` (`public event Action<int> HealthChanged;`)
- member order in a plain class: `[SerializeField]` fields, public API, plain fields, private helpers, constructor last; a `MonoBehaviour` follows [MonoBehaviour](#monobehaviour), a `ScriptableObject` [Scriptable Object](#scriptable-object)
- serialized fields: declare per [Inspector Field](#inspector-field)
- gameplay numbers: keep in data per [Game Tuning](#game-tuning), never as literals
- banners per [Comment Banner](#comment-banner), laid out as the example shows, and none at all in a small or single-purpose file
- name every class, member, and variable per [Unity Naming](#unity-naming), suffixed per [Common Type and Suffix](#common-type-and-suffix) and [Unit Usage](#unit-usage)



#### Input

Read gameplay input through the Input System: `InputAction`s from an Input Actions asset, kept in `Inputs/` per [Assets Management](#assets-management), never a keyboard, mouse, or gamepad directly. Express timing, such as a double-tap, as an interaction (`MultiTap`), never as a hand-rolled key tracker



#### Logging

Log every meaningful state change so a debug session reads as a sequence of events: lifecycle transitions, branch decisions, external calls (network, save/load, scene loads).

Open every message with the owning subsystem or module name, a colon, and a tab.

Warning and error are reserved for a failed guard clause, such as the Inspector Assignment Guard in [MonoBehaviour](#monobehaviour). Every other log is debug level, gated by `Debug.isDebugBuild` and braced even for one statement.

```csharp
private void Awake() {
    if (rb == null) {
        Debug.LogError("Inventory:\tfail to get Component: Rigidbody2D", this);
    }
    if (itemPrefab == null) {
        Debug.LogWarning(
            "Inventory:\tmust assign Inspector Field: Item Prefab", this);
    }
    if (Debug.isDebugBuild) {
        Debug.Log("Inventory:\tready");
    }
}
```





### {description}

Writes, edits & reviews Unity C# logic in house idiom, so code reads consistently & a debug session traces as a sequence of events

### {when_to_use}

Writing or reviewing any Unity C# behaviour, even when user only asks for a feature: game logic, input handling, events, singletons, debug output. Triggers: `Debug.Log`, `InputAction`, singleton, event, "add logging", "read input"

### {[Claude:Skill] Usage}

If needed, invoke `u3d-mb`, `u3d-so`, `u3d-if`, `u3d-game-tuning`, `coder-comment-banner-in-code-comment`, `u3d-naming`, `u3d-common-type-and-suffix`, or `u3d-assets-management` skills via `Skill` tool.

### {[Grok:skill] Usage}

If needed, read the `SKILL.md` of `u3d-mb`, `u3d-so`, `u3d-if`, `u3d-game-tuning`, `coder-comment-banner-in-code-comment`, `u3d-naming`, `u3d-common-type-and-suffix`, or `u3d-assets-management` skills with `read_file`, and follow it.

### {[Hermes:skill_view] Usage}

If needed, load `u3d-mb`, `u3d-so`, `u3d-if`, `u3d-game-tuning`, `coder-comment-banner-in-code-comment`, `u3d-naming`, `u3d-common-type-and-suffix`, or `u3d-assets-management` skills with `skill_view` tool.













### Inspector Field

Applies to every serialized field of a [MonoBehaviour](#monobehaviour) or [Scriptable Object](#scriptable-object), each named per [Unity Naming](#unity-naming).

- declare as `[SerializeField] private`, never a public field
- prefer `[Tooltip]` on each field, worded in briefness style, ending with its unit per [Unit Usage](#unit-usage)
- prefer `[Header]` dividing fields into groups
- put a simple numeric bound in `[Min]` or `[Range]`; `OnValidate` only for a rule they cannot state
- add `[RequireComponent]` on a class that reads a sibling component
- add `[FormerlySerializedAs]` on a renamed field, keeping its saved values

```csharp
[RequireComponent(typeof(Rigidbody2D))]
public class CharacterMotor: MonoBehaviour {
    [Header("Movement")]
    [SerializeField]
    [Tooltip("top speed; u/s")]
    [Min(0f)]
    private float maxSpeedUPerS = 5f;

    [SerializeField]
    [FormerlySerializedAs("jumpPower")]
    [Tooltip("launch speed of a jump; u/s")]
    private float jumpSpeedUPerS = 8f;
}
```



#### {description}

Declares Unity Inspector fields so designers read, tune & rename them without breaking saved values

#### {when_to_use}

Adding, renaming, or reviewing any value exposed in the Inspector, even when user only says "expose this" or "make it tweakable". Triggers: `[SerializeField]`, Inspector, public field, "show in editor", tooltip

#### {[Claude:Skill] Usage}

If needed, invoke `u3d-mb`, `u3d-so`, or `u3d-naming` skills via `Skill` tool.

#### {[Grok:skill] Usage}

If needed, read the `SKILL.md` of `u3d-mb`, `u3d-so`, or `u3d-naming` skills with `read_file`, and follow it.

#### {[Hermes:skill_view] Usage}

If needed, load `u3d-mb`, `u3d-so`, or `u3d-naming` skills with `skill_view` tool.













### MonoBehaviour

Section order, formatting, and accessors follow the example exactly.

Name the class and its members per [Unity Naming](#unity-naming), its role suffix per [Common Type and Suffix](#common-type-and-suffix); declare fields per [Inspector Field](#inspector-field); toggle a short-lived object per [Owner-Driven Activation](#owner-driven-activation).

Inspector Assignment Guard:

- guard **every** `[SerializeField] private` field carrying no declaration default (`private string label = "default";` needs none)
- **one block, at the top** of `Awake()`, under exactly one `// Inspector Assignment Guard` line, never scattered, never repeated
- word each failed guard per [Logging](#logging)

```csharp
public class PlayerController: MonoBehaviour {
    // Public Members  #########################################################
    public GameState currentState;

    // Public Methods  #########################################################
    public static PlayerController FindInScene() { ... }

    // Inspector Fields  #######################################################
    ~~~

    // MonoBehaviour Lifecycle  ################################################
    private void Awake() {
        // Inspector Assignment Guard  -----------------------------------------
        if (nextSceneName == null) {
            Debug.LogWarning(
                "MinigameRacing:\tmust assign Inspector Field: nextSceneName",
                this);
        }
        ...  // other guards, then other code
    }
    private void Start() { ... }

    // Event Handlers  #########################################################
    private void OnSceneLoaded(Scene scene, LoadSceneMode mode) { ... }

    // constants  ##############################################################
    private const string LOAD_TRIGGER_TAG = "LoadNextSceneTrigger";

    // private members  ########################################################
    private float startVelocityX;

    // cached references  ------------------------------------------------------
    private Rigidbody2D body;

    // private methods  ########################################################
    private void PlayIntroSequence() { ... }
}
```



#### {description}

Structures Unity `MonoBehaviour` scripts in one fixed layout, so every component reads alike & missing Inspector assignments surface at startup

#### {when_to_use}

Any Unity script attached to a GameObject, the default shape of most gameplay code, even when user never names `MonoBehaviour`: player, enemy, trigger zone, camera rig, UI behaviour. Triggers: `MonoBehaviour`, `Awake`, `Update`, `OnTriggerEnter`, `GetComponent`, "add a component"

#### {[Claude:Skill] Usage}

If needed, invoke `u3d-naming`, `u3d-common-type-and-suffix`, `u3d-if`, `u3d-owner-driven-activation`, or `u3d-coding` skills via `Skill` tool.

#### {[Grok:skill] Usage}

If needed, read the `SKILL.md` of `u3d-naming`, `u3d-common-type-and-suffix`, `u3d-if`, `u3d-owner-driven-activation`, or `u3d-coding` skills with `read_file`, and follow it.

#### {[Hermes:skill_view] Usage}

If needed, load `u3d-naming`, `u3d-common-type-and-suffix`, `u3d-if`, `u3d-owner-driven-activation`, or `u3d-coding` skills with `skill_view` tool.













### Scriptable Object

Section order, formatting, and accessors follow the example exactly.

Name the class per [Unity Naming](#unity-naming), its role suffix per [Common Type and Suffix](#common-type-and-suffix); declare fields per [Inspector Field](#inspector-field); decide which values it holds per [Game Tuning](#game-tuning).

Menu Path:

- one `[CreateAssetMenu]` per class, `menuName` always `"Scriptable Objects/<ClassName>"`

Data Access:

- every serialized field is `private`, exposed through a read-only `=>` getter under Public Members, documented with `<returns>`
- no public mutable field and no setter: asset data is read-only at runtime, since an edit made in Play mode would persist in the asset

Editor Validation:

- `OnValidate` sits last under an `// Editor Validation` banner, keeping a rule an attribute cannot state (a cross-field bound)
- no `Awake` and no Inspector Assignment Guard: a Config's fields all carry declaration defaults

```csharp
[CreateAssetMenu(menuName = "Scriptable Objects/PlayerBalanceConfig")]
public class PlayerBalanceConfig: ScriptableObject {
    // Public Members  #########################################################
    /// <returns>slowest allowed speed; u/s</returns>
    public float MinSpeedUPerS => minSpeedUPerS;
    /// <returns>top speed; u/s</returns>
    public float MaxSpeedUPerS => maxSpeedUPerS;

    // Inspector Fields  #######################################################
    ~~~

    // Editor Validation  ######################################################
    private void OnValidate() {
        maxSpeedUPerS = Mathf.Max(minSpeedUPerS, maxSpeedUPerS);
    }
}
```



#### {description}

Structures Unity `ScriptableObject` classes in one fixed layout, keeping asset data read-only & valid at runtime

#### {when_to_use}

Any designer-editable data living outside a scene, even when user only says "config", "settings", "database", "shared data": level config, item stats, event channel. Triggers: `ScriptableObject`, `CreateAssetMenu`, `.asset`, data container

#### {[Claude:Skill] Usage}

If needed, invoke `u3d-naming`, `u3d-common-type-and-suffix`, `u3d-if`, or `u3d-game-tuning` skills via `Skill` tool.

#### {[Grok:skill] Usage}

If needed, read the `SKILL.md` of `u3d-naming`, `u3d-common-type-and-suffix`, `u3d-if`, or `u3d-game-tuning` skills with `read_file`, and follow it.

#### {[Hermes:skill_view] Usage}

If needed, load `u3d-naming`, `u3d-common-type-and-suffix`, `u3d-if`, or `u3d-game-tuning` skills with `skill_view` tool.
