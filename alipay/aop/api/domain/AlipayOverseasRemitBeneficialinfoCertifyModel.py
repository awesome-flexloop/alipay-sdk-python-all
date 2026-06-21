#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasRemitBeneficialinfoCertifyModel(AlipayModel):
    chinese_full_name: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    logon_id: Optional[str] = None
    middle_name: Optional[str] = None
    order_amount: Optional[str] = None
    order_currency: Optional[str] = None
    receiver_mid: Optional[str] = None
    sender_mid: Optional[str] = None
