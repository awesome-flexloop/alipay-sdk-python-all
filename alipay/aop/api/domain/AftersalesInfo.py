#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AftersalesInfo(AlipayModel):
    aftersales_id: Optional[str] = None
    aftersales_status: Optional[str] = None
    card_id: Optional[str] = None
    consult_damages_cash: Optional[str] = None
    consult_refund_cash: Optional[str] = None
    create_time: Optional[str] = None
    damages_cash: Optional[str] = None
    desc: Optional[str] = None
    proofs: Optional[str] = None
    reason: Optional[str] = None
    signed_order_agreement: Optional[str] = None
