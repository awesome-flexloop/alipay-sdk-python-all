#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SupervisionBillInfo(AlipayModel):
    amount: Optional[str] = None
    currency: Optional[str] = None
    order_no: Optional[str] = None
    payee_card_name: Optional[str] = None
    payee_card_no: Optional[str] = None
    payer_card_name: Optional[str] = None
    payer_card_no: Optional[str] = None
    remark: Optional[str] = None
    vostro_time: Optional[str] = None
