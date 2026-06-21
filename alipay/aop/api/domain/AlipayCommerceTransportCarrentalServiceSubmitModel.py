#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CarRentalMerchantInfo import CarRentalMerchantInfo
from alipay.aop.api.domain.CarRentalStoreInfo import CarRentalStoreInfo
from alipay.aop.api.domain.ExtraInfo import ExtraInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportCarrentalServiceSubmitModel(AlipayModel):
    extra_info: Optional[List[ExtraInfo]] = None
    merchant_info: Optional[CarRentalMerchantInfo] = None
    service_action: Optional[str] = None
    service_description: Optional[str] = None
    service_name: Optional[str] = None
    service_type: Optional[str] = None
    service_url: Optional[str] = None
    store_info: Optional[CarRentalStoreInfo] = None
