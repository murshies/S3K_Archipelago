AP_ITEM_CODES = {
    "chaos_emerald",
    "master_emerald",
    "master_emerald_shard",
    "progressive_super_state_sonic",
    "progressive_super_state_tails",
    "progressive_super_state_knuckles",
    "char_sonic",
    "char_tails",
    "char_knuckles",
    "angel_island_zone",
    "hydrocity_zone",
    "marble_garden_zone",
    "carnival_night_zone",
    "ice_cap_zone",
    "launch_base_zone",
    "mushroom_hill_zone",
    "flying_battery_zone",
    "sandopolis_zone",
    "lava_reef_zone",
    "hidden_palace_zone",
    "sky_sanctuary_zone",
    "death_egg_zone",
    "doomsday_zone",
    "special_stage_1",
    "special_stage_2",
    "special_stage_3",
    "special_stage_4",
    "special_stage_5",
    "special_stage_6",
    "special_stage_7",
    "special_stage_8",
    "special_stage_9",
    "special_stage_10",
    "special_stage_11",
    "special_stage_12",
    "special_stage_13",
    "special_stage_14",
    "angel_island_zone_sonic",
    "hydrocity_zone_sonic",
    "marble_garden_zone_sonic",
    "carnival_night_zone_sonic",
    "ice_cap_zone_sonic",
    "launch_base_zone_sonic",
    "mushroom_hill_zone_sonic",
    "flying_battery_zone_sonic",
    "sandopolis_zone_sonic",
    "lava_reef_zone_sonic",
    "hidden_palace_zone_sonic",
    "sky_sanctuary_zone_sonic",
    "death_egg_zone_sonic",
    "doomsday_zone_sonic",
    "special_stage_1_sonic",
    "special_stage_2_sonic",
    "special_stage_3_sonic",
    "special_stage_4_sonic",
    "special_stage_5_sonic",
    "special_stage_6_sonic",
    "special_stage_7_sonic",
    "special_stage_8_sonic",
    "special_stage_9_sonic",
    "special_stage_10_sonic",
    "special_stage_11_sonic",
    "special_stage_12_sonic",
    "special_stage_13_sonic",
    "special_stage_14_sonic",
    "angel_island_zone_tails",
    "hydrocity_zone_tails",
    "marble_garden_zone_tails",
    "carnival_night_zone_tails",
    "ice_cap_zone_tails",
    "launch_base_zone_tails",
    "mushroom_hill_zone_tails",
    "flying_battery_zone_tails",
    "sandopolis_zone_tails",
    "lava_reef_zone_tails",
    "hidden_palace_zone_tails",
    "sky_sanctuary_zone_tails",
    "death_egg_zone_tails",
    "special_stage_1_tails",
    "special_stage_2_tails",
    "special_stage_3_tails",
    "special_stage_4_tails",
    "special_stage_5_tails",
    "special_stage_6_tails",
    "special_stage_7_tails",
    "special_stage_8_tails",
    "special_stage_9_tails",
    "special_stage_10_tails",
    "special_stage_11_tails",
    "special_stage_12_tails",
    "special_stage_13_tails",
    "special_stage_14_tails",
    "angel_island_zone_knuckles",
    "hydrocity_zone_knuckles",
    "marble_garden_zone_knuckles",
    "carnival_night_zone_knuckles",
    "ice_cap_zone_knuckles",
    "launch_base_zone_knuckles",
    "mushroom_hill_zone_knuckles",
    "flying_battery_zone_knuckles",
    "sandopolis_zone_knuckles",
    "lava_reef_zone_knuckles",
    "hidden_palace_zone_knuckles",
    "knuckles_sky_sanctuary_zone_knuckles",
    "special_stage_1_knuckles",
    "special_stage_2_knuckles",
    "special_stage_3_knuckles",
    "special_stage_4_knuckles",
    "special_stage_5_knuckles",
    "special_stage_6_knuckles",
    "special_stage_7_knuckles",
    "special_stage_8_knuckles",
    "special_stage_9_knuckles",
    "special_stage_10_knuckles",
    "special_stage_11_knuckles",
    "special_stage_12_knuckles",
    "special_stage_13_knuckles",
    "special_stage_14_knuckles",
}

