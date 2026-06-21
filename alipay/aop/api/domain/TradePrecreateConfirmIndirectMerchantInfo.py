#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TradePrecreateConfirmIndirectMerchantInfo(AlipayModel):
    agent_id: Optional[str] = None
    agent_mcc: Optional[str] = None
    agent_name: Optional[str] = None
    city_code: Optional[str] = None
    city_name_sc: Optional[str] = None
    id: Optional[str] = None
    mcc: Optional[str] = None
    merchant_type: Optional[str] = None
    name: Optional[str] = None
