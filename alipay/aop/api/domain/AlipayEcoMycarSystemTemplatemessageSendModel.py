#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MsgContent import MsgContent
from alipay.aop.api.domain.MsgDynamicData import MsgDynamicData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarSystemTemplatemessageSendModel(AlipayModel):
    msg_content: Optional[MsgContent] = None
    msg_dynamic_datas: Optional[List[MsgDynamicData]] = None
    msg_id: Optional[str] = None
    msg_subject_id: Optional[str] = None
    msg_type: Optional[str] = None
    open_id: Optional[str] = None
    params: Optional[str] = None
    user_id: Optional[str] = None
