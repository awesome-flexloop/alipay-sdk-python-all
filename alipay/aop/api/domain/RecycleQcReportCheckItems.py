#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleQcReportCheckItem import RecycleQcReportCheckItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleQcReportCheckItems(AlipayModel):
    attr_name: Optional[str] = None
    items: Optional[List[RecycleQcReportCheckItem]] = None
    question_code: Optional[str] = None
    question_type: Optional[str] = None
    template_type: Optional[str] = None
