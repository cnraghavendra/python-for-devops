import shutil

def check_disk_usage(path="/"):
    total, used, free = shutil.disk_usage("/")

    print(f" Toatal : {total // (2**30)} GB")
    print(f" Used : {used // (2**30)} GB")
    print(f" Free : {free // (2**30)} GB")

    usage_percentage = (used/total) *  100

    print (f" usage : {usage_percentage:.2f}%")

if __name__ == "__main__":
    check_disk_usage("/")