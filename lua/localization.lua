local mod_path = ModPath
local files = { "menu.json", "subtitles.json" }
local dump = dofile(mod_path .. "lua/dump.lua")
local record = dofile(mod_path .. "lua/record.lua")

pcall(record.start, mod_path)

Hooks:Add("LocalizationManagerPostInit", "PD2CzechLocalization", function(loc)
	-- dump first, so the export holds the original text
	pcall(dump.run, mod_path)

	for _, name in ipairs(files) do
		loc:load_localization_file(mod_path .. "loc/" .. name)
	end
end)
