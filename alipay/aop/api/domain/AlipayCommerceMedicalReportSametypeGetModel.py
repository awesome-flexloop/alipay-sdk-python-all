#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ReportInfoDTO import ReportInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalReportSametypeGetModel(AlipayModel):
    main_report: Optional[ReportInfoDTO] = None
    other_reports: Optional[List[ReportInfoDTO]] = None
