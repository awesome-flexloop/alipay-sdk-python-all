#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InvoicePDFSynModel import InvoicePDFSynModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceSyncSimpleSendModel(AlipayModel):
    invoice_info: Optional[InvoicePDFSynModel] = None
    m_short_name: Optional[str] = None
    sub_m_short_name: Optional[str] = None
