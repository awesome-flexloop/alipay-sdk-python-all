#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcnyBatchTransferInfo(AlipayModel):
    amount: Optional[str] = None
    fail_reason: Optional[str] = None
    gmt_pay: Optional[str] = None
    memo: Optional[str] = None
    order_no: Optional[str] = None
    out_request_no: Optional[str] = None
    status: Optional[str] = None
