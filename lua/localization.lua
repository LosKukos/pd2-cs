local mod_path = ModPath
local files = { "menu.json", "skills.json", "inventory.json", "descriptions.json", "hud.json", "heist.json", "subtitles.json", "ingame_achievements.json" }

Hooks:Add("LocalizationManagerPostInit", "PD2CzechLocalization", function(loc)
	for _, name in ipairs(files) do
		loc:load_localization_file(mod_path .. "loc/" .. name)
	end
end)
