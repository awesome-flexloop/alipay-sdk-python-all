#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CateringMerchantInfo import CateringMerchantInfo
from alipay.aop.api.domain.CateringServiceScopeInfo import CateringServiceScopeInfo
from alipay.aop.api.domain.CateringStoreInfo import CateringStoreInfo
from alipay.aop.api.domain.ExtraInfo import ExtraInfo
from alipay.aop.api.domain.ServiceBusinessHours import ServiceBusinessHours
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationIsvServiceSubmitModel(AlipayModel):
    extra_info: Optional[List[ExtraInfo]] = None
    merchant_info: Optional[CateringMerchantInfo] = None
    service_business_hours: Optional[List[ServiceBusinessHours]] = None
    service_description: Optional[str] = None
    service_name: Optional[str] = None
    service_scope_info: Optional[CateringServiceScopeInfo] = None
    service_status: Optional[str] = None
    service_sub_type: Optional[str] = None
    service_type: Optional[str] = None
    service_url: Optional[str] = None
    store_info: Optional[CateringStoreInfo] = None
