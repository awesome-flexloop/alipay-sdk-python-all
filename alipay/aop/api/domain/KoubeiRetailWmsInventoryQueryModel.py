#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperateContext import OperateContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiRetailWmsInventoryQueryModel(AlipayModel):
    batch_code: Optional[str] = None
    goods_code: Optional[str] = None
    inventory_type: Optional[str] = None
    operate_context: Optional[OperateContext] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    warehouse_code: Optional[str] = None
