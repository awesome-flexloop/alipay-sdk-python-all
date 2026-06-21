#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ErrorInfoDTO import ErrorInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InputInvoiceCallbackOpenApiDTO(AlipayModel):
    callback_type: Optional[str] = None
    error_info_dto: Optional[ErrorInfoDTO] = None
    invoice_id: Optional[str] = None
    mq_key: Optional[str] = None
    notify_succeeded: Optional[str] = None
    platform_code: Optional[str] = None
    request_no: Optional[str] = None
