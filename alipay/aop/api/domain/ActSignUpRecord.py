#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActSignUpRecord(AlipayModel):
    activity_code: Optional[str] = None
    activity_round_end_time: Optional[str] = None
    activity_round_start_time: Optional[str] = None
    activity_user_end_time: Optional[str] = None
    activity_user_start_time: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    id: Optional[str] = None
    round_id: Optional[str] = None
    status: Optional[str] = None
    subject_id: Optional[str] = None
    subject_type: Optional[str] = None
