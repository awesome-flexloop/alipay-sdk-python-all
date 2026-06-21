#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationFlowCommissionSubmitModel(AlipayModel):
    commission_price: Optional[str] = None
    commission_ratio: Optional[str] = None
    item_code: Optional[str] = None
    settlement_ratio: Optional[str] = None
