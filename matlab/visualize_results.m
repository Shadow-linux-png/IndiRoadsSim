function h_vehicle = visualize_results(roads, anomalies, vehicles)
    % Static plot for R2014 compatibility with map-like appearance
    figure('Position', [100, 100, 800, 600]); hold on; grid on;
    title('Delhi Urban Road Network Simulation (R2014 Compatible - OSM Style)');
    xlabel('Longitude'); ylabel('Latitude');

    % Plot all roads as single handle to avoid legend issues (group segments)
    road_handle = plot(NaN, NaN, 'k-', 'LineWidth', 1.5, 'Color', [0.2 0.2 0.2], 'DisplayName', 'Road Network');  % Dummy for legend
    hold on;
    segment_start = 1;
    for i = 2:size(roads,1)
        if roads(i,1) ~= roads(i-1,1) || roads(i,2) ~= roads(i-1,2)  % New segment
            if i - segment_start > 1
                road_segment = roads(segment_start:i-1, :);
                plot(road_segment(:,2), road_segment(:,1), 'k-', 'LineWidth', 1.5, 'Color', [0.2 0.2 0.2]);  % No handle for multiples
            end
            segment_start = i;
        end
    end
    % Last segment
    if size(roads,1) - segment_start > 0
        road_segment = roads(segment_start:end, :);
        plot(road_segment(:,2), road_segment(:,1), 'k-', 'LineWidth', 1.5, 'Color', [0.2 0.2 0.2]);
    end

    % Plot anomalies on roads
    for i = 1:length(anomalies)
        pos = anomalies{i}.pos;
        switch anomalies{i}.type
            case 'pothole'
                plot(pos(2), pos(1), 'ro', 'MarkerSize', 12, 'LineWidth', 2, 'MarkerFaceColor', 'r');
            case 'barricade'
                plot(pos(2), pos(1), 'bs', 'MarkerSize', 12, 'LineWidth', 2, 'MarkerFaceColor', 'b');
            case 'construction'
                plot(pos(2), pos(1), 'g^', 'MarkerSize', 12, 'LineWidth', 2, 'MarkerFaceColor', 'g');
        end
        text(pos(2) + 0.0005, pos(1), anomalies{i}.type, 'FontSize', 8, 'Color', 'red', 'FontWeight', 'bold');
    end

    % Plot vehicles - return handle for animation
    h_vehicle = scatter(vehicles(:,2), vehicles(:,1), 40, 'filled', 'y', 'MarkerEdgeColor', 'k');

    % Add map-like elements: north arrow, scale
    axis equal; xlim([77.19 77.26]); ylim([28.59 28.66]);  % Delhi bounds
    legend({'Road Network', 'Pothole', 'Barricade', 'Construction', 'Vehicles'}, 'Location', 'best');
    disp('? Map visualization complete. Zoom/pan to inspect potholes and anomalies.');
end
