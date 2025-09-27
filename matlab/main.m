clc; clear; close all;

%% -------------------------
%% Parameters
%% -------------------------
numVehicles = 6;
roadWidth = 6;       
vehicleHeight = 1.5;
num_steps = 150;

%% -------------------------
%% Step 1: Demo road network (curved roads)
%% -------------------------
t = linspace(0,1,100);
roads_cell = {
    [t*100; 20*sin(0.2*pi*t*10)], ...       % curved horizontal
    [50+20*sin(0.1*pi*t*10); t*100]        % curved vertical
};

%% -------------------------
%% Step 2: Add anomalies
%% -------------------------
potholes = [25 5; 60 20; 80 10];       % red
construction = [40 40; 55 60];         % blue

%% -------------------------
%% Step 3: Vehicle paths (smooth along first road)
%% -------------------------
vehicles = zeros(numVehicles,2);
vehicle_paths = cell(numVehicles,1);
for v = 1:numVehicles
    road = roads_cell{1};   % 2×100
    road = road';           % transpose to 100×2
    path_idx = round(linspace(1,size(road,1),100));
    vehicle_paths{v} = road(path_idx,:) + randn(100,2)*0.5; % small lane variation
    vehicles(v,:) = vehicle_paths{v}(1,:);
end

%% -------------------------
%% Step 4: Plot roads (3D + lane)
%% -------------------------
figure('Color','w'); hold on; grid on;
xlabel('X'); ylabel('Y'); zlabel('Z');
view(45,30); axis equal;
title('Demo 3D Roads + Potholes + Construction + Vehicles');

for r = 1:length(roads_cell)
    road = roads_cell{r};  % 2×100
    road = road';           % 100×2
    Z = 0.1*sin(0.05*(road(:,1)+road(:,2)));
    for i = 1:size(road,1)-1
        % create lane width using perpendicular vector
        dir = road(i+1,:) - road(i,:);
        perp = [-dir(2), dir(1)]; 
        perp = perp/norm(perp)*roadWidth/2;
        p = [road(i,:) + perp;
             road(i,:) - perp;
             road(i+1,:) - perp;
             road(i+1,:) + perp];
        patch('XData',p(:,1),'YData',p(:,2),'ZData',Z(i)*ones(4,1),...
            'FaceColor',[0.5 0.5 0.5],'EdgeColor','k');
    end
end

%% -------------------------
%% Step 4b: Plot anomalies
%% -------------------------
scatter3(potholes(:,1), potholes(:,2), 0.5*ones(size(potholes,1),1), 80, 'r','filled');
scatter3(construction(:,1), construction(:,2), 0.5*ones(size(construction,1),1), 80, 'b','filled');

legend('Road','Pothole','Construction');

%% -------------------------
%% Step 5: Animate vehicles
%% -------------------------
h_vehicle = scatter3(vehicles(:,1), vehicles(:,2), vehicleHeight*ones(numVehicles,1), 50, 'g', 'filled');

for step = 1:num_steps
    for v = 1:numVehicles
        path = vehicle_paths{v};
        idx = max(1, round(mod(step/num_steps,1) * size(path,1)));
        vehicles(v,:) = path(idx,:);
    end
    set(h_vehicle,'XData',vehicles(:,1),'YData',vehicles(:,2),...
        'ZData',vehicleHeight*ones(numVehicles,1));
    drawnow;
    pause(0.05);
end

disp('? Demo simulation finished. Roads + anomalies + vehicles visible.');
