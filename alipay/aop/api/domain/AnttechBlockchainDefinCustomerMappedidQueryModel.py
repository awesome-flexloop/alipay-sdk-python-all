#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainDefinCustomerMappedidQueryModel(AlipayModel):
    biz_product: Optional[str] = None
    id_type: Optional[str] = None
    id_value: Optional[str] = None
