#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryCareertrainingExamBatchqueryModel(AlipayModel):
    city_code: Optional[str] = None
    exam_name: Optional[str] = None
    out_exam_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
