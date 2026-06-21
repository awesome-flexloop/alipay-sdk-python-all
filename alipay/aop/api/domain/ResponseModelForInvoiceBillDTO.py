#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceBillDTO import InvoiceBillDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ResponseModelForInvoiceBillDTO(AlipayModel):
    data: Optional[List[InvoiceBillDTO]] = None
    error_code: Optional[str] = None
    error_detail_info: Optional[str] = None
    error_msg: Optional[str] = None
    success: Optional[str] = None
