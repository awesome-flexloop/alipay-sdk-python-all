#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardSubAccountResult(AlipayModel):
    account_belong: Optional[str] = None
    account_no: Optional[str] = None
    amount: Optional[str] = None
    batch_id: Optional[str] = None
    denomination: Optional[str] = None
    effective_date: Optional[str] = None
    recharge_no: Optional[str] = None
    sub_account_no: Optional[str] = None
    user_id: Optional[str] = None
    validate_date: Optional[str] = None
