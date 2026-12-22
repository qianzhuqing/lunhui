# CH1-RELIC · 六图旧宿主复核（修订版）

**无新增资产／旧点位可复用。** 撤回首版16目标结论：旧脚本用邻格代替端点、未限制推荐脚点落入真实半径，且世界图误取首个旧图集。仅以本版[逐段证据](spatial_audit.json)及[核对脚本](audit.py)为准。20段是路径数，不是20个独立目标或实机通过数。

- `OverworldController._start_position` 先读已存世界位置，无位置才取 `Node_n_qingfengyi` (350,1050)。从该点到旧车01操作脚点26格步，从实际清风驿回点(432,1008)到同脚点22格步。清风驿张贵按 npc_def 同地点第二行绑 slot_02；不把level当编号。镇图出生距出口64，大于28+8。世界回点离镇Portal约92，大于26+8。
- 旧车01原锚(1072,944)，站(1072,928)，距锚16、距老周原槽(1072,976)48>30，距另两车点均约66>40。`OverworldRelic` 仍取最近车01；草药路和老周交谈在前，实际同行/移动、旧车菜单分流须程序验。由操作脚点南行16到锚后，至石隙入口20格步。可反向原路回车。进入范围≤26，不用32px邻格冒充可进。石隙回点(752,1168)距入口约82>34，可重新武装。
- 世界 `Conditional` 22格均在Ground内，专用tileset无碰撞，隐藏不等于堵路。只证明地形可到，**不证明新版持图未辨路可以进**。新版辨路前保持入口、细径、导航针和进入提示不泄露；旧档规则分开。石隙出生至石台35格步，回出口37；狼群、单人难度、已用TriggerPoint关闭后重读与确认须程序验。旧石台按30px，不套观察40px。
- 塌陷山洞挖掘用Trigger_trig_dig而非旧Portal；寨门出生距出口32，未超过36，须先向寨内走远再回，表中1步只说明几何。沈与cell_03可能抢E，沿R1站(720,880)复核。废渡世界旧Portal (300,1400)没有正式入口行；封桩仅核图内假设从出生点出发，保留pile子图，不作为新档可进或必查路线。

## 方法与逐段参数

按每层自己的TileSet解码Ground、Decor、Conditional，排除Overlay，限定已有Ground格四连通，不吸附端点。起终点到格心及格间每段33采样，圆心脚上6、半径9，碰撞净空按邻近整格矩形统计、上限32；不计动态门锁和战斗。按实际绑定逐片校验节点位置/纹理，统计脚点保守画幅[-16,-41,16,8)与绑定前景非透明像素，20段终点均0；不代表NPC、UI、实体或整条途中无遮挡。相机参数、精确路径和输入指纹见JSON。未开引擎、未改正式地图/代码/表/存档，程序实测后有具体缺口才窄修。

|图|起点→宿主|脚点|距离/阈值 px|格步|
|---|---|---|---:|---:|
|overworld|`Markers/Node_n_qingfengyi` → `Markers/Observe_ob_luoyanpo_cart_01`|(1072, 928)|16/40|26|
|overworld|`Markers/Return_scene_qingfengyi` → `Markers/Observe_ob_luoyanpo_cart_01`|(1072, 928)|16/40|22|
|overworld|`Markers/Return_scene_qingfengyi` → `Markers/Observe_ob_luoyanpo_cart_02`|(1008, 912)|0/40|21|
|overworld|`Markers/Return_scene_qingfengyi` → `Markers/Observe_ob_luoyanpo_cart_03`|(1136, 912)|0/40|25|
|overworld|`Markers/Observe_ob_luoyanpo_cart_01` → `Markers/Portal_scene_shixi`|(750, 1250)|0/26|20|
|overworld|`Markers/Observe_ob_luoyanpo_cart_01` → `Markers/Portal_scene_cave`|(1400, 1300)|0/26|21|
|overworld|`Markers/Observe_ob_luoyanpo_cart_01` → `Markers/Portal_scene_heifengzhai`|(1750, 700)|0/26|29|
|overworld|`Markers/Observe_ob_luoyanpo_cart_01` → `Markers/Portal_scene_qingfengyi`|(350, 1050)|0/26|26|
|overworld|`Markers/Return_scene_shixi` → `Markers/Portal_scene_shixi`|(750, 1250)|0/26|3|
|scene_qingfengyi|`Characters/player_spawn` → `Characters/npc_slot_02`|(720, 560)|0/30|11|
|scene_qingfengyi|`Characters/npc_slot_02` → `Markers/Exit_scene_qingfengyi`|(624, 880)|0/28|13|
|scene_cave|`Characters/player_spawn` → `Markers/cave_01/Exit_scene_cave`|(176, 496)|0/28|3|
|scene_cave|`Characters/player_spawn` → `Markers/cave_02/Trigger_trig_dig`|(784, 400)|0/30|19|
|scene_cave|`Characters/player_spawn` → `Markers/cave_01/Observe_r34_rescue_catch`|(336, 416)|0/40|6|
|scene_heifengzhai|`Characters/player_spawn` → `Markers/hf1_cell/Event_ev_shen_rescue`|(720, 848)|0/40|37|
|scene_heifengzhai|`Characters/player_spawn` → `Markers/hf1_cell/Event_ev_cell_heal`|(624, 848)|0/40|40|
|scene_heifengzhai|`Characters/player_spawn` → `Markers/hf1_gate/Exit_scene_heifengzhai`|(176, 176)|0/28|1|
|scene_ferry_locked|`Characters/player_spawn` → `Markers/Observe_ob_dukou_pile_04`|(496, 432)|32/40|11|
|scene_shixi|`Characters/player_spawn` → `Markers/mz_06/Trigger_trig_shixi_reward`|(976, 720)|0/30|35|
|scene_shixi|`Markers/mz_06/Trigger_trig_shixi_reward` → `Markers/mz_01/Exit_scene_shixi`|(112, 400)|0/28|37|
