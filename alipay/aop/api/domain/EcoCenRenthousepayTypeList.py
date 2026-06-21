#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EcoRenthouseOtherAmount import EcoRenthouseOtherAmount
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcoCenRenthousepayTypeList(AlipayModel):
    foregift_amount: Optional[str] = None
    max_amount: Optional[str] = None
    max_deposit_amount: Optional[str] = None
    other_amount: Optional[List[EcoRenthouseOtherAmount]] = None
    pay_type: Optional[str] = None
    room_amount: Optional[str] = None
