#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcTransAccountWithdrawModel(AlipayModel):
    account_book_id: Optional[str] = None
    amount: Optional[str] = None
    enterprise_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    remark: Optional[str] = None
