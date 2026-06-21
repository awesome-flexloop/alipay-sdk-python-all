#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InputInvoiceCallbackOpenApiOrder(AlipayModel):
    error_info: Optional[str] = None
    invoice_id: Optional[str] = None
    mq_key: Optional[str] = None
    notify_succeeded: Optional[str] = None
