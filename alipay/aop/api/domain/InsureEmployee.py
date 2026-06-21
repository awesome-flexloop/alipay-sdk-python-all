#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsureEmployee(AlipayModel):
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    employee_card_no: Optional[str] = None
    job: Optional[str] = None
    job_level: Optional[str] = None
    out_employee_id: Optional[str] = None
    phone: Optional[str] = None
