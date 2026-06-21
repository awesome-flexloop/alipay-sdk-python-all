#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FundTransferLogResult(AlipayModel):
    amount: Optional[str] = None
    fail_reason: Optional[str] = None
    remark: Optional[str] = None
    source_account: Optional[str] = None
    status: Optional[str] = None
    target_account: Optional[str] = None
    trans_create_time: Optional[str] = None
    trans_date: Optional[str] = None
    type: Optional[str] = None
