#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMarketingDataNearmallQueryModel(AlipayModel):
    app_channel: Optional[str] = None
    city_id: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    product_id: Optional[str] = None
    product_version: Optional[str] = None
    radius: Optional[str] = None
    user_id: Optional[str] = None
    x: Optional[str] = None
    y: Optional[str] = None
