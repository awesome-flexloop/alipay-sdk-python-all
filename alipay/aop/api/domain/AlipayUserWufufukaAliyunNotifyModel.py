#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserWufufukaAliyunNotifyModel(AlipayModel):
    activity_id: Optional[str] = None
    biz_id: Optional[str] = None
    item_id: Optional[str] = None
    notice_time: Optional[str] = None
    notice_type: Optional[str] = None
    request_id: Optional[str] = None
    session_id: Optional[str] = None
    sub_biz_id: Optional[str] = None
