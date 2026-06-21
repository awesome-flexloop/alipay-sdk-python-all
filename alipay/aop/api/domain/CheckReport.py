#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InspectionReport import InspectionReport
from alipay.aop.api.domain.LaboratoryReport import LaboratoryReport
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CheckReport(AlipayModel):
    data_id: Optional[str] = None
    data_source: Optional[str] = None
    hospital_name: Optional[str] = None
    hospital_org_id: Optional[str] = None
    inspection_report: Optional[InspectionReport] = None
    laboratory_report: Optional[LaboratoryReport] = None
    report_id: Optional[str] = None
    report_name: Optional[str] = None
    report_time: Optional[str] = None
    report_type: Optional[str] = None
