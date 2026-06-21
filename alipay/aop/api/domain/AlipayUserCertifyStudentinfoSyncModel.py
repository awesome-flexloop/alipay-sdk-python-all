#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCertifyStudentinfoSyncModel(AlipayModel):
    cert_no: Optional[str] = None
    education_level: Optional[str] = None
    entry_date: Optional[str] = None
    graduation_date: Optional[str] = None
    name: Optional[str] = None
    school_name: Optional[str] = None
    user_id: Optional[str] = None
