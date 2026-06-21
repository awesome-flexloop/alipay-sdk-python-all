#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundAccountThaworfreezeModifyModel(AlipayModel):
    biz_scene: Optional[str] = None
    business_lice: Optional[str] = None
    open_id: Optional[str] = None
    operate_type: Optional[str] = None
    product_code: Optional[str] = None
    taobao_agreement_id: Optional[str] = None
    taobao_sign_time: Optional[str] = None
    taobao_user_id: Optional[str] = None
    taobao_user_type: Optional[str] = None
    user_id: Optional[str] = None
