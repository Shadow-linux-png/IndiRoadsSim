function anomalies = load_anomalies_csv(city)
    % Load anomalies from CSV for given city (Delhi/Mumbai)
    % CSV format: type,latitude,longitude
    % Example row: pothole,28.62,77.22
    
    anomalies = {};
    filename = fullfile('data', [city '_anomalies.csv']);
    if exist(filename, 'file')
        try
            data = importdata(filename, ',');
            for i = 2:size(data.textdata,1)  % skip header
                type = strtrim(data.textdata{i,1});
                lat = data.data(i-1,1);  % importdata shifts numeric rows
                lon = data.data(i-1,2);
                anomalies{end+1} = struct('type', type, 'pos', [lat, lon]);
            end
            disp(['? Loaded ' num2str(length(anomalies)) ' anomalies from CSV for ' city]);
        catch ME
            disp(['?? Error reading anomaly CSV: ' ME.message]);
        end
    else
        disp(['?? No CSV anomalies found for ' city ', using defaults']);
    end
end
