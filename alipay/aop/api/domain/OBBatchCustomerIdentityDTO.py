#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OBCompanyDTO import OBCompanyDTO
from alipay.aop.api.domain.OBPersonalDTO import OBPersonalDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OBBatchCustomerIdentityDTO(AlipayModel):
    company: Optional[OBCompanyDTO] = None
    passport_id: Optional[str] = None
    personal: Optional[OBPersonalDTO] = None
