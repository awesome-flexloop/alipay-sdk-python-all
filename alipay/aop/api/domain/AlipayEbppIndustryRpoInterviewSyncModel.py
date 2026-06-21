#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryRpoInterviewSyncModel(AlipayModel):
    assessment_digest: Optional[str] = None
    assessment_result: Optional[str] = None
    completed_status: Optional[str] = None
    completed_time: Optional[str] = None
    interview_duration: Optional[str] = None
    interview_no: Optional[str] = None
    interview_score: Optional[str] = None
    interview_status: Optional[str] = None
    report_time: Optional[str] = None
    report_url: Optional[str] = None
