local CooldownModule = {}
CooldownModule.__index = CooldownModule

function CooldownModule.new(defaultDuration: number)
	return setmetatable({
		_duration = defaultDuration,
		_lastUsed = {},
	}, CooldownModule)
end

function CooldownModule:canUse(playerUserId: number, now: number): boolean
	local last = self._lastUsed[playerUserId]
	if not last then
		return true
	end
	return (now - last) >= self._duration
end

function CooldownModule:markUsed(playerUserId: number, now: number)
	self._lastUsed[playerUserId] = now
end

return CooldownModule
