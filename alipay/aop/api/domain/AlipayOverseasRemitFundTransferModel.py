#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasRemitFundTransferModel(AlipayModel):
    base_currency: Optional[str] = None
    bc_remit_id: Optional[str] = None
    exchange_rate: Optional[str] = None
    receiver_amount: Optional[str] = None
    receiver_currency: Optional[str] = None
    receiver_mid: Optional[str] = None
    sender_amount: Optional[str] = None
    sender_currency: Optional[str] = None
    sender_mid: Optional[str] = None
