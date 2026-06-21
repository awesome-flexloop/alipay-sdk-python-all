#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanRepayDetailQueryModel(AlipayModel):
    apply_receipt_no: Optional[str] = None
    end_date: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_request_no: Optional[str] = None
    start_date: Optional[str] = None
