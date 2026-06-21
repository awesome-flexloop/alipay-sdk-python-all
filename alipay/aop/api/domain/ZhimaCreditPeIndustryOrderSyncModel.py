#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPeIndustryOrderSyncModel(AlipayModel):
    biz_scene: Optional[str] = None
    ext_info: Optional[str] = None
    out_order_no: Optional[str] = None
    product_code: Optional[str] = None
    status: Optional[str] = None
    zm_order_id: Optional[str] = None
