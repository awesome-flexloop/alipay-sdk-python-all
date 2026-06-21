#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAipayAgentPaymentVerifyModel(AlipayModel):
    client_session: Optional[str] = None
    payment_proof: Optional[str] = None
    trade_no: Optional[str] = None
