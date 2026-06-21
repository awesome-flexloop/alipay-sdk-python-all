#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransOperatorBindQueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    master_open_id: Optional[str] = None
    master_user_id: Optional[str] = None
    operator_open_id: Optional[str] = None
    operator_user_id: Optional[str] = None
    product_code: Optional[str] = None
