#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditBankCredit(AlipayModel):
    course_name: Optional[str] = None
    course_property: Optional[str] = None
    course_result_code: Optional[str] = None
    course_score: Optional[str] = None
    course_season: Optional[str] = None
    course_subject: Optional[str] = None
    course_year: Optional[str] = None
    credit: Optional[str] = None
    credit_hour: Optional[str] = None
    credit_outer_id: Optional[str] = None
    experience_time: Optional[str] = None
    inst_name: Optional[str] = None
    learning_stage: Optional[str] = None
