#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcCreditApproveModel(AlipayModel):
    apply_serial_no: Optional[str] = None
    apply_time: Optional[str] = None
    available_limit: Optional[str] = None
    capital_limit: Optional[str] = None
    enterprise_id: Optional[str] = None
    expiration_date: Optional[str] = None
    out_request_no: Optional[str] = None
    rejected_reason: Optional[str] = None
    result: Optional[str] = None
