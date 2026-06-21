#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceYuntaskHunterReceiveModel(AlipayModel):
    hunter_id: Optional[str] = None
    hunter_open_id: Optional[str] = None
    merchant_pid: Optional[str] = None
    out_biz_no: Optional[str] = None
    shop_id: Optional[str] = None
    source: Optional[str] = None
    task_template_id: Optional[str] = None
