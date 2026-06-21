#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class YLBTransDetailInfo(AlipayModel):
    amount: Optional[str] = None
    biz_no: Optional[str] = None
    memo: Optional[str] = None
    trans_account_date: Optional[str] = None
    trans_date: Optional[str] = None
    trans_name: Optional[str] = None
    trans_status: Optional[str] = None
    trans_type: Optional[str] = None
