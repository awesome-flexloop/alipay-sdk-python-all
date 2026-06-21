#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniAppServiceInfo(AlipayModel):
    biz_status: Optional[str] = None
    is_inner: Optional[str] = None
    is_order: Optional[str] = None
    isv_app_id: Optional[str] = None
    mini_app_id: Optional[str] = None
    mini_app_name: Optional[str] = None
    seller_id: Optional[str] = None
    seller_name: Optional[str] = None
    service_code: Optional[str] = None
    service_logo: Optional[str] = None
    service_name: Optional[str] = None
    service_slogan: Optional[str] = None
    show_type: Optional[str] = None
