#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.UserIdentity import UserIdentity
from alipay.aop.api.domain.UserIdentityExt import UserIdentityExt
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessPaymenthubRefundModel(AlipayModel):
    payee: Optional[UserIdentity] = None
    payee_ext: Optional[UserIdentityExt] = None
    payment_id: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_request_no: Optional[str] = None
    remark: Optional[str] = None
