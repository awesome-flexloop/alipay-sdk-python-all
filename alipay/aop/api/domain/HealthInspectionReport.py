#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HealthInspectionReport(AlipayModel):
    age: Optional[str] = None
    dino: Optional[str] = None
    gender: Optional[str] = None
    inspect_project: Optional[str] = None
    inspect_url: Optional[str] = None
    item_name: Optional[str] = None
    report_sub_sub_type: Optional[str] = None
    report_sub_type: Optional[str] = None
    result: Optional[str] = None
