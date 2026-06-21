#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MsgSceneDTO import MsgSceneDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcMsgTaskSubmitModel(AlipayModel):
    enterprise_id: Optional[str] = None
    msg_scene_list: Optional[List[MsgSceneDTO]] = None
    out_biz_no: Optional[str] = None
