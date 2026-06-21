#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportChargerPubapipayNotifyModel(AlipayModel):
    open_id: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_status: Optional[str] = None
    start_charge_seq: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
