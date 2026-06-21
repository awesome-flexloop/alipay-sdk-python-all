#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InvoiceTitle import InvoiceTitle
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseInvoiceApplyModel(AlipayModel):
    invoice_title: Optional[InvoiceTitle] = None
    order_no_list: Optional[str] = None
