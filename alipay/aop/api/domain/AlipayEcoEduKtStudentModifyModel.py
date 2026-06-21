#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.UserDetails import UserDetails
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoEduKtStudentModifyModel(AlipayModel):
    child_name: Optional[str] = None
    isv_pid: Optional[str] = None
    school_no: Optional[str] = None
    school_pid: Optional[str] = None
    status: Optional[str] = None
    student_code: Optional[str] = None
    student_identify: Optional[str] = None
    student_no: Optional[str] = None
    users: Optional[List[UserDetails]] = None
