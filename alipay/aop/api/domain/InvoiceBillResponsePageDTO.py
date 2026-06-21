#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InvoiceBillResponseDTO import InvoiceBillResponseDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceBillResponsePageDTO(AlipayModel):
    current_page: Optional[str] = None
    datas: Optional[InvoiceBillResponseDTO] = None
    page_size: Optional[str] = None
    total_count: Optional[str] = None
