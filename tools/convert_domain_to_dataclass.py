#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
将现有 domain/*Model.py 文件转换为 @dataclass(AlipayModel) 格式。

用法:
    python tools/convert_domain_to_dataclass.py alipay/aop/api/domain/TradeFundBill.py
    python tools/convert_domain_to_dataclass.py alipay/aop/api/domain/  # 批量转换

输出:
    --dry-run  仅预览，不写入文件
    --in-place 原地替换（默认输出到同目录 .dataclass.py）
"""
from __future__ import annotations
import argparse
import os
import re
import sys
from typing import List, Dict, Optional, Tuple

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))


class DomainFile:
    """解析现有的 domain 文件模板。"""

    def __init__(self, path: str):
        self.path = path
        self.class_name = ""
        self.fields: List[FieldInfo] = []
        self.domain_imports: Dict[str, str] = {}  # class_name -> import_path
        self.has_list_field = False
        with open(path, 'r', encoding='utf-8') as f:
            self.source = f.read()
        self._parse()

    def _parse(self):
        # 提取类名
        m = re.search(r'class\s+(\w+)\(object\):', self.source)
        if m:
            self.class_name = m.group(1)

        # 提取 domain imports
        for m in re.finditer(
            r'from\s+(alipay\.aop\.api\.domain\.\w+)\s+import\s+(\w+)',
            self.source
        ):
            self.domain_imports[m.group(2)] = m.group(1)

        # 提取字段名
        for m in re.finditer(r'self\._(\w+)\s*=\s*None', self.source):
            field_name = m.group(1)
            field_type = self._detect_field_type(field_name)
            self.fields.append(FieldInfo(name=field_name, type_hint=field_type))

    def _detect_field_type(self, field_name: str) -> Optional[str]:
        """从 setter 中检测字段类型。"""
        # 查找该字段的 setter
        setter_start = self.source.find(f'@{field_name}.setter')
        if setter_start == -1:
            return None
        # 提取 setter 体（到下一个 @property 或文件末尾）
        next_prop = self.source.find('@property', setter_start + 20)
        if next_prop == -1:
            setter_body = self.source[setter_start:]
        else:
            setter_body = self.source[setter_start:next_prop]

        # 检测 list 类型: isinstance(value, list): ... SomeClass.from_alipay_dict(i)
        list_match = re.search(
            r'isinstance\(i,\s*(\w+)\)',
            setter_body
        )
        if list_match and list_match.group(1) in self.domain_imports:
            cls = list_match.group(1)
            self.has_list_field = True
            return f"Optional[List[{cls}]]"

        # 检测嵌套 domain: isinstance(value, SomeClass): ... SomeClass.from_alipay_dict(value)
        nested_match = re.search(
            r'isinstance\(value,\s*(\w+)\)',
            setter_body
        )
        if nested_match and nested_match.group(1) in self.domain_imports:
            cls = nested_match.group(1)
            return f"Optional[{cls}]"

        return "Optional[str]"

    def generate_dataclass(self) -> str:
        """生成 @dataclass(AlipayModel) 格式的代码。"""
        fields_def = self._gen_fields()
        imports = self._gen_imports()

        return f'''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
{imports}

@dataclass
class {self.class_name}(AlipayModel):
{fields_def}
'''

    def _gen_imports(self) -> str:
        typing_imports = ["Optional"]
        if self.has_list_field:
            typing_imports.append("List")

        lines = ["from dataclasses import dataclass"]
        lines.append(f"from typing import {', '.join(typing_imports)}")
        lines.append("")
        for cls, path in sorted(self.domain_imports.items()):
            used = any(f.type_hint and cls in f.type_hint for f in self.fields)
            if used:
                lines.append(f"from {path} import {cls}")
        lines.append("from alipay.aop.api.util.AlipayModel import AlipayModel")
        return "\n".join(lines)

    def _gen_fields(self) -> str:
        lines = []
        for f in self.fields:
            if f.type_hint:
                lines.append(f"    {f.name}: {f.type_hint} = None")
            else:
                lines.append(f"    {f.name}: Optional[str] = None")
        return "\n".join(lines)


class FieldInfo:
    def __init__(self, name: str, type_hint: Optional[str] = None):
        self.name = name
        self.type_hint = type_hint


def convert_file(filepath: str, dry_run: bool = False, in_place: bool = False):
    df = DomainFile(filepath)
    result = df.generate_dataclass()

    if dry_run:
        print(f"=== {filepath} -> {df.class_name} ===")
        print(f"Fields: {len(df.fields)}")
        for f in df.fields:
            print(f"  {f.name}: {f.type_hint or 'auto'}")
        print(result[:200] + "...\n")
        return

    if in_place:
        outpath = filepath
    else:
        base, ext = os.path.splitext(filepath)
        outpath = base + ".dataclass.py"

    with open(outpath, 'w', encoding='utf-8') as f:
        f.write(result)
    print(f"Written: {outpath} ({len(df.fields)} fields)")


def main():
    parser = argparse.ArgumentParser(description="Convert domain files to @dataclass(AlipayModel)")
    parser.add_argument("path", help="File or directory to convert")
    parser.add_argument("--dry-run", action="store_true", help="Preview only")
    parser.add_argument("--in-place", action="store_true", help="Overwrite original files")
    args = parser.parse_args()

    if os.path.isfile(args.path):
        convert_file(args.path, args.dry_run, args.in_place)
    elif os.path.isdir(args.path):
        files = [os.path.join(args.path, f) for f in os.listdir(args.path)
                 if f.endswith('Model.py') or f.endswith('.py')]
        for f in sorted(files):
            try:
                convert_file(f, args.dry_run, args.in_place)
            except Exception as e:
                print(f"SKIP {f}: {e}")
    else:
        print(f"Not found: {args.path}")
        sys.exit(1)


if __name__ == "__main__":
    main()
