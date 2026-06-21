#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EduPeriodInfo import EduPeriodInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EduSemesterInfo(AlipayModel):
    end_date: Optional[str] = None
    inst_id: Optional[str] = None
    max_week: Optional[str] = None
    modified_time: Optional[str] = None
    operator: Optional[str] = None
    period: Optional[EduPeriodInfo] = None
    semester_desc: Optional[str] = None
    semester_id: Optional[str] = None
    semester_name: Optional[str] = None
    start_date: Optional[str] = None
