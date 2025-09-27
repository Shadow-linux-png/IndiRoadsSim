function roads = import_osm(filename)
    % Import real OSM data using XML parsing (R2014 compatible), fallback to realistic Delhi city grid
    disp(['Importing OSM data from ', filename]);

    if exist(filename, 'file')
        try
            % Parse OSM XML file
            doc = xmlread(filename);
            nodes = doc.getElementsByTagName('node');
            ways = doc.getElementsByTagName('way');

            % Store node coordinates (lat, lon)
            nodeCoords = containers.Map('KeyType', 'char', 'ValueType', 'any');
            for i = 0:nodes.getLength-1
                node = nodes.item(i);
                id = char(node.getAttribute('id'));
                lat = str2double(char(node.getAttribute('lat')));
                lon = str2double(char(node.getAttribute('lon')));
                nodeCoords(id) = [lat, lon];
            end

            % Extract road ways (highways)
            roads = [];
            for i = 0:ways.getLength-1
                way = ways.item(i);
                tags = way.getElementsByTagName('tag');
                isHighway = false;
                for j = 0:tags.getLength-1
                    tag = tags.item(j);
                    if strcmp(char(tag.getAttribute('k')), 'highway')
                        isHighway = true;
                        break;
                    end
                end
                if isHighway
                    ndRefs = way.getElementsByTagName('nd');
                    wayNodes = [];
                    for j = 0:ndRefs.getLength-1
                        nd = ndRefs.item(j);
                        refId = char(nd.getAttribute('ref'));
                        if isKey(nodeCoords, refId)
                            wayNodes = [wayNodes; nodeCoords(refId)];
                        end
                    end
                    if ~isempty(wayNodes)
                        roads = [roads; wayNodes];
                    end
                end
            end

            if ~isempty(roads)
                disp('? Real OSM roads loaded from XML');
            else
                throw(MException('OSM:NoRoads', 'No roads extracted'));
            end
        catch ME
            disp(['Error parsing OSM: ' ME.message]);
            % Fallback to realistic dummy Delhi city map (grid roads)
            roads = generate_delhi_road_network();
            disp('? Realistic Delhi road network loaded (fallback)');
        end
    else
        % No file, use realistic dummy
        roads = generate_delhi_road_network();
        disp('? Realistic Delhi road network loaded (demo)');
    end
end

function roads = generate_delhi_road_network()
    % Generate a complex road network for Delhi mimicking real highways/intersections (lat ~28.6-28.65, lon ~77.2-77.25)
    lat_min = 28.60; lat_max = 28.65;
    lon_min = 77.20; lon_max = 77.25;
    roads = [];

    % Main horizontal highways (multi-lane simulation by parallel lines)
    for lane = 0:0.0002:0.001  % Multi-lane offset
        for i = 1:3  % 3 main horizontal roads
            lat_base = lat_min + (i-1)*0.015;
            lat = linspace(lat_base + lane, lat_base + lane, 100);
            lon = linspace(lon_min, lon_max, 100) + 0.001 * sin(lat * 10);  % Slight curve
            roads = [roads; lat' lon'];
        end
    end

    % Main vertical highways (north-south)
    for lane = 0:0.0002:0.001
        for j = 1:3  % 3 main vertical roads
            lon_base = lon_min + (j-1)*0.015;
            lon = linspace(lon_base + lane, lon_base + lane, 100);
            lat = linspace(lat_min, lat_max, 100) + 0.001 * cos(lon * 10);  % Slight curve
            roads = [roads; lat' lon'];
        end
    end

    % Add intersections and connecting roads (grid-like with curves)
    num_inter = 4;
    for k = 1:num_inter
        lat_int = lat_min + (k-1)*0.01;
        lon_int = lon_min + (k-1)*0.01;
        % Connecting curved roads at intersections
        t = linspace(0, 1, 50);
        lat_conn1 = lat_int + t * 0.005 + 0.002 * sin(t * pi * 2);
        lon_conn1 = lon_int + t * 0.005 + 0.002 * cos(t * pi * 3);
        roads = [roads; lat_conn1' lon_conn1'];
        
        lat_conn2 = lat_int + 0.005 - t * 0.005 + 0.0015 * sin(t * pi * 4);
        lon_conn2 = lon_int + t * 0.01 + 0.0015 * cos(t * pi * 2);
        roads = [roads; lat_conn2' lon_conn2'];
    end

    % Add elevated/curved highways for realism (like flyovers)
    t = linspace(0, 1, 100);
    lat_fly = (lat_min + lat_max)/2 + 0.005 * sin(t * pi * 2);
    lon_fly = lon_min + t * (lon_max - lon_min) + 0.003 * cos(t * pi * 3);
    roads = [roads; lat_fly' lon_fly'];

    % Additional ring road
    center_lat = (lat_min + lat_max)/2;
    center_lon = (lon_min + lon_max)/2;
    radius = 0.008;
    theta = linspace(0, 2*pi, 100);
    lat_ring = center_lat + radius * cos(theta) + 0.001 * sin(theta * 3);  % Wavy for realism
    lon_ring = center_lon + radius * sin(theta) + 0.001 * cos(theta * 4);
    roads = [roads; lat_ring' lon_ring'];

    disp('Generated complex Delhi road network with highways, intersections, and curves.');
end
