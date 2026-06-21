#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetReverseSupplierApplyExpressSnDetails import AssetReverseSupplierApplyExpressSnDetails
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetReverseSupplierApplyDetail(AlipayModel):
    express_sn_details: Optional[List[AssetReverseSupplierApplyExpressSnDetails]] = None
    reverse_supplier_type: Optional[str] = None
    supplier_id: Optional[str] = None
    supplier_pid: Optional[str] = None
    warehouse_id: Optional[str] = None
