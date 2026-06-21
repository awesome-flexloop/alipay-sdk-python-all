#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InputInvoiceModifyAfterDistributeDTO import InputInvoiceModifyAfterDistributeDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncInvoiceAfterdistributeModifyModel(AlipayModel):
    input_invoice_modify_after_distribute_dto: Optional[InputInvoiceModifyAfterDistributeDTO] = None
