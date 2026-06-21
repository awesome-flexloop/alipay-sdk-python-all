#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EduCheckInRuleConfig import EduCheckInRuleConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EduCourseCheckInRule(AlipayModel):
    automatic_refresh: Optional[str] = None
    course_desc: Optional[str] = None
    course_id: Optional[str] = None
    course_name: Optional[str] = None
    course_rule_id: Optional[str] = None
    course_rule_name: Optional[str] = None
    day_of_week: Optional[str] = None
    edu_check_in_rule: Optional[EduCheckInRuleConfig] = None
    enable_course_rule: Optional[str] = None
    inst_id: Optional[str] = None
    manual_close: Optional[str] = None
    period_no_list: Optional[str] = None
    refresh_qr_code_frequency: Optional[str] = None
    semester_desc: Optional[str] = None
    semester_id: Optional[str] = None
    semester_name: Optional[str] = None
    week_list: Optional[str] = None
