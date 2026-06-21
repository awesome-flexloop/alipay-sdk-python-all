#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HealthInspectionReport import HealthInspectionReport
from alipay.aop.api.domain.HealthLaboratoryReport import HealthLaboratoryReport
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HealthReport(AlipayModel):
    age: Optional[str] = None
    data_id: Optional[str] = None
    data_source: Optional[str] = None
    file_type: Optional[str] = None
    file_url: Optional[str] = None
    hospital_name: Optional[str] = None
    hospital_org_id: Optional[str] = None
    inspection_report_list: Optional[List[HealthInspectionReport]] = None
    laboratory_report_list: Optional[List[HealthLaboratoryReport]] = None
    memo: Optional[str] = None
    report_id: Optional[str] = None
    report_name: Optional[str] = None
    report_time: Optional[str] = None
