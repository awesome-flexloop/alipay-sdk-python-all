#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcEnterpriseAddressModifyModel(AlipayModel):
    account_id: Optional[str] = None
    address: Optional[str] = None
    address_id: Optional[str] = None
    agreement_no: Optional[str] = None
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    community: Optional[str] = None
    enterprise_id: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    mark: Optional[str] = None
    poi_id: Optional[str] = None
    status: Optional[str] = None
