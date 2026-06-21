#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMallWalletruleSetModel(AlipayModel):
    digital_shop_id_list: Optional[str] = None
    mall_id: Optional[str] = None
    type: Optional[str] = None
    wallet_template_id: Optional[str] = None
    wallet_template_pid: Optional[str] = None
