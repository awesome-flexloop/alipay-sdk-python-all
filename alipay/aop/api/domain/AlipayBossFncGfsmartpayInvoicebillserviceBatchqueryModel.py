#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfsmartpayInvoicebillserviceBatchqueryModel(AlipayModel):
    biz_code: Optional[str] = None
    biz_document_nos: Optional[str] = None
    related_document_nos: Optional[str] = None
    test_mode: Optional[str] = None
