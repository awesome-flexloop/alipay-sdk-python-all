#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundAuthorizeUniModifyModel(AlipayModel):
    agreement_no: Optional[str] = None
    authorize_link_type: Optional[str] = None
    biz_scene: Optional[str] = None
    channel: Optional[str] = None
    product_code: Optional[str] = None
    sub_biz_scene: Optional[str] = None
