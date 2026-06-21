#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BankInfo import BankInfo
from alipay.aop.api.domain.UserIdentity import UserIdentity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HuanxuTradeAccountserviceCardCertifyModel(AlipayModel):
    bank_info: Optional[BankInfo] = None
    certify_request_no: Optional[str] = None
    trade_type: Optional[str] = None
    user_info: Optional[UserIdentity] = None
    user_type: Optional[str] = None
    validate_amount: Optional[str] = None
