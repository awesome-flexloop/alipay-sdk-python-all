#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TrusteeshipAccountBillQueryResponse(AlipayModel):
    account_date: Optional[str] = None
    action: Optional[str] = None
    amount: Optional[str] = None
    balance: Optional[str] = None
    currency: Optional[str] = None
    id: Optional[str] = None
    memo: Optional[str] = None
    trans_dt: Optional[str] = None
    uid: Optional[str] = None
