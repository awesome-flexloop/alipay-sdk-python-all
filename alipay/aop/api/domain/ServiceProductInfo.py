#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ServiceProductAbilityInfo import ServiceProductAbilityInfo
from alipay.aop.api.domain.ServiceProductPreviewInfo import ServiceProductPreviewInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceProductInfo(AlipayModel):
    service_desc: Optional[str] = None
    service_expense_sub_type: Optional[str] = None
    service_expense_sub_type_name: Optional[str] = None
    service_id: Optional[str] = None
    service_name: Optional[str] = None
    service_order_model: Optional[str] = None
    service_point: Optional[str] = None
    service_preview_urls: Optional[List[ServiceProductPreviewInfo]] = None
    service_product_ability_info: Optional[List[ServiceProductAbilityInfo]] = None
    service_publish_id: Optional[str] = None
    service_publish_name: Optional[str] = None
    service_publish_type: Optional[str] = None
    service_sign_type: Optional[str] = None
    service_status: Optional[str] = None
    service_type: Optional[str] = None
