#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BusinessAddressDTO import BusinessAddressDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessContactDTO(AlipayModel):
    contact_address: Optional[BusinessAddressDTO] = None
    contact_email: Optional[str] = None
    contact_mobile: Optional[str] = None
    contact_name: Optional[str] = None
    contact_phone: Optional[str] = None
    contact_position: Optional[str] = None
    contact_type: Optional[str] = None