-- If any of the keys in this map are received, mark all of the values in the
-- associated list as active.
ITEM_CODE_PROPAGATION = {
    ["angel_island_zone"] = {"angel_island_zone_sonic", "angel_island_zone_tails", "angel_island_zone_knuckles"},
    ["hydrocity_zone"] = {"hydrocity_zone_sonic", "hydrocity_zone_tails", "hydrocity_zone_knuckles"},
    ["marble_garden_zone"] = {"marble_garden_zone_sonic", "marble_garden_zone_tails", "marble_garden_zone_knuckles"},
    ["carnival_night_zone"] = {"carnival_night_zone_sonic", "carnival_night_zone_tails", "carnival_night_zone_knuckles"},
    ["ice_cap_zone"] = {"ice_cap_zone_sonic", "ice_cap_zone_tails", "ice_cap_zone_knuckles"},
    ["launch_base_zone"] = {"launch_base_zone_sonic", "launch_base_zone_tails", "launch_base_zone_knuckles"},
    ["mushroom_hill_zone"] = {"mushroom_hill_zone_sonic", "mushroom_hill_zone_tails", "mushroom_hill_zone_knuckles"},
    ["flying_battery_zone"] = {"flying_battery_zone_sonic", "flying_battery_zone_tails", "flying_battery_zone_knuckles"},
    ["sandopolis_zone"] = {"sandopolis_zone_sonic", "sandopolis_zone_tails", "sandopolis_zone_knuckles"},
    ["lava_reef_zone"] = {"lava_reef_zone_sonic", "lava_reef_zone_tails", "lava_reef_zone_knuckles"},
    ["hidden_palace_zone"] = {"hidden_palace_zone_sonic", "hidden_palace_zone_tails", "hidden_palace_zone_knuckles"},
    ["sky_sanctuary_zone"] = {"sky_sanctuary_zone_sonic", "sky_sanctuary_zone_tails"},
    ["death_egg_zone"] = {"death_egg_zone_sonic", "death_egg_zone_tails"},
    ["doomsday_zone"] = {"doomsday_zone_sonic"},
    ["knuckles_sky_sanctuary_zone"] = {"knuckles_sky_sanctuary_zone_knuckles"},
    ["special_stage_1"] = {"special_stage_1_sonic", "special_stage_1_tails", "special_stage_1_knuckles"},
    ["special_stage_2"] = {"special_stage_2_sonic", "special_stage_2_tails", "special_stage_2_knuckles"},
    ["special_stage_3"] = {"special_stage_3_sonic", "special_stage_3_tails", "special_stage_3_knuckles"},
    ["special_stage_4"] = {"special_stage_4_sonic", "special_stage_4_tails", "special_stage_4_knuckles"},
    ["special_stage_5"] = {"special_stage_5_sonic", "special_stage_5_tails", "special_stage_5_knuckles"},
    ["special_stage_6"] = {"special_stage_6_sonic", "special_stage_6_tails", "special_stage_6_knuckles"},
    ["special_stage_7"] = {"special_stage_7_sonic", "special_stage_7_tails", "special_stage_7_knuckles"},
    ["special_stage_8"] = {"special_stage_8_sonic", "special_stage_8_tails", "special_stage_8_knuckles"},
    ["special_stage_9"] = {"special_stage_9_sonic", "special_stage_9_tails", "special_stage_9_knuckles"},
    ["special_stage_10"] = {"special_stage_10_sonic", "special_stage_10_tails", "special_stage_10_knuckles"},
    ["special_stage_11"] = {"special_stage_11_sonic", "special_stage_11_tails", "special_stage_11_knuckles"},
    ["special_stage_12"] = {"special_stage_12_sonic", "special_stage_12_tails", "special_stage_12_knuckles"},
    ["special_stage_13"] = {"special_stage_13_sonic", "special_stage_13_tails", "special_stage_13_knuckles"},
    ["special_stage_14"] = {"special_stage_14_sonic", "special_stage_14_tails", "special_stage_14_knuckles"},

    ["char_sonic"] = {
        "angel_island_zone_sonic",
        "hydrocity_zone_sonic",
        "marble_garden_zone_sonic",
        "carnival_night_zone_sonic",
        "ice_cap_zone_sonic",
        "launch_base_zone_sonic",
        "mushroom_hill_zone_sonic",
        "flying_battery_zone_sonic",
        "sandopolis_zone_sonic",
        "lava_reef_zone_sonic",
        "hidden_palace_zone_sonic",
        "sky_sanctuary_zone_sonic",
        "death_egg_zone_sonic",
        "doomsday_zone_sonic",
        "special_stage_1_sonic",
        "special_stage_2_sonic",
        "special_stage_3_sonic",
        "special_stage_4_sonic",
        "special_stage_5_sonic",
        "special_stage_6_sonic",
        "special_stage_7_sonic",
        "special_stage_8_sonic",
        "special_stage_9_sonic",
        "special_stage_10_sonic",
        "special_stage_11_sonic",
        "special_stage_12_sonic",
        "special_stage_13_sonic",
        "special_stage_14_sonic",
    },
    ["char_tails"] = {
        "angel_island_zone_tails",
        "hydrocity_zone_tails",
        "marble_garden_zone_tails",
        "carnival_night_zone_tails",
        "ice_cap_zone_tails",
        "launch_base_zone_tails",
        "mushroom_hill_zone_tails",
        "flying_battery_zone_tails",
        "sandopolis_zone_tails",
        "lava_reef_zone_tails",
        "hidden_palace_zone_tails",
        "sky_sanctuary_zone_tails",
        "death_egg_zone_tails",
        "special_stage_1_tails",
        "special_stage_2_tails",
        "special_stage_3_tails",
        "special_stage_4_tails",
        "special_stage_5_tails",
        "special_stage_6_tails",
        "special_stage_7_tails",
        "special_stage_8_tails",
        "special_stage_9_tails",
        "special_stage_10_tails",
        "special_stage_11_tails",
        "special_stage_12_tails",
        "special_stage_13_tails",
        "special_stage_14_tails",
    },
    ["char_knuckles"] = {
        "angel_island_zone_knuckles",
        "hydrocity_zone_knuckles",
        "marble_garden_zone_knuckles",
        "carnival_night_zone_knuckles",
        "ice_cap_zone_knuckles",
        "launch_base_zone_knuckles",
        "mushroom_hill_zone_knuckles",
        "flying_battery_zone_knuckles",
        "sandopolis_zone_knuckles",
        "lava_reef_zone_knuckles",
        "hidden_palace_zone_knuckles",
        "knuckles_sky_sanctuary_zone_knuckles",
        "special_stage_1_knuckles",
        "special_stage_2_knuckles",
        "special_stage_3_knuckles",
        "special_stage_4_knuckles",
        "special_stage_5_knuckles",
        "special_stage_6_knuckles",
        "special_stage_7_knuckles",
        "special_stage_8_knuckles",
        "special_stage_9_knuckles",
        "special_stage_10_knuckles",
        "special_stage_11_knuckles",
        "special_stage_12_knuckles",
        "special_stage_13_knuckles",
        "special_stage_14_knuckles",
    },
}

