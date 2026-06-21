#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SupplierRelData import SupplierRelData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandCorematerialRelationUploadModel(AlipayModel):
    supplier_rel_list: Optional[List[SupplierRelData]] = None
