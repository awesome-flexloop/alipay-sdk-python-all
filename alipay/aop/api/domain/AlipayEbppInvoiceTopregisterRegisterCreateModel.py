#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InvoiceRegisterCreateDTO import InvoiceRegisterCreateDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceTopregisterRegisterCreateModel(AlipayModel):
    create_request: Optional[InvoiceRegisterCreateDTO] = None
