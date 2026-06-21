#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenInstantdeliveryMerchantshopModifyModel(AlipayModel):
    contact_name: Optional[str] = None
    logistics_codes: Optional[str] = None
    out_biz_no: Optional[str] = None
    phone: Optional[str] = None
    shop_no: Optional[str] = None
