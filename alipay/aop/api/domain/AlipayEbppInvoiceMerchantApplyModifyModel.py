#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MerchantInvoiceUKDTO import MerchantInvoiceUKDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceMerchantApplyModifyModel(AlipayModel):
    apply_id: Optional[str] = None
    apply_result_memo: Optional[str] = None
    apply_status: Optional[str] = None
    attach_invoices: Optional[List[MerchantInvoiceUKDTO]] = None
    batch_id: Optional[str] = None
