#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AppAttribute import AppAttribute
from alipay.aop.api.domain.ServiceUrl import ServiceUrl
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppAppcontentFunctionModifyModel(AlipayModel):
    area_codes: Optional[str] = None
    category_attributes: Optional[List[AppAttribute]] = None
    category_ids: Optional[str] = None
    icon: Optional[str] = None
    key_words: Optional[str] = None
    service_code: Optional[str] = None
    service_name: Optional[str] = None
    service_time_end: Optional[str] = None
    service_time_start: Optional[str] = None
    service_urls: Optional[List[ServiceUrl]] = None
    short_desc: Optional[str] = None
