#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SupplierRelData(AlipayModel):
    material_id: Optional[str] = None
    material_name: Optional[str] = None
    out_supplier_id: Optional[str] = None
    out_supplier_name: Optional[str] = None
    supplier_material_id: Optional[str] = None
    supplier_material_name: Optional[str] = None
