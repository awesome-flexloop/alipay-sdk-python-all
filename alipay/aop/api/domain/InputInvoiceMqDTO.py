#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InputInvoiceCheckResponse import InputInvoiceCheckResponse
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InputInvoiceMqDTO(AlipayModel):
    error_code: Optional[str] = None
    error_msg: Optional[str] = None
    id: Optional[str] = None
    input_invoice_dto: Optional[InputInvoiceCheckResponse] = None
    invoice_code: Optional[str] = None
    invoice_no: Optional[str] = None
    mq_key: Optional[str] = None
    process_result: Optional[str] = None
    process_type: Optional[str] = None
    related_order: Optional[str] = None
    task_id: Optional[str] = None
