import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/maggi/16280-hw11b_bt/install/py_trees_track_uturn'
