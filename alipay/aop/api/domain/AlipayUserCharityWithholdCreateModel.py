#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCharityWithholdCreateModel(AlipayModel):
    biz_id: Optional[str] = None
    donate_amount: Optional[str] = None
    ext_info: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    project_id: Optional[str] = None
    user_id: Optional[str] = None
    withhold_pid: Optional[str] = None
