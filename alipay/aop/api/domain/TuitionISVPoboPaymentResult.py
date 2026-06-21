#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TuitionISVPoboImageDTO import TuitionISVPoboImageDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TuitionISVPoboPaymentResult(AlipayModel):
    payment_id: Optional[str] = None
    proof_list: Optional[List[TuitionISVPoboImageDTO]] = None
    reason: Optional[str] = None
    status: Optional[str] = None