-- Index of the last received item that was applied
local current_index = -1

-- The number of big ring locations that have been checked by the player
local big_rings_checked = 0

-- Every tracker item code that Archipelago items map to
local AP_CODES = {}
for _, code in pairs(AP_ITEM_CODES) do
    AP_CODES[code] = true
end

local function reset_item(code)
    local item = Tracker:FindObjectForCode(code)
    if item == nil then
        return
    end
    if item.Type == "toggle" then
        item.Active = false
    elseif item.Type == "consumable" then
        item.AcquiredCount = 0
    end
end

local function set_stage(code, value)
    local item = Tracker:FindObjectForCode(code)
    if item ~= nil and type(value) == "number" then
        item.CurrentStage = value
    end
end

local function apply_slot_data(slot_data)
    set_stage("setting_zone_unlocks_all", slot_data.zone_unlocks)
    set_stage("setting_big_rings_goal_none", slot_data.big_rings_goal)
    set_stage("setting_chaos_emeralds_goal_none", slot_data.chaos_emeralds_goal)
    set_stage("setting_super_emeralds_goal_none", slot_data.super_emeralds_goal)
    if type(slot_data.big_rings_to_check) == "number" then
        Tracker:FindObjectForCode("setting_big_rings_to_check").AcquiredCount = slot_data.big_rings_to_check
    end
    if type(slot_data.logic_difficulty) == "number" then
        Tracker:FindObjectForCode("setting_hard_logic").Active = slot_data.logic_difficulty == 1
    end
    for zone, items in pairs(ZONE_TO_ZONECHAR_ITEMS) do
        if slot_data.zone_unlocks == ZONE_UNLOCKS_ALL_UNLOCKED then
            for _, loc in ipairs(items) do
                Tracker:FindObjectForCode(loc).Active = can_enter_zone(zone)
            end
        end
    end
