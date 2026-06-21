#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CodeExtBean import CodeExtBean
from alipay.aop.api.domain.SkuBean import SkuBean
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineSmddCustomerCartModifyModel(AlipayModel):
    buyer_id: Optional[str] = None
    code_ext: Optional[CodeExtBean] = None
    operation_type: Optional[str] = None
    shop_id: Optional[str] = None
    sku_list: Optional[List[SkuBean]] = None
