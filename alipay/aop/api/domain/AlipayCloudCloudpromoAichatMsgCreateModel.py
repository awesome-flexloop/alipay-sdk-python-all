#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoAichatMsgCreateModel(AlipayModel):
    biz_trans_data: Optional[str] = None
    chat_query: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    robot_id: Optional[str] = None
    scene: Optional[str] = None
    user_id: Optional[str] = None
