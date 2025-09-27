function [roads, anomalies] = add_anomalies(roads)
    disp('Adding anomalies to roads...');

    % Delhi coordinates range
    lat_min = 28.60; lat_max = 28.65;
    lon_min = 77.20; lon_max = 77.25;

    % Create anomalies (random potholes, barricades, construction sites) in Delhi lat/lon
    anomalies = {};
    anomalies{1} = struct('type','pothole','pos',[lat_min + 0.02, lon_min + 0.015]);  % Pothole
    anomalies{2} = struct('type','barricade','pos',[lat_max - 0.01, lon_max - 0.02]);  % Barricade
    anomalies{3} = struct('type','construction','pos',[ (lat_min + lat_max)/2, (lon_min + lon_max)/2 ]);  % Construction

    disp('? Anomalies added in Delhi coordinates');
end
