#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalHospitalReportList(AlipayModel):
    report_date: Optional[str] = None
    report_desc: Optional[str] = None
    report_link: Optional[str] = None
    report_name: Optional[str] = None
    report_type: Optional[str] = None
