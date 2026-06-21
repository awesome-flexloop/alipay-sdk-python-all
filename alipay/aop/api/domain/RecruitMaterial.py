#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecruitMaterial(AlipayModel):
    data: Optional[str] = None
    description: Optional[str] = None
    material_audit_info: Optional[str] = None
    name: Optional[str] = None
    subject_id: Optional[str] = None
