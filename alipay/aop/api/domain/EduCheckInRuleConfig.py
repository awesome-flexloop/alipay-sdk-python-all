#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EduCheckInRuleConfigExt import EduCheckInRuleConfigExt
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EduCheckInRuleConfig(AlipayModel):
    course_config_ext: Optional[EduCheckInRuleConfigExt] = None
    enable_status: Optional[str] = None
    end_time: Optional[str] = None
    frequency_type: Optional[str] = None
    inst_id: Optional[str] = None
    picture_check: Optional[str] = None
    place_check: Optional[str] = None
    radius: Optional[str] = None
    rule_id: Optional[str] = None
    rule_name: Optional[str] = None
    rule_type: Optional[str] = None
    start_time: Optional[str] = None
    week_day_list: Optional[str] = None
