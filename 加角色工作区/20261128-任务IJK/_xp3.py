# -*- coding: utf-8 -*-
"""XP3 解析器（krkr2 zlib）：列出/提取条目"""
import struct, zlib, sys, io, os

class XP3:
    def __init__(self, path):
        self.path = path
        self.entries = []  # dict: name, format, offset, start, orig, arch, hash
        self._parse()

    def _parse(self):
        f = open(self.path, "rb")
        self.f = f
        f.seek(0, 2); fsize = f.tell()
        f.seek(0)
        head = f.read(11)
        assert head[:4] == b"XP3_", "not xp3: " + repr(head[:8])
        (hoff,) = struct.unpack("<I", head[11:15] if len(head) > 14 else b"")
        # 上式不对：magic 11 字节后是 u32 header offset
        f.seek(11)
        (hoff,) = struct.unpack("<I", f.read(4))
        f.seek(hoff)
        h = f.read(4)
        assert h == b"XP3_", "bad header"
        (idxoff,) = struct.unpack("<q", f.read(8))
        f.seek(idxoff)
        tag = f.read(4)
        assert tag == b"TLIF", "bad tlif " + repr(tag)
        flag = f.read(1)[0]
        (idxsize,) = struct.unpack("<q", f.read(8))
        idx = f.read(idxsize)
        if flag == 1:
            idx = zlib.decompress(idx)
        pos = 0
        infos = {}; segms = {}; adlrs = {}
        while pos + 12 <= len(idx):
            cid = idx[pos:pos+4]
            (csize,) = struct.unpack("<q", idx[pos+4:pos+12])
            data = idx[pos+12:pos+12+csize]
            pos += 12 + csize
            if cid == b"info":
                (prot, orig, arch, fmt, nlen) = struct.unpack("<QQQB I", data[:21])
                name = data[21:21+nlen].decode("utf-16-le", errors="replace")
                infos[name] = (fmt, orig, arch)
            elif cid == b"segm":
                (mode, start, off, osz) = struct.unpack("<BQQQ", data[:25])
                segms_key = None  # 配对困难：krkr2 每个 entry 一条 segm，按顺序对应 info
        # 简化：重新按块顺序成对解析（krkr2 索引是 info/segm/adlr 连排，顺序一致）
        pos = 0; cur = {}
        order = []
        while pos + 12 <= len(idx):
            cid = idx[pos:pos+4]
            (csize,) = struct.unpack("<q", idx[pos+4:pos+12])
            data = idx[pos+12:pos+12+csize]
            pos += 12 + csize
            if cid == b"info":
                (prot, orig, arch, fmt, nlen) = struct.unpack("<QQQB I", data[:21])
                name = data[21:21+nlen].decode("utf-16-le", errors="replace")
                cur = {"name": name, "fmt": fmt, "orig": orig, "arch": arch}
            elif cid == b"segm":
                (mode, start, off, osz) = struct.unpack("<BQQQ", data[:25])
                cur["mode"] = mode; cur["start"] = start; cur["off"] = off; cur["osz"] = osz
            elif cid == b"adlr":
                (hv,) = struct.unpack("<Q", data[:8])
                cur["hash"] = hv
                self.entries.append(cur)
        self.base = min(e["off"] for e in self.entries if e.get("mode") == 0 and e.get("off", 0) > 0)

    def extract(self, name):
        for e in self.entries:
            if e["name"].lower() == name.lower():
                self.f.seek(e["off"])
                raw = self.f.read(e["arch"])
                if e["mode"] == 0 and e["fmt"] == 1:
                    raw = zlib.decompress(raw)
                elif e["mode"] != 0:
                    raise RuntimeError("filtered segm, unsupported")
                return raw
        raise KeyError(name)

    def list(self):
        return [e["name"] for e in self.entries]

if __name__ == "__main__":
    p = sys.argv[1]
    x = XP3(p)
    names = x.list()
    print("entries:", len(names))
    if len(sys.argv) > 2:
        outdir = sys.argv[2]
        os.makedirs(outdir, exist_ok=True)
        for n in names:
            try:
                raw = x.extract(n)
                open(os.path.join(outdir, os.path.basename(n)), "wb").write(raw)
            except Exception as e:
                print("FAIL", n, e)
        print("extracted to", outdir)
    else:
        for n in names[:50]:
            print(" ", n)
