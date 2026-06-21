#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryCareertrainingExamDeleteModel(AlipayModel):
    exam_id: Optional[str] = None
    out_exam_id: Optional[str] = None
