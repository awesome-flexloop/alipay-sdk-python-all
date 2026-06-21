#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubTestDesensitive(AlipayModel):
    email: Optional[str] = None
    email_list: Optional[str] = None
    is_student: Optional[str] = None
    is_student_list: Optional[str] = None
    school: Optional[str] = None
