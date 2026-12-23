-- Writes the original English text of every known string ID to dump/english.json.
-- Runs only when that file does not exist yet.
local M = {}

function M.run(mod_path)
	local out_path = mod_path .. "dump/english.json"
	local existing = io.open(out_path, "r")
	if existing then
		existing:close()
		return
	end

	local ids = io.open(mod_path .. "data/string_ids.txt", "r")
	if not ids then
		return
	end

	local result, seen = {}, {}
	local function add(id)
		if not seen[id] and Localizer:exists(Idstring(id)) then
			result[id] = Localizer:lookup(Idstring(id))
		end
		seen[id] = true
	end

	for line in ids:lines() do
		local id = line:gsub("%s+$", "")
		add(id)
		add(id .. "_desc")
		add(id .. "_help")
	end
	ids:close()

	local out = io.open(out_path, "w")
	if out then
		out:write(json.encode(result))
		out:close()
	end
end

return M
