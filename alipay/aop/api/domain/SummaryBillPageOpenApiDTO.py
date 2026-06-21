#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SummaryBillOpenApiDTO import SummaryBillOpenApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SummaryBillPageOpenApiDTO(AlipayModel):
    current_page: Optional[str] = None
    datas: Optional[List[SummaryBillOpenApiDTO]] = None
    page_size: Optional[str] = None
    total_count: Optional[str] = None
