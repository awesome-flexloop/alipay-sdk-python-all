#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DoctorAccountingResponse(AlipayModel):
    doctor_accounting_detail_no: Optional[str] = None
    event_flow_no: Optional[str] = None
