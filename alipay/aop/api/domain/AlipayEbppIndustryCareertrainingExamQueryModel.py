#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryCareertrainingExamQueryModel(AlipayModel):
    exam_id: Optional[str] = None
    out_exam_id: Optional[str] = None
