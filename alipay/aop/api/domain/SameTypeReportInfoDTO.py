#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SameTypeReportInfoDTO(AlipayModel):
    org_name: Optional[str] = None
    report_id: Optional[str] = None
    report_name: Optional[str] = None
    report_type: Optional[str] = None
    score: Optional[str] = None
    treatment_time: Optional[str] = None
