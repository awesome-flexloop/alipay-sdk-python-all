#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccountLogItemResult(AlipayModel):
    account_log_id: Optional[str] = None
    alipay_order_no: Optional[str] = None
    balance: Optional[str] = None
    bill_source: Optional[str] = None
    biz_desc: Optional[str] = None
    biz_nos: Optional[str] = None
    biz_orig_no: Optional[str] = None
    complement_info: Optional[str] = None
    direction: Optional[str] = None
    merchant_order_no: Optional[str] = None
    merchant_out_refund_no: Optional[str] = None
    other_account: Optional[str] = None
    store_name: Optional[str] = None
    trans_amount: Optional[str] = None
    trans_dt: Optional[str] = None
    trans_memo: Optional[str] = None
    type: Optional[str] = None
