#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AmountItem import AmountItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccountVO(AlipayModel):
    account_name: Optional[str] = None
    account_no: Optional[str] = None
    amount_item: Optional[AmountItem] = None
    category: Optional[str] = None
    last_pay_fail: Optional[str] = None
    offical_name: Optional[str] = None
    offical_number: Optional[str] = None
    pay_method: Optional[str] = None
    principal: Optional[str] = None
    status: Optional[str] = None
    type: Optional[str] = None
