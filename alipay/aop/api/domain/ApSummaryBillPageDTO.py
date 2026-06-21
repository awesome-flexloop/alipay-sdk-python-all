#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ApSummaryBillResponseDTO import ApSummaryBillResponseDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApSummaryBillPageDTO(AlipayModel):
    current_page: Optional[str] = None
    datas: Optional[ApSummaryBillResponseDTO] = None
    page_size: Optional[str] = None
    total_count: Optional[str] = None
