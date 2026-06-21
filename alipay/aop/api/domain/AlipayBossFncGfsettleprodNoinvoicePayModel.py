#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.NoInvoicePayOrder import NoInvoicePayOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfsettleprodNoinvoicePayModel(AlipayModel):
    no_invoice_pay_order: Optional[NoInvoicePayOrder] = None
