#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbOrderFundsVoucherModel(AlipayModel):
    account: Optional[str] = None
    amount: Optional[str] = None
    funds_voucher_no: Optional[str] = None
    gmt_create: Optional[str] = None
    shop_id: Optional[str] = None
    store_id: Optional[str] = None
    trans_type: Optional[str] = None
