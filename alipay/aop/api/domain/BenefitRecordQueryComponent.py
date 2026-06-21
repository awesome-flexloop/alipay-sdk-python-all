#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitRecordQueryComponent(AlipayModel):
    end_query_date: Optional[str] = None
    ldp_code: Optional[str] = None
    page_index: Optional[str] = None
    page_size: Optional[str] = None
    source: Optional[str] = None
    start_query_date: Optional[str] = None
