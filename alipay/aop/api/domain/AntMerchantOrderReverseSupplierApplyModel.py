#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AssetReverseSupplierApplyDetail import AssetReverseSupplierApplyDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantOrderReverseSupplierApplyModel(AlipayModel):
    asset_reverse_supplier_apply_detail: Optional[AssetReverseSupplierApplyDetail] = None
