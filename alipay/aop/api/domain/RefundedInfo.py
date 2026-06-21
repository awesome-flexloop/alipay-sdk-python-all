#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RefundedInfo(AlipayModel):
    application_no: Optional[str] = None
    evoa_fee_amount: Optional[str] = None
    process_by: Optional[str] = None
    process_date_time: Optional[str] = None
    remark: Optional[str] = None
    service_fee_amount: Optional[str] = None
    status: Optional[str] = None
    voa_no: Optional[str] = None
