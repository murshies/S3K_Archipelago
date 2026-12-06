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
    "zone_angel_island",
    "zone_hydrocity",
    "zone_marble_garden",
    "zone_carnival_night",
    "zone_ice_cap",
    "zone_launch_base",
    "zone_mushroom_hill",
    "zone_flying_battery",
    "zone_sandopolis",
    "zone_lava_reef",
    "zone_hidden_palace",
    "zone_sky_sanctuary",
    "zone_death_egg",
    "zone_doomsday",
    "zone_special_stage_1",
    "zone_special_stage_2",
    "zone_special_stage_3",
    "zone_special_stage_4",
    "zone_special_stage_5",
    "zone_special_stage_6",
    "zone_special_stage_7",
    "zone_special_stage_8",
    "zone_special_stage_9",
    "zone_special_stage_10",
    "zone_special_stage_11",
    "zone_special_stage_12",
    "zone_special_stage_13",
    "zone_special_stage_14",
    "zone_angel_island_sonic",
    "zone_hydrocity_sonic",
    "zone_marble_garden_sonic",
    "zone_carnival_night_sonic",
    "zone_ice_cap_sonic",
    "zone_launch_base_sonic",
    "zone_mushroom_hill_sonic",
    "zone_flying_battery_sonic",
    "zone_sandopolis_sonic",
    "zone_lava_reef_sonic",
    "zone_hidden_palace_sonic",
    "zone_sky_sanctuary_sonic",
    "zone_death_egg_sonic",
    "zone_doomsday_sonic",
    "zone_special_stage_1_sonic",
    "zone_special_stage_2_sonic",
    "zone_special_stage_3_sonic",
    "zone_special_stage_4_sonic",
    "zone_special_stage_5_sonic",
    "zone_special_stage_6_sonic",
    "zone_special_stage_7_sonic",
    "zone_special_stage_8_sonic",
    "zone_special_stage_9_sonic",
    "zone_special_stage_10_sonic",
    "zone_special_stage_11_sonic",
    "zone_special_stage_12_sonic",
    "zone_special_stage_13_sonic",
    "zone_special_stage_14_sonic",
    "zone_angel_island_tails",
    "zone_hydrocity_tails",
    "zone_marble_garden_tails",
    "zone_carnival_night_tails",
    "zone_ice_cap_tails",
    "zone_launch_base_tails",
    "zone_mushroom_hill_tails",
    "zone_flying_battery_tails",
    "zone_sandopolis_tails",
    "zone_lava_reef_tails",
    "zone_hidden_palace_tails",
    "zone_sky_sanctuary_tails",
    "zone_death_egg_tails",
    "zone_special_stage_1_tails",
    "zone_special_stage_2_tails",
    "zone_special_stage_3_tails",
    "zone_special_stage_4_tails",
    "zone_special_stage_5_tails",
    "zone_special_stage_6_tails",
    "zone_special_stage_7_tails",
    "zone_special_stage_8_tails",
    "zone_special_stage_9_tails",
    "zone_special_stage_10_tails",
    "zone_special_stage_11_tails",
    "zone_special_stage_12_tails",
    "zone_special_stage_13_tails",
    "zone_special_stage_14_tails",
    "zone_angel_island_knuckles",
    "zone_hydrocity_knuckles",
    "zone_marble_garden_knuckles",
    "zone_carnival_night_knuckles",
    "zone_ice_cap_knuckles",
    "zone_launch_base_knuckles",
    "zone_mushroom_hill_knuckles",
    "zone_flying_battery_knuckles",
    "zone_sandopolis_knuckles",
    "zone_lava_reef_knuckles",
    "zone_hidden_palace_knuckles",
    "zone_knuckles_sky_sanctuary_knuckles",
    "zone_special_stage_1_knuckles",
    "zone_special_stage_2_knuckles",
    "zone_special_stage_3_knuckles",
    "zone_special_stage_4_knuckles",
    "zone_special_stage_5_knuckles",
    "zone_special_stage_6_knuckles",
    "zone_special_stage_7_knuckles",
    "zone_special_stage_8_knuckles",
    "zone_special_stage_9_knuckles",
    "zone_special_stage_10_knuckles",
    "zone_special_stage_11_knuckles",
    "zone_special_stage_12_knuckles",
    "zone_special_stage_13_knuckles",
    "zone_special_stage_14_knuckles",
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
