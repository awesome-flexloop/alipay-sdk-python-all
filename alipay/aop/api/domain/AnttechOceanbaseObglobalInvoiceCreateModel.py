#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FxiaokeCreateInvoiceRequest import FxiaokeCreateInvoiceRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalInvoiceCreateModel(AlipayModel):
    fxiaoke_create_invoice_request: Optional[FxiaokeCreateInvoiceRequest] = None
