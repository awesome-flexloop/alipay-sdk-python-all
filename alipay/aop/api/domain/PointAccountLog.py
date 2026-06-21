#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PointAccountLog(AlipayModel):
    account_log_id: Optional[str] = None
    balance: Optional[str] = None
    order_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    point_amount: Optional[str] = None
    sub_trans_code: Optional[str] = None
    sub_trans_code_cn: Optional[str] = None
    trans_code: Optional[str] = None
    trans_date: Optional[str] = None
    trans_memo: Optional[str] = None
