#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateNceeApplySyncModel(AlipayModel):
    batch: Optional[str] = None
    course: Optional[str] = None
    interested_major_num: Optional[str] = None
    interested_school_num: Optional[str] = None
    one_key_support: Optional[str] = None
    province_code: Optional[str] = None
    purpose_form_num: Optional[str] = None
    rank: Optional[str] = None
    report_num: Optional[str] = None
    score: Optional[str] = None
    selected_num: Optional[str] = None
    subject: Optional[str] = None
    total_num: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
    year: Optional[str] = None
