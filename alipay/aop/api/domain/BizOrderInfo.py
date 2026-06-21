#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BizExtInfo import BizExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BizOrderInfo(AlipayModel):
    amount: Optional[str] = None
    ext_params: Optional[BizExtInfo] = None
    partner_id: Optional[str] = None
    seller_id: Optional[str] = None
