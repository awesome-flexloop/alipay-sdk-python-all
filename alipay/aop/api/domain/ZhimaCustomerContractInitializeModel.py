#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerContractInitializeModel(AlipayModel):
    contract_file: Optional[str] = None
    contract_name: Optional[str] = None
    product_code: Optional[str] = None
