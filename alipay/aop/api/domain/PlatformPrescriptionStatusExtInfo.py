#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PlatformPrescriptionStatusExtInfo(AlipayModel):
    audit_fail_reason: Optional[str] = None
    audit_pharmacist_name: Optional[str] = None
    audit_time: Optional[str] = None
    out_audit_pharmacist_id: Optional[str] = None
