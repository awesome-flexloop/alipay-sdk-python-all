#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechMorseMarketingPayinstCouponSendModel(AlipayModel):
    campaign_id: Optional[str] = None
    encrypt_type: Optional[str] = None
    login_id: Optional[str] = None
    out_request_id: Optional[str] = None
    phone_id: Optional[str] = None
    send_voucher_type: Optional[str] = None
    weixin_id: Optional[str] = None
