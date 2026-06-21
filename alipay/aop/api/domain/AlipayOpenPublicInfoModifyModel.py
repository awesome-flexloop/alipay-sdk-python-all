#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicInfoModifyModel(AlipayModel):
    app_name: Optional[str] = None
    auth_pic: Optional[str] = None
    background_url: Optional[str] = None
    introduction: Optional[str] = None
    license_url: Optional[str] = None
    logo_url: Optional[str] = None
    public_greeting: Optional[str] = None
    shop_pics: Optional[str] = None
