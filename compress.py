import pickle, gzip

with open("similarity.pkl", "rb") as fin:
    data = pickle.load(fin)

with gzip.open("similarity.pkl.gz", "wb") as fout:
    pickle.dump(data, fout, protocol=pickle.HIGHEST_PROTOCOL)
print("✅ Compression done!")
