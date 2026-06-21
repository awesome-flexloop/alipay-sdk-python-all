#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OfferObject(AlipayModel):
    app_code: Optional[str] = None
    category_code: Optional[str] = None
    city_code: Optional[str] = None
    displayapp_id: Optional[str] = None
    displayapp_memo: Optional[str] = None
    displayapp_name: Optional[str] = None
    displayapp_status: Optional[str] = None
    displayapp_url: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    logo_url: Optional[str] = None
    service_url: Optional[str] = None
