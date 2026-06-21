#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IndrISVAddressDTO import IndrISVAddressDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndrISVUserDTO(AlipayModel):
    address: Optional[IndrISVAddressDTO] = None
    email: Optional[str] = None
    first_name: Optional[str] = None
    full_name: Optional[str] = None
    identity_card_number: Optional[str] = None
    identity_type: Optional[str] = None
    last_name: Optional[str] = None
    native_full_name: Optional[str] = None
    phone_area_code: Optional[str] = None
    phone_country: Optional[str] = None
    phone_number: Optional[str] = None
