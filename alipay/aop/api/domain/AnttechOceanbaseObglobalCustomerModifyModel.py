#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.UpdateCustomerRequest import UpdateCustomerRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalCustomerModifyModel(AlipayModel):
    update_customer_request: Optional[UpdateCustomerRequest] = None
