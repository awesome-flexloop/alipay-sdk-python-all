#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantMemberwalletProductCreateModel(AlipayModel):
    member_wallet_name: Optional[str] = None
    member_wallet_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_scene_id: Optional[str] = None
