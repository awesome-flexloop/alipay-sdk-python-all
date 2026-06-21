#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Member import Member
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainPrepaymentCancelModel(AlipayModel):
    buyer: Optional[Member] = None
    prepay_apply_no: Optional[str] = None
    request_id: Optional[str] = None
