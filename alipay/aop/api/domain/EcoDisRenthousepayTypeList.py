#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EcoRenthouseOtherAmount import EcoRenthouseOtherAmount
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcoDisRenthousepayTypeList(AlipayModel):
    foregift_amount: Optional[str] = None
    lease_term: Optional[str] = None
    other_amount: Optional[List[EcoRenthouseOtherAmount]] = None
    pay_type: Optional[str] = None
    room_amount: Optional[str] = None
    service_amount: Optional[str] = None
    service_type: Optional[str] = None
