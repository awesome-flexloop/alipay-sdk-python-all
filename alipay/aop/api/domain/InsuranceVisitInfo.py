#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsuranceVisitInfo(AlipayModel):
    hospital_name: Optional[str] = None
    medical_type: Optional[str] = None
    visit_date: Optional[str] = None
