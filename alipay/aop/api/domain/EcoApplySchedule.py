#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcoApplySchedule(AlipayModel):
    audit_comment: Optional[str] = None
    audit_time: Optional[str] = None
    edit_flag: Optional[str] = None
    order_no: Optional[str] = None
    order_num: Optional[str] = None
    status: Optional[str] = None
    status_desc: Optional[str] = None
    step: Optional[str] = None
    step_desc: Optional[str] = None
