#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreditTradePayBusinessParams import CreditTradePayBusinessParams
from alipay.aop.api.domain.CreditTradePayExtendParams import CreditTradePayExtendParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeCreditPayModel(AlipayModel):
    auth_code: Optional[str] = None
    body: Optional[str] = None
    business_params: Optional[CreditTradePayBusinessParams] = None
    extend_params: Optional[CreditTradePayExtendParams] = None
    out_trade_no: Optional[str] = None
    subject: Optional[str] = None
    time_expire: Optional[str] = None
    timeout_express: Optional[str] = None
    total_amount: Optional[str] = None
