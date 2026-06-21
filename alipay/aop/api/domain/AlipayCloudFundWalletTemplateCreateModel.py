#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudFundWalletTemplateCreateModel(AlipayModel):
    biz_scene: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    wallet_template_name: Optional[str] = None
