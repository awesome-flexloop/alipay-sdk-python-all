#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InvoiceSyncCheckDTO import InvoiceSyncCheckDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncInputInvoiceCheckModel(AlipayModel):
    invoice_sync_check_dto: Optional[InvoiceSyncCheckDTO] = None
