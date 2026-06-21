#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ReportBasicInfo import ReportBasicInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainDefinInsuranceReportCreateModel(AlipayModel):
    business_code: Optional[str] = None
    parm: Optional[str] = None
    platform_access_type: Optional[str] = None
    platform_code: Optional[str] = None
    product_code: Optional[str] = None
    report_basic_info: Optional[ReportBasicInfo] = None
    report_subject_information: Optional[str] = None
    trade_no: Optional[str] = None
