#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMessageEntity(AlipayModel):
    alipay_user_id: Optional[str] = None
    app_code: Optional[str] = None
    certificate_number: Optional[str] = None
    certificate_type: Optional[str] = None
    certificate_username: Optional[str] = None
    city_code: Optional[str] = None
    ext_info: Optional[str] = None
    industry_type: Optional[str] = None
    mobile: Optional[str] = None
    msg_type: Optional[str] = None
    open_id: Optional[str] = None
    target_url: Optional[str] = None
    uuid: Optional[str] = None
