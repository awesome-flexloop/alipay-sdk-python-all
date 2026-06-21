#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GradeDiscountPoint import GradeDiscountPoint
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitGradePoint(AlipayModel):
    benefit_id: Optional[str] = None
    grade_points: Optional[List[GradeDiscountPoint]] = None
    original_point: Optional[str] = None
    own_grades: Optional[str] = None
