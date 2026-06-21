#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpAssistantMembershippackageDepositModel(AlipayModel):
    benefit_sku_code: Optional[str] = None
    benefit_sku_quantity: Optional[str] = None
    order_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    package_id: Optional[str] = None
