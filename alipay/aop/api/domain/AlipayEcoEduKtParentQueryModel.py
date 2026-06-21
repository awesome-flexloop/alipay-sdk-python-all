#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoEduKtParentQueryModel(AlipayModel):
    child_name: Optional[str] = None
    partner_id: Optional[str] = None
    school_no: Optional[str] = None
    school_pid: Optional[str] = None
    student_code: Optional[str] = None
    student_identify: Optional[str] = None
    user_mobile: Optional[str] = None
