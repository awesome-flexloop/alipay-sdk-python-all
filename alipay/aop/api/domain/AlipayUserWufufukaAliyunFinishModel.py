#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserWufufukaAliyunFinishModel(AlipayModel):
    alipay_order_id: Optional[str] = None
    aliyun_order_id: Optional[str] = None
    ext_info: Optional[str] = None
    request_id: Optional[str] = None
    request_time: Optional[str] = None
    target_status: Optional[str] = None
    user_id: Optional[str] = None
