#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceWaterUsertaskSendModel(AlipayModel):
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    send_shop_name: Optional[str] = None
    task_id: Optional[str] = None
    user_id: Optional[str] = None
    user_task_id: Optional[str] = None
