#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeBillRepayQueryModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    auth_ar_no: Optional[str] = None
    open_id: Optional[str] = None
    repay_request_no: Optional[str] = None
