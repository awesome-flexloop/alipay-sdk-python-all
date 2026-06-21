#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudFundWalletTokenCreateModel(AlipayModel):
    back_url: Optional[str] = None
    biz_scene: Optional[str] = None
    identity: Optional[str] = None
    identity_open_id: Optional[str] = None
    identity_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    real_name: Optional[str] = None
    skip_result: Optional[str] = None
    wallet_template_id: Optional[str] = None
