#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CraftsmanSubAssessment import CraftsmanSubAssessment
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CraftsmanAssessment(AlipayModel):
    sub_assessments: Optional[List[CraftsmanSubAssessment]] = None
    total_no: Optional[str] = None
    total_score: Optional[str] = None
