#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BankOrderInfo import BankOrderInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcCreditWithdrawSyncModel(AlipayModel):
    alipay_pay_no: Optional[str] = None
    enterprise_id: Optional[str] = None
    ext_info: Optional[BankOrderInfo] = None
    fail_reason: Optional[str] = None
    out_biz_no: Optional[str] = None
    result: Optional[str] = None
