#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSceneprodLoanConfirmModel(AlipayModel):
    apply_no: Optional[str] = None
    approve_result: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    fin_order_no: Optional[str] = None
    refuse_code: Optional[str] = None
    refuse_reason: Optional[str] = None
    remark: Optional[str] = None
    request_id: Optional[str] = None
