#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TransferAccountBookDetailResult(AlipayModel):
    account: Optional[str] = None
    amount: Optional[str] = None
    biz_desc: Optional[str] = None
    fund_desc: Optional[str] = None
    instruction_id: Optional[str] = None
    memo: Optional[str] = None
    order_no: Optional[str] = None
    service_fee: Optional[str] = None
    status: Optional[str] = None
    sub_type_desc: Optional[str] = None
    trans_dt: Optional[str] = None
    type_desc: Optional[str] = None
