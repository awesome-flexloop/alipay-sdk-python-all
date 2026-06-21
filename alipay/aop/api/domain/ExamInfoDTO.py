#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExamInfoDTO(AlipayModel):
    certificate_issue_date: Optional[str] = None
    certificate_level: Optional[str] = None
    certificate_status: Optional[str] = None
    college_exam_enrollment_id: Optional[str] = None
    exam_end_time: Optional[str] = None
    exam_start_time: Optional[str] = None
    passport_id: Optional[str] = None
    year_of_birth: Optional[str] = None
