#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenCertifyMerchantConfig(AlipayModel):
    auth_scope: Optional[str] = None
    auth_type: Optional[str] = None
    face_reserve_strategy: Optional[str] = None
    facial_picture_level: Optional[str] = None
    linked_merchant_app_id: Optional[str] = None
    linked_merchant_logo_url: Optional[str] = None
    linked_merchant_name: Optional[str] = None
    out_put_facial_picture: Optional[str] = None
    return_url: Optional[str] = None
