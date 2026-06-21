#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeIndfinsolCreditQueryModel(AlipayModel):
    bank_card_token: Optional[str] = None
    biz_type: Optional[str] = None
