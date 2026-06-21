#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CreateMaterialsInfo import CreateMaterialsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpNordermaterialsapplyMaterialsCreateModel(AlipayModel):
    apply_id: Optional[str] = None
    materials_info: Optional[List[CreateMaterialsInfo]] = None
    shop_order_no: Optional[str] = None
