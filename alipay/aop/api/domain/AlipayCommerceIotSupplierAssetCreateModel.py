#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SupplierAssetResponse import SupplierAssetResponse
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotSupplierAssetCreateModel(AlipayModel):
    record: Optional[SupplierAssetResponse] = None
