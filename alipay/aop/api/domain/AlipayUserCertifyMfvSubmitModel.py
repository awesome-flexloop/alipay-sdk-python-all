#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCertifyMfvSubmitModel(AlipayModel):
    execute_type: Optional[str] = None
    out_biz_order_no: Optional[str] = None
    out_biz_type: Optional[str] = None
    params: Optional[str] = None
    scene_id: Optional[str] = None
