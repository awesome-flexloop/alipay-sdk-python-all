#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.UserIdentity import UserIdentity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HuanxuTradeOrderRefundModel(AlipayModel):
    identity: Optional[str] = None
    issuer: Optional[str] = None
    payee: Optional[UserIdentity] = None
    payment_id: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_request_no: Optional[str] = None
    remark: Optional[str] = None
    type: Optional[str] = None
