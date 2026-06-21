#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryCareertrainingNewcourseBatchqueryModel(AlipayModel):
    city_code: Optional[str] = None
    course_id: Optional[str] = None
    course_name: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
