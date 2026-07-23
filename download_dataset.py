import kagglehub

path = kagglehub.dataset_download(
    "soumikrakshit/classical-music-midi"
)

print("Dataset location:")
print(path)