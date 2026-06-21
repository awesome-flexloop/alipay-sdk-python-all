#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiRoyaltyDetailInfoPojo(AlipayModel):
    amount: Optional[str] = None
    amount_percentage: Optional[str] = None
    desc: Optional[str] = None
    royalty_scene: Optional[str] = None
    royalty_type: Optional[str] = None
    trans_in: Optional[str] = None
    trans_in_name: Optional[str] = None
    trans_in_type: Optional[str] = None
    trans_out: Optional[str] = None
    trans_out_type: Optional[str] = None
