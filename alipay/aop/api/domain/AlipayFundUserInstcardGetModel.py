#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundUserInstcardGetModel(AlipayModel):
    biz_scene: Optional[str] = None
    identity: Optional[str] = None
    identity_open_id: Optional[str] = None
    identity_type: Optional[str] = None
    inst_alipay_pid: Optional[str] = None
    name: Optional[str] = None
    open_id: Optional[str] = None
    product_code: Optional[str] = None
    user_id: Optional[str] = None
