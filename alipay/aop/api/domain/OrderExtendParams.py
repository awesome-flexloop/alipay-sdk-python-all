#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderExtendParams(AlipayModel):
    cashier_result_render_url: Optional[str] = None
    out_scene_biz_no: Optional[str] = None
    platform_scheme_ar_no: Optional[str] = None
    seller_scheme_ar_no: Optional[str] = None
