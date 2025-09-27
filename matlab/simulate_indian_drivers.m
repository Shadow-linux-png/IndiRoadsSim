function [vehicles, vehicle_paths] = simulate_indian_drivers(roads, numVehicles)
    disp(['Simulating ', num2str(numVehicles), ' vehicles...']);

    vehicles = [];
    vehicle_paths = {};
    for i = 1:numVehicles
        % Random placement along road
        idx = randi(size(roads,1));
        jitter = randn(1,2) * 0.0005;  % Small jitter for geo coordinates
        pos = roads(idx,:) + jitter;

        % Aggressive random speed
        speed = 20 + rand*40; % km/h approx

        % Generate a path for this vehicle (select a road segment)
        path_start = max(1, idx - 20);
        path_end = min(size(roads,1), idx + 20);
        path = roads(path_start:path_end, :);
        vehicle_paths{i} = path;

        vehicles = [vehicles; pos speed];
    end

    disp('? Vehicles placed on road with paths for simulation');
end
