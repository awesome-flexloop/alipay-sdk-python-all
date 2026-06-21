#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsUserOrderQueryModel(AlipayModel):
    biz_type: Optional[str] = None
    ext_param: Optional[str] = None
    merchant_code: Optional[str] = None
    target_id: Optional[str] = None
    target_id_type: Optional[str] = None
