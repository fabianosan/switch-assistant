#pragma once

#include "app_state.h"

void mqtt_publish_sensor_discovery(AppState *state, int fd, const AppConfig *config);
// Scans the installed games (skipped during boot) and publishes the entities
// built from that list: remote, media player, game selects and counts.
void mqtt_publish_game_discovery(AppState *state, int fd, const AppConfig *config);
void mqtt_clear_discovery_topic(int fd, const AppConfig *config, const char *component, const char *sensor);
void mqtt_clear_old_discovery_topics(AppState *state, int fd, const AppConfig *config);
