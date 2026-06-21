#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcgReportDatail(AlipayModel):
    age: Optional[str] = None
    check_result: Optional[str] = None
    gender: Optional[str] = None
    hospital_code: Optional[str] = None
    hospital_name: Optional[str] = None
    pic_type: Optional[str] = None
    report_id: Optional[str] = None
    report_name: Optional[str] = None
    report_time: Optional[str] = None
    report_type: Optional[str] = None
    report_upload_time: Optional[str] = None
    report_url: Optional[str] = None
