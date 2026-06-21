#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AdUserQualification(AlipayModel):
    approver: Optional[str] = None
    audit_reason: Optional[str] = None
    audit_status: Optional[str] = None
    audit_time: Optional[str] = None
    file_url: Optional[str] = None
    id: Optional[str] = None
    qualification_name: Optional[str] = None
