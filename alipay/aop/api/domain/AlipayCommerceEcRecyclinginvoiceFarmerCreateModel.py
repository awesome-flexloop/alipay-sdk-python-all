#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecyclingFarmerItemRequest import RecyclingFarmerItemRequest
from alipay.aop.api.domain.RecyclingProxyRequest import RecyclingProxyRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcRecyclinginvoiceFarmerCreateModel(AlipayModel):
    account_no: Optional[str] = None
    account_type: Optional[str] = None
    cert_no: Optional[str] = None
    farmer_item_list: Optional[List[RecyclingFarmerItemRequest]] = None
    farmer_name: Optional[str] = None
    farmer_type_list: Optional[str] = None
    is_family_master: Optional[str] = None
    recycling_proxy: Optional[RecyclingProxyRequest] = None