end

local function set_checked(location_id)
    local loc = LOCATIONS_BY_ID[location_id]
    if loc == nil then
        return
    end
    local section = Tracker:FindObjectForCode(loc.section)
    if section ~= nil and section.AvailableChestCount ~= 0 then
        section.AvailableChestCount = 0
        if loc.type == "big_ring" then
            big_rings_checked = big_rings_checked + 1
            local item = Tracker:FindObjectForCode("big_rings_checked")
            item.AcquiredCount = big_rings_checked
        end
    end
end

local function on_clear(slot_data)
    current_index = -1
    big_rings_checked = 0
    local big_rings_item = Tracker:FindObjectForCode("big_rings_checked")
    big_rings_item.AcquiredCount = 0
    Tracker.BulkUpdate = true
    local ok, err = pcall(function()
        for code in pairs(AP_CODES) do
            reset_item(code)
        end
        for _, loc in ipairs(LOCATIONS) do
            local section = Tracker:FindObjectForCode(loc.section)
            if section ~= nil then
                section.AvailableChestCount = section.ChestCount
                section.Highlight = Highlight.None
            end
        end

        -- Only the locations the server knows about are part of this seed
        LOCATIONS_IN_SEED = {}
        for _, id in ipairs(Archipelago.MissingLocations or {}) do
            LOCATIONS_IN_SEED[id] = true
        end
        for _, id in ipairs(Archipelago.CheckedLocations or {}) do
            LOCATIONS_IN_SEED[id] = true
            set_checked(id)
        end

        apply_slot_data(slot_data or {})
    end)
    Tracker.BulkUpdate = false
    if not ok then
        print("S3K: error while resetting tracker: " .. tostring(err))
    end
    mark_location_list_dirty()
end

local function on_item(index, item_id, item_name, player_number)
    if index <= current_index then
        return
    end
    current_index = index
    local code = AP_ITEM_CODES[item_id]
    if code == nil then
        return
    end
    if ITEM_CODE_PROPAGATION[code] ~= nil then
        for _, elt in ipairs(ITEM_CODE_PROPAGATION[code]) do
            local item = Tracker:FindObjectForCode(elt)
            item.Active = true
        end
    end
    local item = Tracker:FindObjectForCode(code)
    if item == nil then
        return
    end
    if item.Type == "toggle" then
        item.Active = true
    elseif item.Type == "consumable" then
        item.AcquiredCount = item.AcquiredCount + item.Increment
    end
end

local function on_location(location_id, location_name)
    set_checked(location_id)
    mark_location_list_dirty()
end

Archipelago:AddClearHandler("s3k_clear", on_clear)
Archipelago:AddItemHandler("s3k_item", on_item)
Archipelago:AddLocationHandler("s3k_location", on_location)
