import struct, sys
for p in sys.argv[1:]:
    d = open(p, "rb").read(); n = struct.unpack(">H", d[4:6])[0]
    for i in range(n):
        tag, _, off, _ = struct.unpack(">4sIII", d[12+16*i:28+16*i])
        if tag == b"fvar":
            ao, cnt, sz = struct.unpack(">HHH", d[off+4:off+10])
            for k in range(cnt):
                t, mn, df, mx = struct.unpack(">4siii", d[off+ao+k*sz:off+ao+k*sz+16])
                print(p, t.decode(), mn/65536, mx/65536)
