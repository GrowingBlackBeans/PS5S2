"""Join the scorer's columns (scores.csv, stk_index.py) onto corpus.csv by path. python3 -I join.py"""
import csv
c = list(csv.DictReader(open('corpus.csv')))
s = {r['run_path']: r for r in csv.DictReader(open('scores.csv'))}
keep = ['build_key', 'route_key', 'cache_class', 'mode_resolution', 'firmware', 'end_kind', 'fps_median', 'settings_profile',
        # smooth and stable (4 Dec)
        'worst_frame_ms', 'worst_after_black_ms', 'graphics_refusals', 'refused_pool_events', 'largest_free_block_min_mib',
        'largest_free_block_source', 'largest_free_block_driver_min_mib', 'seconds_under_16_mib', 'radv_oom_events', 'load_s',
        'survival_result', 'crash_class', 'win_field_walk_fps', 'win_after_field_fps', 'driver_cache_loaded', 'firmware']
for r in c:
    x = s.get(r['path'], {})
    for k in keep: r['s_' + k] = x.get(k, '')
print('joined', sum(1 for r in c if r['s_build_key']), 'of', len(c))
w = csv.DictWriter(open('corpus-joined.csv', 'w', newline=''), fieldnames=list(c[0].keys())); w.writeheader(); w.writerows(c)
