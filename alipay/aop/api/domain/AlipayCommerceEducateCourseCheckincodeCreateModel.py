#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateCourseCheckincodeCreateModel(AlipayModel):
    automatic_refresh: Optional[str] = None
    course_id: Optional[str] = None
    course_rule_id: Optional[str] = None
    course_rule_name: Optional[str] = None
    enable_course_rule: Optional[str] = None
    end_check_in: Optional[str] = None
    inst_id: Optional[str] = None
    manual_close: Optional[str] = None
    refresh_qr_code_frequency: Optional[str] = None
    roster_id: Optional[str] = None
    rule_id: Optional[str] = None
    status: Optional[str] = None
