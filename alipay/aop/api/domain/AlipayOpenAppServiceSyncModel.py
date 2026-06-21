#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ServiceAddressSimpleVO import ServiceAddressSimpleVO
from alipay.aop.api.domain.ServiceAttributeSimpleVO import ServiceAttributeSimpleVO
from alipay.aop.api.domain.ServiceContactSimpleVO import ServiceContactSimpleVO
from alipay.aop.api.domain.ServiceRegionSimpleVO import ServiceRegionSimpleVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppServiceSyncModel(AlipayModel):
    address: Optional[List[ServiceAddressSimpleVO]] = None
    attributes: Optional[ServiceAttributeSimpleVO] = None
    biz_id: Optional[str] = None
    category_id: Optional[str] = None
    date_timestamp: Optional[str] = None
    granularity_type: Optional[str] = None
    logo: Optional[str] = None
    region: Optional[List[ServiceRegionSimpleVO]] = None
    service_app_id: Optional[str] = None
    service_contact: Optional[List[ServiceContactSimpleVO]] = None
    service_name: Optional[str] = None
    simple_desc: Optional[str] = None
    spec_code: Optional[str] = None
    url: Optional[str] = None
