#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InvoiceMailInfoOrderDTO import InvoiceMailInfoOrderDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfsettleprodInvoicemailinfoCreateModel(AlipayModel):
    invoice_mail_info_orde_dto: Optional[InvoiceMailInfoOrderDTO] = None
