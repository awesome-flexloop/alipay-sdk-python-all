#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseResourcepackageOpenCreateandpayModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    auto_renew: Optional[str] = None
    biz_app_id: Optional[str] = None
    coupon_codes: Optional[str] = None
    env_description: Optional[str] = None
    env_name: Optional[str] = None
    open_id: Optional[str] = None
    purchase_month: Optional[str] = None
    region: Optional[str] = None
    spec_code: Optional[str] = None
