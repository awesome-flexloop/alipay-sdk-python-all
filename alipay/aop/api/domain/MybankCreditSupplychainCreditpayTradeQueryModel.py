#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Member import Member
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainCreditpayTradeQueryModel(AlipayModel):
    buyer: Optional[Member] = None
    channel_tag: Optional[str] = None
    trace_id: Optional[str] = None
    trade_no: Optional[str] = None
