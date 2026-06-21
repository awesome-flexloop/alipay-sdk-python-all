#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseResourcepackageFrompostpaidCreateandpayModel(AlipayModel):
    auto_renew: Optional[str] = None
    biz_app_id: Optional[str] = None
    biz_env_id: Optional[str] = None
    coupon_codes: Optional[str] = None
    purchase_month: Optional[str] = None
    spec_code: Optional[str] = None
