#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Member import Member
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainCreditpayBillQueryModel(AlipayModel):
    bill_no: Optional[str] = None
    buyer: Optional[Member] = None
    channel_tag: Optional[str] = None
    trace_id: Optional[str] = None
