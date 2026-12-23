-- Records every string ID the game actually displays, with its original English text,
-- into dump/seen.json. Covers IDs defined in game assets, which the static list misses.
local M = {}

function M.start(mod_path)
	local path = mod_path .. "dump/seen.json"
	local seen, dirty, last_save = {}, false, 0

	local file = io.open(path, "r")
	if file then
		local ok, data = pcall(json.decode, file:read("*all"))
		file:close()
		if ok and type(data) == "table" then
			seen = data
		end
	end

	Hooks:PostHook(LocalizationManager, "text", "PD2CzechRecord", function(_, string_id)
		if type(string_id) ~= "string" then
			return
		end
		if not seen[string_id] and Localizer:exists(Idstring(string_id)) then
			seen[string_id] = Localizer:lookup(Idstring(string_id))
			dirty = true
		end
		if dirty and os.time() - last_save >= 5 then
			local out = io.open(path, "w")
			if out then
				out:write(json.encode(seen))
				out:close()
				dirty, last_save = false, os.time()
			end
		end
	end)
end

return M
