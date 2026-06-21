#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCharityWithholdQueryModel(AlipayModel):
    biz_id: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    user_id: Optional[str] = None
    withhold_pid: Optional[str] = None
