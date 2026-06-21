#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BizInvoiceBillInfoDTO import BizInvoiceBillInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfsmartpaySyncinvoicebillinfoCreateModel(AlipayModel):
    invoice_bill_info_dto: Optional[BizInvoiceBillInfoDTO] = None
    test_mode: Optional[str] = None
