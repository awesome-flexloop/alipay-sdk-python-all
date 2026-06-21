#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AutoMktTouchExtendInfoEntry import AutoMktTouchExtendInfoEntry
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsAutoUserMsgSendModel(AlipayModel):
    biz_time: Optional[str] = None
    extend_info: Optional[List[AutoMktTouchExtendInfoEntry]] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    scene_code: Optional[str] = None
    source: Optional[str] = None
    template_content_info: Optional[List[AutoMktTouchExtendInfoEntry]] = None
    user_id: Optional[str] = None
