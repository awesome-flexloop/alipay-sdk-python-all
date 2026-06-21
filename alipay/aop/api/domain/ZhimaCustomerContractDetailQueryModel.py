#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerContractDetailQueryModel(AlipayModel):
    contract_no: Optional[str] = None
    offer_no: Optional[str] = None
    principal_id: Optional[str] = None
