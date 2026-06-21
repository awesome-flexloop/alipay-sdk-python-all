#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationCreditphoneOnlineadvanceresultNotifyModel(AlipayModel):
    alipay_online_advance_pay_order_no: Optional[str] = None
    inst_pay_order_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    trade_amount: Optional[str] = None
    trade_finish_time: Optional[str] = None
    trade_no: Optional[str] = None
