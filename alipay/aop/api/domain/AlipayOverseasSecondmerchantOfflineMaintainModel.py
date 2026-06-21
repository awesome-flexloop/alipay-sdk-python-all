#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasSecondmerchantOfflineMaintainModel(AlipayModel):
    contact_email: Optional[str] = None
    contact_no: Optional[str] = None
    cs_email: Optional[str] = None
    cs_no: Optional[str] = None
    external_storefront_photo: Optional[str] = None
    internal_store_photo: Optional[str] = None
    register_address: Optional[str] = None
    register_country: Optional[str] = None
    registration_no: Optional[str] = None
    representative_id: Optional[str] = None
    representative_name: Optional[str] = None
    representative_nationality: Optional[str] = None
    secondary_merchant_id: Optional[str] = None
    secondary_merchant_name: Optional[str] = None
    secondary_merchant_type: Optional[str] = None
    settlement_no: Optional[str] = None
    shareholder_id: Optional[str] = None
    shareholder_name: Optional[str] = None
    shareholder_nationality: Optional[str] = None
    store_address: Optional[str] = None
    store_city: Optional[str] = None
    store_country: Optional[str] = None
    store_id: Optional[str] = None
    store_industry: Optional[str] = None
    store_name: Optional[str] = None
