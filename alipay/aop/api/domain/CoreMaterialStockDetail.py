#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CoreMaterialStockDetail(AlipayModel):
    biz_date: Optional[str] = None
    core_material_stock_id: Optional[str] = None
    material_id: Optional[str] = None
    material_name: Optional[str] = None
    memo: Optional[str] = None
    move_amount: Optional[str] = None
    move_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    stock_type: Optional[str] = None
    warehouse_id: Optional[str] = None
    warehouse_name: Optional[str] = None
