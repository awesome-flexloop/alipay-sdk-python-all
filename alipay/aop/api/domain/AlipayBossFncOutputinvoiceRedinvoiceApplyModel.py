#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OutputInvoiceRedApplyVO import OutputInvoiceRedApplyVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncOutputinvoiceRedinvoiceApplyModel(AlipayModel):
    output_invoice_red_apply: Optional[OutputInvoiceRedApplyVO] = None
