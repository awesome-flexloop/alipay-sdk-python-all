#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceSendOpenModel import InvoiceSendOpenModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceInfoSendModel(AlipayModel):
    invoice_info_list: Optional[List[InvoiceSendOpenModel]] = None
    m_short_name: Optional[str] = None
    sub_m_short_name: Optional[str] = None
