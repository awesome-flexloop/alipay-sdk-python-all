#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryCareertrainingExamSyncModel(AlipayModel):
    exam_id: Optional[str] = None
    exam_status: Optional[str] = None
