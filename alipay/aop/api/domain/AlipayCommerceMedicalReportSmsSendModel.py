#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalReportSmsSendModel(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    department: Optional[str] = None
    hospital_name: Optional[str] = None
    name: Optional[str] = None
    phone_number: Optional[str] = None
    report_count: Optional[str] = None
    report_ids: Optional[str] = None
    report_issue_time: Optional[str] = None
    report_name: Optional[str] = None
    report_type: Optional[str] = None
    uscc: Optional[str] = None
    visit_time: Optional[str] = None
