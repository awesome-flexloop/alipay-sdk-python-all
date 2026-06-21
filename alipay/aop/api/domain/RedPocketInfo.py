#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RedPocketInfo(AlipayModel):
    red_pocket_id: Optional[str] = None
    red_pocket_out_biz_no: Optional[str] = None
    remark: Optional[str] = None
    send_time: Optional[str] = None
