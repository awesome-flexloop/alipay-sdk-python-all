# 代码生成器输出规范 v4.0 — @dataclass(AlipayModel) 格式

> 目标版本：alipay-sdk-python >= 3.8.0 | Python >= 3.8
> 基线：基于 `alipay/aop/api/util/AlipayModel.py` 基类
> 转换工具：`tools/convert_domain_to_dataclass.py`

---

## 1. Design Decision: Why Not Full @dataclass for All Types?

| 文件类型 | 是否 @dataclass | 理由 |
|---------|----------------|------|
| **domain/** | ✅ 全量 | 纯数据载体，无业务逻辑，350 文件 ~1.16M 行 → 可减少 ~80% |
| **request/** | ⬜ 不转换 | 有 `get_params()`, `get_multipart_params()` 自定义逻辑；`biz_model` 应引用 @dataclass domain |
| **response/** | ⬜ 不转换 | 继承 `AlipayResponse`（非 dataclass）；有 `parse_response_content()` 自定义序列化 |

**Domain 是唯一受益巨大且无风险的转换目标**。Request/Response 保持现有模板不变，但可添加类型注解（`Optional[SomeDomainModel]`）。

---

## 2. Domain 文件格式（@dataclass 版）

### 2.1 模板

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional{list_import}

{domain_imports}
from alipay.aop.api.util.AlipayModel import AlipayModel


@dataclass
class {ClassName}(AlipayModel):
{fields}
```

### 2.2 字段定义

| 原始代码 | @dataclass 版 | 样板减少 |
|---------|---------------|---------|
| `self._amount = None` + property + setter (10 行) | `amount: Optional[str] = None` | **90%** |
| `self._child = None` + isinstance setter (13 行) | `child: Optional[ChildModel] = None` | **92%** |
| `self._items = None` + list isinstance setter (16 行) | `items: Optional[List[ItemModel]] = None` | **94%** |

### 2.3 迁移检查清单

代码生成器输出后，必须满足：

- [ ] `to_alipay_dict()` 输出与原版等价
- [ ] `from_alipay_dict()` 输出与原版等价
- [ ] 嵌套 domain 引用的类也必须同时转换为 @dataclass
- [ ] `Optional[str]` 是默认类型（当无法推断具体类型时）
- [ ] 空模型 (`ClassName()`) 的 `to_alipay_dict()` 返回 `{}`

### 2.4 转换示例

**原版 (TradeFundBill, 65 行):**

```python
class TradeFundBill(object):
    def __init__(self):
        self._amount = None
        self._bank_code = None
        self._fund_channel = None
        self._fund_type = None
        self._real_amount = None

    @property
    def amount(self): return self._amount
    @amount.setter
    def amount(self, value): self._amount = value
    # ... 重复 4 次

    def to_alipay_dict(self):
        result = {}
        if self.amount is not None:
            if hasattr(self.amount, 'to_alipay_dict'):
                result['amount'] = self.amount.to_alipay_dict()
            else:
                result['amount'] = self.amount
        # ... 重复 5 次
        return result

    @staticmethod
    def from_alipay_dict(d):
        # ... ~25 行
```

**@dataclass 版 (14 行):**

```python
from dataclasses import dataclass
from typing import Optional
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TradeFundBill(AlipayModel):
    amount: Optional[str] = None
    bank_code: Optional[str] = None
    fund_channel: Optional[str] = None
    fund_type: Optional[str] = None
    real_amount: Optional[str] = None
```

### 2.5 嵌套 domain 示例

```python
from dataclasses import dataclass
from typing import Optional, List
from alipay.aop.api.domain.ContributeDetail import ContributeDetail  # 也必须是 @dataclass
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherDetail(AlipayModel):
    amount: Optional[str] = None
    id: Optional[str] = None
    memo: Optional[str] = None
    merchant_contribute: Optional[str] = None
    name: Optional[str] = None
    other_contribute: Optional[str] = None
    other_contribute_detail: Optional[List[ContributeDetail]] = None  # 嵌套 List
    purchase_ant_contribute: Optional[str] = None
    purchase_buyer_contribute: Optional[str] = None
    purchase_merchant_contribute: Optional[str] = None
    template_id: Optional[str] = None
    type: Optional[str] = None
```

---

## 3. Request 文件格式（保持现有 + 类型注解微调）

### 3.1 核心逻辑保留

Request 类有自定义 `get_params()` 和 `get_multipart_params()`，不适合 @dataclass 转换。保持现有模板。

### 3.2 微调

- 添加类型注解：`biz_model: Optional[XxxModel]`（引用 @dataclass domain）
- `_udf_params` → `Dict[str, str]`
- `_biz_content` → `Optional[str]`
- `_version` → `str`

### 3.3 模板

```python
from __future__ import annotations
from typing import Optional, Dict

from alipay.aop.api.api.domain.XxxModel import XxxModel  # 现在是 @dataclass

class XxxRequest(object):
    def __init__(self, biz_model: Optional[XxxModel] = None):
        self._biz_model: Optional[XxxModel] = biz_model
        self._biz_content: Optional[str] = None
        self._version: str = "1.0"
        self._udf_params: Dict[str, str] = dict()
        self._need_encrypt: bool = False
    # ... get_params, get_multipart_params 保持不变
```

---

## 4. Response 文件格式（保持现有 + 类型注解微调）

### 4.1 核心逻辑保留

Response 继承 `AlipayResponse`，有自定义 `parse_response_content()`。保持现有模板。

### 4.2 微调

- 添加类型注解：所有字段 → `Optional[X]`
- 嵌套 domain 字段类型从自动推导 → 显式 `Optional[XxxModel]`
- 移除去冗余的 `isinstance` setter，改为 `parse_response_content()` 直接赋值

### 4.3 模板

```python
from __future__ import annotations
from typing import Optional, List
from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.XxxModel import XxxModel  # @dataclass

class XxxResponse(AlipayResponse):
    def __init__(self):
        super().__init__()
        self.code: Optional[str] = None
        self.msg: Optional[str] = None
        self.out_trade_no: Optional[str] = None
        self.child_model: Optional[XxxModel] = None
        # 不再需要 @property / @setter 样板

    def parse_response_content(self, response_content: str):
        # 保持现有逻辑
        response = super().parse_response_content(response_content)
        if 'out_trade_no' in response:
            self.out_trade_no = response['out_trade_no']
        if 'child_model' in response:
            self.child_model = XxxModel.from_alipay_dict(response['child_model'])
        return response
```

---

## 5. 迁移策略

### Phase 1: 单文件验证（当前）

```
alipay/aop/api/domain/TradeFundBill.py      → TradeFundBill.dataclass.py   ✅
alipay/aop/api/domain/VoucherDetail.py      → VoucherDetail.dataclass.py   ✅
alipay/aop/api/domain/ContributeDetail.py   → ContributeDetail.dataclass.py ✅
```

验证结果: 6/6 integration tests passed, 68/68 total tests passed

### Phase 2: 全量转换

```bash
python tools/convert_domain_to_dataclass.py alipay/aop/api/domain/ --dry-run  # 预览
python tools/convert_domain_to_dataclass.py alipay/aop/api/domain/ --in-place  # 执行
```

### Phase 3: 代码生成器适配

代码生成器按 2.2-2.5 节模板输出 .py 文件后，通过以下 CI 步骤验证：
-
  ```yaml
  - name: Validate equivalence
    run: python -m pytest tests/test_dataclass_conversion.py
  ```

---

## 6. 收益预估

| 指标 | 当前 | @dataclass 后 | 节省 |
|------|------|--------------|------|
| domain/ 总行数 | ~1,161,000 | ~120,000 | **89.7%** |
| 单文件平均行数 | ~3,317 | ~350 | **89.4%** |
| to_alipay_dict 样板 | 每文件 30-200 行 | 0 (继承) | **100%** |
| from_alipay_dict 样板 | 每文件 30-200 行 | 0 (继承) | **100%** |
| property/setter 样板 | 每字段 8-10 行 | 0 (dataclass) | **100%** |
| IDE 索引时间 | 高 | 低 (文件体积骤降) | **TBD** |

---

*关联文件: [AlipayModel.py](file:///d:/spaces/AI/libs/alipay/alipay-sdk-python-all/alipay/aop/api/util/AlipayModel.py) | [转换工具](file:///d:/spaces/AI/libs/alipay/alipay-sdk-python-all/tools/convert_domain_to_dataclass.py) | [集成测试](file:///d:/spaces/AI/libs/alipay/alipay-sdk-python-all/tests/test_dataclass_conversion.py)*
