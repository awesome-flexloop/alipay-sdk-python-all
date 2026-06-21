#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OverseasExtendParams import OverseasExtendParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeOverseasSettleModel(AlipayModel):
    amount: Optional[str] = None
    extend_params: Optional[OverseasExtendParams] = None
    foreign_settle_currency: Optional[str] = None
    out_request_no: Optional[str] = None
    trade_no: Optional[str] = None
