#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AddressOpenApiDTO import AddressOpenApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignPartyOpenApiDTO(AlipayModel):
    address: Optional[AddressOpenApiDTO] = None
    alipay_account: Optional[str] = None
    corp_type: Optional[str] = None
    email: Optional[str] = None
    identity_id: Optional[str] = None
    party_name: Optional[str] = None
    party_type: Optional[str] = None
    personal_type: Optional[str] = None
