#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdIifaadidBioApplyModel(AlipayModel):
    biz_id: Optional[str] = None
    did: Optional[str] = None
    env_data: Optional[str] = None
    ifaa_msg: Optional[str] = None
    scene_code: Optional[str] = None
    stock_name: Optional[str] = None
    user_trans_id: Optional[str] = None
