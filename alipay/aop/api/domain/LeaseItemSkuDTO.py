#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LeaseItemSkuDTO(AlipayModel):
    brand_pid: Optional[str] = None
    brand_sku_id: Optional[str] = None
    lease_price: Optional[str] = None
    lessor_path: Optional[str] = None
    lessor_pid: Optional[str] = None
    lessor_sku_id: Optional[str] = None
    sku_id: Optional[str] = None
