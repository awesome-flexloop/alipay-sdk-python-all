#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreateCustomerRequest import CreateCustomerRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalCustomerCreateModel(AlipayModel):
    create_customer_request: Optional[CreateCustomerRequest] = None
