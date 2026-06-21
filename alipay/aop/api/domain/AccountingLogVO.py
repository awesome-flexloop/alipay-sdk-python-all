#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccountingLogVO(AlipayModel):
    account_no: Optional[str] = None
    account_type: Optional[str] = None
    action: Optional[str] = None
    balance: Optional[str] = None
    log_id: Optional[str] = None
    order_no: Optional[str] = None
    other_account: Optional[str] = None
    out_request_no: Optional[str] = None
    trans_amount: Optional[str] = None
    trans_dt: Optional[str] = None
    trans_memo: Optional[str] = None
