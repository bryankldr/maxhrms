"""
Minimal binary-AndroidManifest (AXML) parser to read versionCode /
versionName from an APK without external tools.

Only reads the AndroidManifest.xml entry from the ZIP — it does not
decompress the whole APK.
"""

import struct
import zipfile

_RES_STRING_POOL_TYPE = 0x0001
_RES_XML_TYPE = 0x0003
_RES_XML_START_ELEMENT_TYPE = 0x0102
_RES_XML_RESOURCE_MAP_TYPE = 0x0180
_UTF8_FLAG = 0x00000100


def _u16(b, o):
    return struct.unpack_from("<H", b, o)[0]


def _u32(b, o):
    return struct.unpack_from("<I", b, o)[0]


class _StringPool:
    def __init__(self, data, offset):
        # ResChunk_header: type(2) headerSize(2) size(4)
        self.header_size = _u16(data, offset + 2)
        self.size = _u32(data, offset + 4)
        # ResStringPool_header
        self.string_count = _u32(data, offset + 8)
        self.style_count = _u32(data, offset + 12)
        self.flags = _u32(data, offset + 16)
        strings_start = _u32(data, offset + 20)
        self._utf8 = bool(self.flags & _UTF8_FLAG)
        offsets_base = offset + self.header_size
        self._strings_start = offset + strings_start
        self._offsets = [
            _u32(data, offsets_base + 4 * i) for i in range(self.string_count)
        ]
        self._data = data
        self._offset = offset

    def get(self, index):
        if index == 0xFFFFFFFF or index >= self.string_count:
            return None
        pos = self._strings_start + self._offsets[index]
        if self._utf8:
            # u16len (1-2 bytes) + u8len (1-2 bytes) then bytes
            pos += 1 if self._data[pos] & 0x80 == 0 else 2
            pos += 1 if self._data[pos] & 0x80 == 0 else 2
            end = self._data.index(b"\x00", pos)
            return self._data[pos:end].decode("utf-8", "replace")
        # UTF-16: u16 length (may be 2 units) then chars
        first = _u16(self._data, pos)
        pos += 2
        if first & 0x8000:
            first = ((first & 0x7FFF) << 16) | _u16(self._data, pos)
            pos += 2
        else:
            first &= 0x7FFF
        return self._data[pos : pos + first * 2].decode("utf-16-le", "replace")


def _read_chunks(data, start=0):
    """Yield (offset, type, header_size, size) for each chunk."""
    pos = start
    while pos + 8 <= len(data):
        ctype = _u16(data, pos)
        hsize = _u16(data, pos + 2)
        size = _u32(data, pos + 4)
        if size <= 0:
            break
        yield pos, ctype, hsize, size
        pos += size


def parse_apk_version(apk_path):
    """
    Return {"version_code": int|None, "version_name": str|None}
    parsed from the APK's binary AndroidManifest.xml.
    """
    with zipfile.ZipFile(apk_path) as zf:
        manifest = zf.read("AndroidManifest.xml")

    # File layout: one RES_XML_TYPE header chunk (type 0x0003, size = whole
    # file); all real chunks (string pool, elements) live INSIDE it starting
    # right after the 8-byte header.
    first = next(_read_chunks(manifest), None)
    if first is None or first[1] != _RES_XML_TYPE:
        raise ValueError("Not a binary AndroidManifest.xml")

    string_pool = None
    start_elements = []
    for offset, ctype, hsize, size in _read_chunks(manifest, first[2]):
        if ctype == _RES_STRING_POOL_TYPE and string_pool is None:
            string_pool = _StringPool(manifest, offset)
        elif ctype == _RES_XML_START_ELEMENT_TYPE:
            start_elements.append((offset, hsize))

    if string_pool is None or not start_elements:
        raise ValueError("Manifest missing string pool or elements")

    # The first start element is <manifest ...>; read its attributes.
    offset, hsize = start_elements[0]
    base = offset + hsize
    # ResXMLTree_attrExt: ns(4) name(4) attributeStart(2) attributeSize(2)
    #                   attributeCount(2) idIndex(2) classIndex(2) styleIndex(2)
    attr_start = _u16(manifest, base + 8)
    attr_count = _u16(manifest, base + 12)
    attr_base = base + attr_start

    result = {"version_code": None, "version_name": None}
    for i in range(attr_count):
        a = attr_base + i * 20
        name_idx = _u32(manifest, a + 4)
        raw_idx = _u32(manifest, a + 8)
        data_type = manifest[a + 15]
        data_value = _u32(manifest, a + 16)
        name = string_pool.get(name_idx)
        if name == "versionCode":
            result["version_code"] = data_value if data_type in (0x10, 0x11) else None
        elif name == "versionName":
            if data_type == 0x03:
                result["version_name"] = string_pool.get(data_value)
            elif raw_idx != 0xFFFFFFFF:
                result["version_name"] = string_pool.get(raw_idx)
    return result
