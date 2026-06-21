#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CoreMaterialPoData(AlipayModel):
    delivered_count: Optional[str] = None
    material_id: Optional[str] = None
    material_name: Optional[str] = None
    memo: Optional[str] = None
    order_time: Optional[str] = None
    out_po_no: Optional[str] = None
    out_supplier_id: Optional[str] = None
    out_supplier_name: Optional[str] = None
    po_status: Optional[str] = None
    total_count: Optional[str] = None
    transferring_count: Optional[str] = None
