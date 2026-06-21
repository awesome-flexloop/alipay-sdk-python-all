#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantConfigRequest(AlipayModel):
    banner_app_id: Optional[str] = None
    banner_image_url: Optional[str] = None
    banner_page: Optional[str] = None
    banner_web_url: Optional[str] = None
    jump_app_id: Optional[str] = None
    jump_page: Optional[str] = None
    jump_web_url: Optional[str] = None
    merchant_contact: Optional[str] = None
    merchant_id: Optional[str] = None
    merchant_logo: Optional[str] = None
    merchant_name: Optional[str] = None
