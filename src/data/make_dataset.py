import pathlib

curr_path = pathlib.Path(__file__)
home_path = curr_path.parent.parent.parent
params_file = home_path.as_posix() + '/dvc.yaml'



# train = outter_path.as_posix() + '/data/raw'
# test = outter_path.as_posix() + '/data/raw'

# print(train)

