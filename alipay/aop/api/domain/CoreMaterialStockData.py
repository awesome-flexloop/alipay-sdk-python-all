#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CoreMaterialStockData(AlipayModel):
    actual_count: Optional[str] = None
    material_id: Optional[str] = None
    material_name: Optional[str] = None
    record_date: Optional[str] = None
    transferring_count: Optional[str] = None
    warehouse_id: Optional[str] = None
    warehouse_name: Optional[str] = None
