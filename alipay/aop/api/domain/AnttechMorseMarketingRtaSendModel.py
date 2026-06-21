#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechMorseMarketingRtaSendModel(AlipayModel):
    campaign_id: Optional[str] = None
    cert_encryption: Optional[str] = None
    encryption_type: Optional[str] = None
    extend_params: Optional[str] = None
    login_id: Optional[str] = None
    login_id_encryption: Optional[str] = None
    mobile_encryption: Optional[str] = None
    out_biz_no: Optional[str] = None
    resource_id: Optional[str] = None
    send_type: Optional[str] = None
    user_pass_time: Optional[str] = None
    voucher_amount: Optional[str] = None
