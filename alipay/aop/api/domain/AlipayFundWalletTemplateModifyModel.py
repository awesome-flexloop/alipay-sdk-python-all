#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundWalletTemplateModifyModel(AlipayModel):
    biz_scene: Optional[str] = None
    name: Optional[str] = None
    out_biz_no: Optional[str] = None
    partner_id: Optional[str] = None
    product_code: Optional[str] = None
    template_id: Optional[str] = None
