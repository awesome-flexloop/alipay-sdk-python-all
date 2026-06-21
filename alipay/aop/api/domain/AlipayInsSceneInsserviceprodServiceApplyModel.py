#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneInsserviceprodServiceApplyModel(AlipayModel):
    ant_contract_no: Optional[str] = None
    apply_order_type: Optional[str] = None
    biz_data: Optional[str] = None
    create_time: Optional[str] = None
    out_biz_no: Optional[str] = None
