#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InvoiceOperateParam import InvoiceOperateParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfsettleprodInvoiceDeleteModel(AlipayModel):
    invoice_operate_param: Optional[InvoiceOperateParam] = None
