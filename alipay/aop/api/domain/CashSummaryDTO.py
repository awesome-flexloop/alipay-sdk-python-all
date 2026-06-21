#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CashSummaryDTO(AlipayModel):
    biz_code: Optional[str] = None
    biz_document_no: Optional[str] = None
    pay_fail_amount: Optional[str] = None
    pay_success_amount: Optional[str] = None
    related_document_no: Optional[str] = None
    total_amount: Optional[str] = None
