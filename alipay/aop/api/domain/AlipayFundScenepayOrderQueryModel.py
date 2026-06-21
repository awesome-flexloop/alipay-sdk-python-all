#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundScenepayOrderQueryModel(AlipayModel):
    biz_no: Optional[str] = None
    biz_scene: Optional[str] = None
    identity: Optional[str] = None
    identity_type: Optional[str] = None
    name: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    sub_biz_scene: Optional[str] = None
